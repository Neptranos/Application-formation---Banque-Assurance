"""Extrait le contenu du manuel AMF (manuel-amf/chapitres) vers l'application.

Produit, dans appli-amf/web/ :
  data/contenu.js  : chapitres (sections en HTML), QCM, fiches, grille officielle
  fig/*.svg        : schémas du manuel

Usage : python3 appli-amf/tools/extraire.py
"""

import hashlib
import html
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
MANUEL = RACINE / "manuel-amf"
WEB = RACINE / "appli-amf" / "web"
sys.path.insert(0, str(MANUEL))

import build  # noqa: E402  (polices, schémas, grille)
from programme import PROGRAMME  # noqa: E402
import sigles as SG  # noqa: E402
from reportlab.graphics import renderSVG  # noqa: E402

ENCADRES = {  # préfixe : (classe, titre)
    "o>": ("obj", "Objectifs"), "!>": ("piege", "Piège d'examen"), "i>": ("ex", "Exemple"),
    "c>": ("comp", "Comprendre"), "m>": ("memo", "Mémo"), "d>": ("def", "Définition"),
    ">": ("ret", "À retenir"),
}
THEMES = {
    1: "Cadre institutionnel et réglementaire", 2: "Déontologie et conformité",
    3: "Sécurité financière", 4: "Abus de marché", 5: "Commercialisation",
    6: "Relations avec les clients", 7: "Instruments financiers et risques",
    8: "Gestion collective et gestion pour compte de tiers", 9: "Fonctionnement des marchés",
    10: "Post-marché et infrastructures", 11: "Émissions et opérations sur titres",
    12: "Bases comptables, financières et fiscales",
}
erreurs = []

# ---------------------------------------------------------------- sigles
MAX_DEVELOPPES = 5  # développements en clair par sigle et par chapitre
_noms = sorted((k for k in SG.SIGLES if k not in SG.SANS_DEVELOPPEMENT), key=len, reverse=True)
RE_SIGLE = re.compile(r"(?<![\w/€.-])(" + "|".join(re.escape(k) for k in _noms) + r")(?![\w-])")
AVEC_NOMBRE = {"CAC", "SBF"}  # « CAC 40 », « SBF 120 » : le nombre fait partie du nom


def cle_sigle(sigle, contexte):
    """Clé du sens retenu (« PER#0 ») et développé, selon le contexte."""
    e = SG.SIGLES[sigle]
    if isinstance(e, tuple):
        return sigle, e[0]
    for i, (motif, dev, _) in enumerate(e):
        if motif is None or re.search(motif, contexte):
            return f"{sigle}#{i}", dev
    return f"{sigle}#{len(e) - 1}", e[-1][1]


VIDES = set("dans pour avec des les une sur par aux est sont qui que ses leur leurs entre".split())


def mots(t):
    return {w for w in re.findall(r"[a-zà-ÿ]{4,}", t.lower()) if w not in VIDES}


def deja_explique(dev, texte):
    """Vrai si le texte voisin reprend déjà des mots du développé."""
    m = mots(dev)
    return len(m & mots(texte)) >= min(2, len(m))


def alias(a, b):
    """Vrai si deux sigles désignent la même chose (« AICA / IAIS », « CSF / FSB »)."""
    texte = lambda k: " ".join(str(x) for x in (SG.SIGLES[k] if isinstance(SG.SIGLES[k], tuple)
                                                else [y for e in SG.SIGLES[k] for y in e[1:]]))
    return re.search(rf"\b{re.escape(b)}\b", texte(a)) or re.search(rf"\b{re.escape(a)}\b", texte(b))


def sigles_html(h, compteur=None, developper=True, maximum=MAX_DEVELOPPES):
    """Rend les sigles touchables ; développe en clair les MAX_DEVELOPPES premiers du chapitre.

    Pas de développement dans les titres, ni quand le sens est déjà donné à côté :
    « nom complet (SIGLE) » ou « SIGLE (…) ».
    """
    morceaux = re.split(r"(<[^>]+>)", h)
    textes = [i for i, m in enumerate(morceaux) if not m.startswith("<")]
    brut = lambda idx: html.unescape(" ".join(re.sub(r"<[^>]+>", "", morceaux[j]) for j in idx))
    dans_titre = 0
    for i in range(len(morceaux)):
        m = morceaux[i]
        if m.startswith("<"):
            if re.match(r"<h\d", m):
                dans_titre += 1
            elif re.match(r"</h\d", m):
                dans_titre -= 1
            continue
        pos = textes.index(i)
        avant_glob = brut(textes[max(0, pos - 3):pos])
        apres_glob = brut(textes[pos + 1:pos + 4])
        sortie, dernier = [], 0
        for t in RE_SIGLE.finditer(m):
            sigle = t.group(1)
            fin = t.end()
            if sigle in AVEC_NOMBRE:
                num = re.match(r"\s\d+", m[fin:])
                fin += num.end() if num else 0
            avant = avant_glob + " " + html.unescape(m[:t.start()]) if avant_glob else html.unescape(m[:t.start()])
            apres = html.unescape(m[fin:]) + " " + apres_glob
            contexte = avant[-160:] + " " + sigle + " " + apres[:160]
            cle, dev = cle_sigle(sigle, contexte)
            # Sens déjà donné à côté : « nom complet (SIGLE) » ou « SIGLE (nom complet) ».
            entoure = False
            dans_par = re.match(r"\s*\(([^)]*)\)?", apres)
            if dans_par and deja_explique(dev, dans_par.group(1)):
                entoure = True
            prec = re.search(r"([A-Za-z0-9€-]+)\s*\(\s*$", avant)
            if prec and (deja_explique(dev, avant[-70:])
                         or prec.group(1) in SG.SIGLES and alias(sigle, prec.group(1))):
                entoure = True  # « OICV (IOSCO) » : le développement suit OICV
            paire = re.match(r"\s*/\s*([A-Za-z0-9€-]+)", apres)
            if paire and paire.group(1) in SG.SIGLES and alias(sigle, paire.group(1)):
                entoure = True  # « CSF / FSB » : un seul développement, après le second
            rendu = f'<abbr class="sigle" data-s="{cle}">{m[t.start():fin]}</abbr>'
            if developper and compteur is not None and not dans_titre and not entoure \
                    and compteur.get(cle, 0) < maximum:
                compteur[cle] = compteur.get(cle, 0) + 1
                rendu += f'<span class="dev"> ({html.escape(dev, quote=False)})</span>'
            sortie += [m[dernier:t.start()], rendu]
            dernier = fin
        morceaux[i] = "".join(sortie) + m[dernier:]
    return "".join(morceaux)


def dictionnaire_sigles():
    d = {}
    for s, cle, dev, expl in SG.entrees():
        d[cle] = [s, dev, expl]
    return d


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<i>\1</i>", t)
    return t


def texte_brut(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def tableau(lignes):
    rangs = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lignes
             if not re.match(r"^\|?\s*:?-{2,}", l.strip())]
    tete = "".join(f"<th>{inline(c)}</th>" for c in rangs[0])
    corps = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rangs[1:])
    return f'<div class="tbl c{len(rangs[0])}"><table><thead><tr>{tete}</tr></thead><tbody>{corps}</tbody></table></div>'


def liste(lignes, ordonnee=False):
    if ordonnee:
        return "<ol>" + "".join(f"<li>{inline(l.split(' ', 1)[1])}</li>" for l in lignes) + "</ol>"
    return "<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lignes) + "</ul>"


def encadre(prefixe, lignes):
    classe, titre = ENCADRES[prefixe]
    lignes = [l[len(prefixe):].strip() if l.startswith(prefixe) else l.strip() for l in lignes]
    corps, puces = [], []
    for l in lignes + [""]:
        if l.startswith("- "):
            puces.append(l)
            continue
        if puces:
            corps.append(liste(puces))
            puces = []
        if l:
            corps.append(f"<p>{inline(l)}</p>")
    return f'<div class="box box-{classe}"><div class="box-t">{titre}</div>{"".join(corps)}</div>'


def id_question(q):
    return hashlib.sha1(q.encode()).hexdigest()[:10]


def qcm(lignes, chap, examen):
    question = lignes[0][2:].strip()
    m = re.match(r"^\[([0-9.]+)\]\s*", question)
    par = m.group(1)
    question = question[m.end():]
    reps = [re.sub(r"^[a-c]\)\s*", "", l) for l in lignes[1:] if re.match(r"^[a-c]\)", l)]
    corr = next(l for l in lignes if l.startswith("="))
    lettre, _, expl = corr[1:].partition(" ")
    if par not in PROGRAMME or len(reps) != 3:
        erreurs.append(question)
    return {
        "id": id_question(question), "c": chap, "p": par, "k": PROGRAMME[par][1],
        "q": inline(question) if re.search(r"signifi|désign|sigle", question)
        else sigles_html(inline(question), developper=False),
        "o": [inline(r) for r in reps], "a": "abc".index(lettre.strip()),
        "e": sigles_html(inline(expl.strip()), {}, maximum=1), "x": examen,
    }


def correspondance(qcms):
    n = {}
    for q in qcms:
        if not q["x"]:
            n[q["p"]] = n.get(q["p"], 0) + 1
    lignes = ["| § | Cat. | Questions à l'examen | Contenu officiel (résumé) | QCM d'entraînement |", "|---|---|---|---|---|"]
    for par, (nb, cat, _, titre) in PROGRAMME.items():
        lignes.append(f"| {par} | {cat} | {nb} | {titre} | {n.get(par, 0)} |")
    return tableau(lignes)


def figure(nom):
    fabrique, legende = build.FIGURES[nom]
    svg = renderSVG.drawToString(fabrique())
    svg = svg.replace("font-family: Sans-Bold", "font-family: Roboto, Arial, sans-serif; font-weight: bold")
    svg = re.sub(r"font-family: Sans[-A-Za-z]*", "font-family: Roboto, Arial, sans-serif", svg)
    (WEB / "fig").mkdir(parents=True, exist_ok=True)
    (WEB / "fig" / f"{nom}.svg").write_text(svg, encoding="utf-8")
    return (f'<figure><div class="fig-defil"><img src="fig/{nom}.svg" alt="{html.escape(legende)}" loading="lazy">'
            f'</div><div class="fig-aide">Faites glisser le schéma horizontalement.</div>'
            f"<figcaption>{inline(legende)}</figcaption></figure>")


def chapitre(fichier):
    cid = fichier.stem
    num = int(re.match(r"\d+", cid).group())
    theme = num if 1 <= num <= 12 else None
    examen = num - 12 if 13 <= num <= 15 else 0
    titre, sections, questions, correspondre = "", [], [], False
    courante = None
    for bloc in re.split(r"\n\s*\n", fichier.read_text(encoding="utf-8").strip()):
        lignes = [l.rstrip() for l in bloc.strip().split("\n")]
        tete = lignes[0]
        prefixe = next((p for p in ENCADRES if tete.startswith(p)), None)
        if tete.startswith("# "):
            titre = tete[2:].strip()
            courante = {"t": "Présentation", "h": []}
            sections.append(courante)
            continue
        if tete.startswith("## "):
            courante = {"t": tete[3:].strip(), "h": []}
            sections.append(courante)
            continue
        if tete.startswith("??") or tete.startswith("?!"):
            questions.append(qcm(lignes, cid, examen if tete.startswith("?!") else 0))
            continue
        if tete.startswith("### "):
            h = f"<h3>{inline(tete[4:])}</h3>"
        elif tete.startswith("|"):
            h = tableau(lignes)
        elif prefixe:
            h = encadre(prefixe, lignes)
        elif tete.strip() in ("[[CORRIGE]]", "[[SAUT]]"):
            continue
        elif tete.strip() == "[[CORRESPONDANCE]]":
            correspondre = True
            h = "@@CORRESPONDANCE@@"
        elif tete.startswith("[[FIG:"):
            h = figure(tete.strip()[6:-2])
        elif all(l.startswith("- ") for l in lignes):
            h = liste(lignes)
        elif all(re.match(r"^\d+\. ", l) for l in lignes):
            h = liste(lignes, ordonnee=True)
        else:
            h = f"<p>{inline(' '.join(lignes))}</p>"
        courante["h"].append(h)
    compteur = {}
    sections = [{"id": f"{cid}-{i}", "t": s["t"],
                 "h": "".join(s["h"]) if "Glossaire des sigles" in s["t"]
                 else sigles_html("".join(s["h"]), compteur)}
                for i, s in enumerate(x for x in sections if x["h"])]
    return {"id": cid, "n": num, "th": theme, "ex": examen, "t": titre, "s": sections}, questions, correspondre


def fiches_annexes(texte):
    """Fiches de mémorisation : chiffres clés, confusions classiques, sigles."""
    fiches = []
    partie = theme = None
    libelle = ""
    for bloc in re.split(r"\n\s*\n", texte.strip()):
        lignes = [l.rstrip() for l in bloc.strip().split("\n")]
        tete = lignes[0]
        if tete.startswith("## "):
            partie = tete
            theme = None
            continue
        if tete.startswith("### "):
            m = re.match(r"### Thèmes? (\d+)", tete)
            theme = int(m.group(1)) if m else 0
            libelle = tete[4:].strip()
            continue
        if not tete.startswith("|"):
            continue
        rangs = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lignes
                 if not re.match(r"^\|?\s*:?-{2,}", l.strip())][1:]
        for r in rangs:
            if "Annexe 1" in partie:
                fiches.append({"g": "chiffres", "th": theme, "tl": libelle, "r": inline(r[1]),
                               "v": inline(r[0])})
            elif "Annexe 2" in partie:
                fiches.append({"g": "confusions", "th": None,
                               "r": f"Ne pas confondre : {inline(r[0])} et {inline(r[1])}",
                               "v": inline(r[2])})
            elif "Annexe 3" in partie:
                fiches.append({"g": "sigles", "th": None, "r": inline(r[0].strip("*")),
                               "v": f'<b>{inline(r[1])}</b><br><span class="fexpl">{inline(r[2])}</span>'})
    for f in fiches:
        f["id"] = "f" + hashlib.sha1((f["r"] + f["v"]).encode()).hexdigest()[:9]
    return fiches


def main():
    chapitres, qcms = [], []
    a_correspondance = []
    for f in sorted((MANUEL / "chapitres").glob("*.txt")):
        c, q, corr = chapitre(f)
        chapitres.append(c)
        qcms += q
        if corr:
            a_correspondance.append(c)
    table = sigles_html(correspondance(qcms), developper=False)
    for c in a_correspondance:
        for s in c["s"]:
            s["h"] = s["h"].replace("@@CORRESPONDANCE@@", table)
    for c in chapitres:
        for s in c["s"]:
            s["x"] = texte_brut(s["h"])[:20000]
    ids = [q["id"] for q in qcms]
    if len(ids) != len(set(ids)):
        erreurs.append("identifiants de questions en double")
    fiches = fiches_annexes((MANUEL / "chapitres" / "16-annexes.txt").read_text(encoding="utf-8"))
    grille = [{"p": p, "n": nb, "k": cat, "th": th, "t": titre}
              for p, (nb, cat, th, titre) in PROGRAMME.items()]
    if erreurs:
        sys.exit("Erreurs : " + "; ".join(erreurs[:10]))
    data = {"chapitres": chapitres, "qcm": qcms, "fiches": fiches, "grille": grille,
            "themes": THEMES, "sigles": dictionnaire_sigles()}
    (WEB / "data").mkdir(parents=True, exist_ok=True)
    (WEB / "data" / "contenu.js").write_text(
        "window.CONTENU=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8")
    print(f"{len(chapitres)} chapitres, {sum(len(c['s']) for c in chapitres)} sections, "
          f"{len(qcms)} QCM ({sum(1 for q in qcms if not q['x'])} entraînement), {len(fiches)} fiches")


if __name__ == "__main__":
    main()
