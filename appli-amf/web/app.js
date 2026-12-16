/* Certif AMF — application d'entraînement hors ligne.
 * Contenu : window.CONTENU (généré par tools/extraire.py depuis le manuel).
 * Méthodes : pratique de récupération (QCM), répétition espacée, entrelacement des thèmes,
 * priorité aux sujets les plus pondérés à l'examen, calibration de la confiance,
 * examens blancs chronométrés conformes à la grille officielle. */
'use strict';
(function () {
  // ------------------------------------------------------------------ données
  const C = window.CONTENU;
  const Q = C.qcm;
  const QI = {}; Q.forEach(q => { QI[q.id] = q; });
  const GR = {}; C.grille.forEach(g => { GR[g.p] = g; });
  const CH = {}; C.chapitres.forEach(c => { CH[c.id] = c; });
  const SEC = {};
  C.chapitres.forEach(c => c.s.forEach((s, i) => { SEC[s.id] = { s, c, i }; }));
  const FI = {}; C.fiches.forEach(f => { FI[f.id] = f; });
  const ENTR = Q.filter(q => !q.x);
  const PARQ = {}; Q.forEach(q => { (PARQ[q.p] = PARQ[q.p] || []).push(q.id); });
  const POOL = {}; ENTR.forEach(q => { POOL[q.p] = (POOL[q.p] || 0) + 1; });
  const COURS = C.chapitres.filter(c => !c.ex);
  const THEMES = Object.keys(C.themes).map(Number);
  const NA = C.grille.filter(g => g.k === 'A').reduce((s, g) => s + g.n, 0);
  const NC = C.grille.filter(g => g.k === 'C').reduce((s, g) => s + g.n, 0);
  const th = q => GR[q.p].th;
  const nomTheme = n => C.themes[n] || '';

  // ------------------------------------------------------------------ état
  const CLE = 'certifamf.v1';
  const defaut = () => ({
    v: 1, cartes: {}, fiches: {}, lu: {}, derniere: null, jours: {}, examens: [], enCours: null,
    reglages: { date: '', nouv: 15, theme: 'auto', taille: 1, rappel: { on: false, h: 19, m: 0 }, intro: false },
  });
  let S = null;
  try { S = JSON.parse(localStorage.getItem(CLE)); } catch (e) { S = null; }
  if (!S || S.v !== 1) S = defaut();
  S.reglages = Object.assign(defaut().reglages, S.reglages || {});
  ['cartes', 'fiches', 'lu', 'jours'].forEach(k => { if (!S[k] || typeof S[k] !== 'object') S[k] = {}; });
  if (!Array.isArray(S.examens)) S.examens = [];

  function sauver() {
    try { localStorage.setItem(CLE, JSON.stringify(S)); } catch (e) { toast('Sauvegarde impossible : mémoire pleine.'); }
  }

  const jourNum = (d = new Date()) => Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5);
  const AUJ = () => jourNum();
  function jour(n = AUJ()) {
    return S.jours[n] || (S.jours[n] = { q: 0, ok: 0, nv: 0, f: 0, s: 0 });
  }
  function serie() {
    let n = AUJ(), k = 0;
    if (!actif(n)) n--;
    while (actif(n)) { k++; n--; }
    return k;
  }
  const actif = n => { const j = S.jours[n]; return j && (j.q + j.f) > 0; };

  // ------------------------------------------------------------------ outils
  const $ = (s, r = document) => r.querySelector(s);
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const sansAccent = t => t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const pct = (a, b) => b ? Math.round(100 * a / b) : 0;
  function melanger(a) {
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }
  function tirage(cands, poids, n) { // tirage pondéré sans remise
    const c = cands.slice(), w = c.map(poids), out = [];
    while (out.length < n && c.length) {
      const tot = w.reduce((s, x) => s + x, 0);
      let r = Math.random() * tot, k = 0;
      while (k < c.length - 1 && r >= w[k]) { r -= w[k]; k++; }
      out.push(c.splice(k, 1)[0]); w.splice(k, 1);
    }
    return out;
  }
  function entrelacer(ids) { // évite deux questions de suite du même thème
    const reste = melanger(ids.slice()), out = [];
    while (reste.length) {
      const der = out.length ? th(QI[out[out.length - 1]]) : -1;
      let k = reste.findIndex(id => th(QI[id]) !== der);
      if (k < 0) k = 0;
      out.push(reste.splice(k, 1)[0]);
    }
    return out;
  }
  const CHEV = '<svg class="chevron" viewBox="0 0 24 24"><path d="M8.6 16.6 13.2 12 8.6 7.4 10 6l6 6-6 6z"/></svg>';
  const badge = q => `<span class="badge ${q.k}">${q.k}</span>`;
  function dureeTxt(s) {
    const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = Math.floor(s % 60);
    return h ? `${h} h ${String(m).padStart(2, '0')}` : `${m} min ${String(x).padStart(2, '0')}`;
  }
  const pluriel = (n, mot, pl) => `${n} ${n > 1 ? (pl || mot + 's') : mot}`;

  // ------------------------------------------------------------------ répétition espacée
  /* Variante de SM-2 adaptée aux QCM : la confiance déclarée module l'intervalle.
   * Erreur : la carte revient le jour même (relecture) puis le lendemain. */
  function noter(id, juste, sur) {
    const t = AUJ();
    let c = S.cartes[id];
    const neuve = !c;
    if (!c) c = S.cartes[id] = { n: 0, i: 0, e: 2.3, d: t, l: 0, ok: false, ss: false, t, h: '' };
    if (juste) {
      if (sur) { c.i = c.n === 0 ? 1 : c.n === 1 ? 3 : Math.round(c.i * c.e); c.e = Math.min(3, c.e + 0.05); c.ss = false; }
      else { c.i = c.n === 0 ? 1 : Math.max(2, Math.round(c.i * 1.3)); c.e = Math.max(1.3, c.e - 0.1); }
      c.n++; c.ok = true;
    } else {
      c.l++; c.n = 0; c.i = 0; c.e = Math.max(1.3, c.e - 0.2); c.ok = false;
      if (sur) c.ss = true;
    }
    c.i = Math.min(c.i, 180);
    c.d = t + c.i; c.t = t; c.h = (c.h + (juste ? '1' : '0')).slice(-8);
    return neuve;
  }
  function noterFiche(id, g) { // g : 0 à revoir, 1 difficile, 2 bien, 3 facile
    const t = AUJ();
    const c = S.fiches[id] || (S.fiches[id] = { n: 0, i: 0, e: 2.5, d: t, t });
    if (g === 0) { c.n = 0; c.i = 0; c.e = Math.max(1.3, c.e - 0.2); }
    else if (g === 1) { c.i = c.n === 0 ? 1 : Math.max(2, Math.round(c.i * 1.2)); c.e = Math.max(1.3, c.e - 0.15); c.n++; }
    else if (g === 2) { c.i = c.n === 0 ? 1 : c.n === 1 ? 3 : Math.round(c.i * c.e); c.n++; }
    else { c.i = c.n === 0 ? 4 : Math.round(c.i * c.e * 1.3); c.e = Math.min(3.2, c.e + 0.15); c.n++; }
    c.i = Math.min(c.i, 180); c.d = t + c.i; c.t = t;
  }

  // Probabilité estimée de répondre juste (oubli exponentiel, stabilité ≈ intervalle).
  function pq(id) {
    const c = S.cartes[id];
    if (!c) return null;
    if (!c.ok) return 0.35;
    const ecart = AUJ() - c.t;
    return 0.5 + 0.45 * Math.exp(-ecart / (2 * Math.max(1, c.i)));
  }
  function pPar(p) { // estimation par paragraphe, avec un a priori prudent pour les questions non vues
    let s = 0, n = 0;
    PARQ[p].forEach(id => { const x = pq(id); if (x !== null) { s += x; n++; } });
    return { p: (s + 0.45 * 2) / (n + 2), vus: n };
  }
  function estimation() {
    let a = 0, c = 0;
    C.grille.forEach(g => { const x = pPar(g.p).p * g.n; if (g.k === 'A') a += x; else c += x; });
    return { A: a / NA, C: c / NC };
  }
  const nbVues = () => Object.keys(S.cartes).length;
  function etatQuestions(ids) {
    let m = 0, e = 0;
    ids.forEach(id => { const c = S.cartes[id]; if (c) { if (c.ok && c.i >= 7) m++; else e++; } });
    return { m, e, n: ids.length };
  }

  // ------------------------------------------------------------------ choix des questions
  const dues = () => Object.keys(S.cartes).filter(id => QI[id] && S.cartes[id].d <= AUJ());
  function prioriteDue(id) {
    const c = S.cartes[id], q = QI[id];
    return (c.ss ? 3 : 0) + (c.ok ? 0 : 1.5) + (q.k === 'A' ? 0.5 : 0) + Math.min(2, (AUJ() - c.d) / 7) + Math.random() * 0.3;
  }
  function chapLu(cid) { return CH[cid] && CH[cid].s.some(s => S.lu[s.id]); }
  function nouvelles(n, filtre = () => true) {
    const cands = ENTR.filter(q => !S.cartes[q.id] && filtre(q));
    const unLu = COURS.some(c => chapLu(c.id));
    return tirage(cands, q => {
      const g = GR[q.p];
      let w = g.n / POOL[q.p];
      if (g.k === 'A') w *= 1.6;
      if (unLu && chapLu(q.c)) w *= 3;
      w *= 1.4 - pPar(q.p).p; // insister là où l'on est faible
      return Math.max(w, 0.001);
    }, n).map(q => q.id);
  }
  function seanceDuJour() {
    const d = dues().sort((a, b) => prioriteDue(b) - prioriteDue(a)).slice(0, 60);
    const reste = Math.max(0, S.reglages.nouv - jour().nv);
    return entrelacer(d.concat(nouvelles(reste)));
  }
  function aRevoir() {
    return { dues: dues().length, nouv: Math.max(0, Math.min(S.reglages.nouv - jour().nv, ENTR.filter(q => !S.cartes[q.id]).length)) };
  }
  const fichesDues = () => C.fiches.filter(f => S.fiches[f.id] && S.fiches[f.id].d <= AUJ());

  // ------------------------------------------------------------------ interface : navigation
  const pile = [];
  let routeCourante = '';
  let minuterie = null;
  function aller(route, empiler = true) {
    if (empiler && routeCourante && routeCourante !== route) pile.push(routeCourante);
    afficher(route);
  }
  function retour() {
    if (!$('#modale').hidden) { fermerModale(); return true; }
    if (routeCourante === 'session' && SESSION && !SESSION.fini) { quitterSession(); return true; }
    if (routeCourante === 'fichesSession' && FS && !FS.fini) { quitterFiches(); return true; }
    if (routeCourante === 'examen') { confirmer('Quitter l\'examen ? Il reste enregistré et vous pourrez le reprendre ; le chronomètre continue de tourner.', 'Quitter', () => { pile.length = 0; afficher('examens'); }); return true; }
    if (pile.length) { afficher(pile.pop()); return true; }
    if (routeCourante !== 'accueil') { afficher('accueil'); return true; }
    return false;
  }
  window.appBack = retour;
  window.appPause = sauver;
  window.addEventListener('pagehide', sauver);
  document.addEventListener('visibilitychange', () => { if (document.hidden) sauver(); });

  function afficher(route) {
    if (route === 'examen' && !S.enCours) route = 'examens';
    if (route === 'session' && !SESSION) route = 'accueil';
    if (route === 'fichesSession' && !FS) route = 'fiches';
    routeCourante = route;
    if (minuterie) { clearInterval(minuterie); minuterie = null; }
    $('#minuteur').hidden = true;
    const [nom, arg] = route.split('/');
    const tab = { accueil: 'accueil', methode: 'accueil', reglages: 'accueil', cours: 'cours', chap: 'cours', sec: 'cours', recherche: 'cours', entrainer: 'entrainer', theme: 'entrainer', fiches: 'entrainer', examens: 'examens', resultat: 'examens', revue: 'examens', progres: 'progres' }[nom];
    document.querySelectorAll('#onglets button').forEach(b => b.classList.toggle('actif', b.dataset.tab === tab));
    document.body.classList.toggle('immersion', ['session', 'fichesSession', 'examen'].includes(nom));
    $('#retour').hidden = !(pile.length || route !== 'accueil');
    $('#reglages').hidden = nom !== 'accueil';
    const vue = $('#vue');
    const r = VUES[nom] ? VUES[nom](arg) : VUES.accueil();
    $('#titre').textContent = r.titre;
    vue.innerHTML = `<div>${r.html}</div>`;
    vue.scrollTop = 0;
    if (r.apres) r.apres();
  }

  // Sigles : un toucher affiche la forme développée et l'explication.
  function montrerSigle(cle) {
    const d = (C.sigles || {})[cle];
    if (!d) return;
    modale(`<div class="sigle-t">${esc(d[0])}</div><p class="sigle-dev">${esc(d[1])}</p><p class="petit">${esc(d[2])}</p><div class="btns"><button class="btn" data-act="annuler">Fermer</button></div>`);
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('abbr.sigle');
    if (a && !a.closest('button')) { e.preventDefault(); montrerSigle(a.dataset.s); return; }
    const t = e.target.closest('[data-go],[data-act],[data-tab]');
    if (!t || t.disabled) return;
    if (t.dataset.tab) { pile.length = 0; if (routeCourante === 'session' || routeCourante === 'fichesSession') { retour(); return; } if (routeCourante === 'examen') { retour(); return; } afficher(t.dataset.tab); return; }
    if (t.dataset.go) { aller(t.dataset.go); return; }
    const f = ACTIONS[t.dataset.act];
    if (f) f(t.dataset.arg, t, e);
  });
  $('#retour').addEventListener('click', () => { retour(); });

  // ------------------------------------------------------------------ modale, toast
  function modale(html) { const m = $('#modale'); m.innerHTML = `<div class="carte">${html}</div>`; m.hidden = false; }
  function fermerModale() { $('#modale').hidden = true; $('#modale').innerHTML = ''; }
  $('#modale').addEventListener('click', e => { if (e.target.id === 'modale') fermerModale(); });
  let rappelOk = null;
  function confirmer(texte, bouton, ok, danger) {
    rappelOk = ok;
    modale(`<p>${esc(texte)}</p><div class="btns"><button class="btn clair" data-act="annuler">Annuler</button><button class="btn ${danger ? 'rouge' : ''}" data-act="valider-modale">${esc(bouton)}</button></div>`);
  }
  let toastT = null;
  function toast(t) {
    const el = $('#toast'); el.textContent = t; el.hidden = false;
    clearTimeout(toastT); toastT = setTimeout(() => { el.hidden = true; }, 2600);
  }

  // ------------------------------------------------------------------ séances de QCM
  let SESSION = null;
  function lancer(ids, titre, opts = {}) {
    if (!ids.length) { toast('Aucune question disponible pour ce choix.'); return; }
    SESSION = { ids: ids.slice(), titre, i: 0, res: [], repris: new Set(), choix: null, valide: false, debut: Date.now(), tq: Date.now(), ordre: null, retourRoute: opts.retour || routeCourante, fini: false };
    aller('session');
  }
  function ordreOptions(q) {
    const num = q.o.every(o => /^[−\-+]?\s*\d/.test(o));
    return num ? [0, 1, 2] : melanger([0, 1, 2]);
  }
  function quitterSession() {
    if (!SESSION || SESSION.fini || !SESSION.res.length) { SESSION = null; pile.length = 0; afficher(retourDe()); return; }
    confirmer('Arrêter la séance ? Vos réponses déjà données sont enregistrées.', 'Arrêter', () => { finirSession(); });
  }
  const retourDe = () => (SESSION && SESSION.retourRoute && !['session'].includes(SESSION.retourRoute) ? SESSION.retourRoute : 'accueil');
  function finirSession() { SESSION.fini = true; sauver(); afficher('session'); }

  // ------------------------------------------------------------------ fiches
  let FS = null;
  function lancerFiches(ids, titre) {
    if (!ids.length) { toast('Aucune fiche à réviser pour ce choix.'); return; }
    FS = { ids: ids.slice(), titre, i: 0, vu: false, res: [0, 0, 0, 0], fini: false, retourRoute: routeCourante };
    aller('fichesSession');
  }
  function quitterFiches() {
    FS = null; pile.length = 0; afficher('fiches');
  }

  // ------------------------------------------------------------------ examens
  function examenGrille(mini) {
    const ids = [];
    C.grille.forEach(g => {
      const cands = PARQ[g.p].slice();
      // privilégie les questions jamais vues ou vues il y a longtemps
      cands.sort((a, b) => ((S.cartes[a] ? S.cartes[a].t : -1e6) - (S.cartes[b] ? S.cartes[b].t : -1e6)) || (Math.random() - 0.5));
      const pris = melanger(cands.slice(0, Math.max(g.n * 2, g.n))).slice(0, g.n);
      ids.push(...pris);
    });
    if (!mini) return ids;
    const a = melanger(ids.filter(id => QI[id].k === 'A')).slice(0, 8);
    const c = melanger(ids.filter(id => QI[id].k === 'C')).slice(0, 22);
    return a.concat(c).sort((x, y) => ids.indexOf(x) - ids.indexOf(y));
  }
  function demarrerExamen(type) {
    let ids, titre, duree;
    if (type === 'aleatoire') { ids = examenGrille(false); titre = 'Examen aléatoire'; duree = 7200; }
    else if (type === 'mini') { ids = examenGrille(true); titre = 'Mini-examen'; duree = 1800; }
    else { const n = Number(type); ids = Q.filter(q => q.x === n).map(q => q.id); titre = `Examen blanc n° ${n}`; duree = 7200; }
    const perm = {};
    ids.forEach(id => { perm[id] = ordreOptions(QI[id]); });
    S.enCours = { type, titre, ids, rep: {}, fl: {}, perm, debut: Date.now(), duree, i: 0 };
    sauver();
    pile.length = 0;
    afficher('examen');
  }
  function corrigerExamen() {
    const E = S.enCours;
    if (!E) return;
    let okA = 0, okC = 0, nA = 0, nC = 0;
    const parTheme = {};
    E.ids.forEach(id => {
      const q = QI[id], juste = E.rep[id] === q.a;
      if (q.k === 'A') { nA++; if (juste) okA++; } else { nC++; if (juste) okC++; }
      const t = th(q); parTheme[t] = parTheme[t] || [0, 0]; parTheme[t][1]++; if (juste) parTheme[t][0]++;
      noter(id, juste, false);
      jour().q++; if (juste) jour().ok++;
    });
    const dur = Math.min(E.duree, Math.round((Date.now() - E.debut) / 1000));
    jour().s += dur;
    S.examens.push({ id: Date.now(), type: E.type, titre: E.titre, date: Date.now(), dur, ids: E.ids, rep: E.rep, okA, nA, okC, nC, pt: parTheme });
    if (S.examens.length > 40) S.examens.shift();
    S.enCours = null;
    sauver();
    pile.length = 0;
    afficher('resultat/' + (S.examens.length - 1));
  }
  const seuil = n => Math.ceil(n * 0.8);
  const reussi = x => x.okA >= seuil(x.nA) && x.okC >= seuil(x.nC);

  // ------------------------------------------------------------------ rendu d'une question
  function blocQuestion(q, ordre, etat) { // etat : {choix, valide}
    const lettres = 'abc';
    const opts = ordre.map((k, pos) => {
      let cl = 'option';
      if (etat.valide) { if (k === q.a) cl += ' juste'; else if (k === etat.choix) cl += ' faux'; }
      else if (k === etat.choix) cl += ' choisie';
      return `<button class="${cl}" data-act="choisir" data-arg="${k}" ${etat.valide ? 'disabled' : ''}><span class="l">${lettres[pos]}</span><span>${q.o[k]}</span></button>`;
    }).join('');
    return `<div class="meta">${badge(q)}<span>§ ${q.p}</span><span>·</span><span>Thème ${th(q)} — ${esc(nomTheme(th(q)))}</span></div>
      <p class="question">${q.q}</p><div class="options">${opts}</div>`;
  }

  // ------------------------------------------------------------------ vues
  const VUES = {};

  VUES.accueil = () => {
    if (!S.reglages.intro) return VUES.bienvenue();
    const r = aRevoir(), f = fichesDues().length, j = jour();
    const est = estimation(), vues = nbVues();
    const dateEx = S.reglages.date ? new Date(S.reglages.date + 'T00:00') : null;
    const jRest = dateEx ? jourNum(dateEx) - AUJ() : null;
    const nSeance = Math.min(60, r.dues) + r.nouv;
    const derniere = S.derniere && SEC[S.derniere];
    const enCours = S.enCours;
    const erreurs = Object.keys(S.cartes).filter(id => QI[id] && !S.cartes[id].ok).length;
    const conseil = CONSEILS[AUJ() % CONSEILS.length];
    const jaugeHtml = (lbl, v) => `<div class="jauge"><div class="ligne"><span class="plein">${lbl}</span><b>${Math.round(v * 100)} %</b></div><div class="piste"><div class="val ${v >= 0.8 ? 'ok' : ''}" style="width:${Math.round(v * 100)}%"></div><div class="seuil"></div></div></div>`;
    return {
      titre: 'Certif AMF',
      html: `
      ${enCours ? `<div class="carte conseil"><div class="ligne"><div class="plein"><b>${esc(enCours.titre)} en cours</b><div class="petit">${Object.keys(enCours.rep).length} / ${enCours.ids.length} réponses</div></div><button class="btn" data-go="examen">Reprendre</button></div></div>` : ''}
      <div class="carte vedette">
        <div class="ligne"><div class="plein"><div class="petit">${jRest !== null ? (jRest > 0 ? `J − ${jRest} avant l'examen` : jRest === 0 ? 'Examen aujourd\'hui : bonne chance !' : 'Date d\'examen passée') : 'Séance du jour'}</div>
        <div class="chiffre">${nSeance ? pluriel(nSeance, 'question') : 'Tout est à jour'}</div>
        <div class="petit">${pluriel(r.dues, 'révision')} · ${pluriel(r.nouv, 'nouvelle')} · environ ${Math.max(1, Math.round(nSeance * 0.6))} min</div></div></div>
        <div style="margin-top:14px" class="btns"><button class="btn or" data-act="seance" ${nSeance ? '' : 'disabled'}>Commencer la séance</button></div>
        ${!nSeance ? '<p class="petit" style="margin:10px 0 0">Objectif du jour atteint. Vous pouvez lire le cours, réviser des fiches ou augmenter le nombre de nouvelles questions dans les réglages.</p>' : ''}
      </div>
      <div class="grille2">
        <div class="carte"><div class="chiffre">${serie()}</div><div class="petit">jour${serie() > 1 ? 's' : ''} de suite</div></div>
        <div class="carte"><div class="chiffre">${j.q}</div><div class="petit">question${j.q > 1 ? 's' : ''} aujourd'hui${j.q ? ` · ${pct(j.ok, j.q)} % justes` : ''}</div></div>
      </div>
      <div class="carte">
        <h3>Score estimé à l'examen</h3>
        ${vues >= 40 ? jaugeHtml('Catégorie A (33 questions)', est.A) + jaugeHtml('Catégorie C (87 questions)', est.C) +
          `<p class="petit" style="margin:8px 0 0">Seuil : 80 % dans chaque catégorie, sans compensation. Estimation tirée de vos réponses, de leur ancienneté et du poids de chaque paragraphe.</p>`
          : `<p class="petit" style="margin:0">Répondez à au moins 40 questions pour obtenir une estimation (${vues} / 40).</p>`}
      </div>
      <ul class="liste">
        ${derniere ? `<li><button class="elt" data-go="sec/${derniere.s.id}"><span class="pastille">${derniere.c.th || 'i'}</span><span class="plein"><span class="t">Reprendre la lecture</span><br><span class="d">${esc(derniere.s.t)}</span></span>${CHEV}</button></li>` : `<li><button class="elt" data-go="cours"><span class="pastille">1</span><span class="plein"><span class="t">Commencer le cours</span><br><span class="d">Thème 1 — Cadre institutionnel</span></span>${CHEV}</button></li>`}
        <li><button class="elt" data-act="fiches-jour"><span class="pastille">F</span><span class="plein"><span class="t">Fiches du jour</span><br><span class="d">${f ? pluriel(f, 'fiche') + ' à revoir' : 'Chiffres clés, confusions, sigles'}</span></span>${CHEV}</button></li>
        <li><button class="elt" data-act="erreurs"><span class="pastille">!</span><span class="plein"><span class="t">Mes erreurs</span><br><span class="d">${erreurs ? pluriel(erreurs, 'question') + ' à retravailler' : 'Aucune erreur en attente'}</span></span>${CHEV}</button></li>
        <li><button class="elt" data-go="methode"><span class="pastille">?</span><span class="plein"><span class="t">La méthode</span><br><span class="d">Comment l'application vous fait progresser</span></span>${CHEV}</button></li>
      </ul>
      <div class="carte conseil"><b>Conseil</b><p style="margin:6px 0 0">${conseil}</p></div>`,
    };
  };

  VUES.bienvenue = () => ({
    titre: 'Bienvenue',
    html: `<div class="carte vedette"><h2 style="margin-top:0">Réussir la certification AMF du premier coup</h2>
      <p>L'application reprend tout le manuel : cours, ${ENTR.length} QCM d'entraînement, 3 examens blancs et ${C.fiches.length} fiches. Elle organise vos révisions selon les méthodes d'apprentissage les plus solides :</p>
      <ul><li><b>se tester</b> plutôt que relire ;</li><li><b>espacer</b> les révisions, au moment où l'oubli commence ;</li><li><b>mélanger</b> les thèmes ;</li><li><b>insister</b> sur ce qui pèse le plus à l'examen et sur vos points faibles.</li></ul></div>
      <div class="carte"><label class="reg" for="dateEx">Date de votre examen (facultatif)</label>
      <input class="champ" type="date" id="dateEx" value="${esc(S.reglages.date)}">
      <div class="sep"></div>
      <label class="reg">Nouvelles questions par jour</label>
      <div class="choix" id="choixNouv">${[10, 15, 20, 30].map(n => `<button data-act="nouv" data-arg="${n}" class="${S.reglages.nouv === n ? 'on' : ''}">${n}</button>`).join('')}</div>
      <p class="petit">15 par jour suffisent pour voir toutes les questions en un mois et demi, révisions comprises (environ 20 minutes par jour).</p>
      <button class="btn bloc or" data-act="demarrer">C'est parti</button></div>`,
  });

  VUES.methode = () => ({
    titre: 'La méthode',
    html: `<div class="methode">${METHODE}</div>`,
  });

  VUES.cours = () => ({
    titre: 'Cours',
    html: `<input class="champ" type="search" id="rech" placeholder="Rechercher dans le cours…" style="margin-bottom:14px" enterkeyhint="search">
      <ul class="liste">${COURS.map(c => {
        const lus = c.s.filter(s => S.lu[s.id]).length;
        const ids = ENTR.filter(q => q.c === c.id).map(q => q.id);
        const e = etatQuestions(ids);
        const nom = c.t.replace(/^Thème \d+ — /, '');
        return `<li><button class="elt" data-go="chap/${c.id}"><span class="pastille">${c.th || (c.n === 0 ? 'i' : 'A')}</span><span class="plein"><span class="t">${esc(nom)}</span><br><span class="d">${lus} / ${c.s.length} sections lues${ids.length ? ` · ${pct(e.m, e.n)} % maîtrisé` : ''}</span></span>${CHEV}</button></li>`;
      }).join('')}</ul>`,
    apres: () => {
      const r = $('#rech');
      r.addEventListener('keydown', e => { if (e.key === 'Enter' && r.value.trim().length >= 2) aller('recherche/' + encodeURIComponent(r.value.trim())); });
      r.addEventListener('search', () => { if (r.value.trim().length >= 2) aller('recherche/' + encodeURIComponent(r.value.trim())); });
    },
  });

  VUES.recherche = arg => {
    const brut = decodeURIComponent(arg || '');
    const t = sansAccent(brut);
    const res = [];
    COURS.forEach(c => c.s.forEach(s => {
      const x = sansAccent(s.x);
      const k = x.indexOf(t);
      if (k >= 0 || sansAccent(s.t).includes(t)) {
        const deb = Math.max(0, k - 60);
        const extrait = k >= 0 ? (deb ? '…' : '') + s.x.slice(deb, k + t.length + 90) + '…' : '';
        res.push({ s, c, extrait, titre: sansAccent(s.t).includes(t) });
      }
    }));
    res.sort((a, b) => b.titre - a.titre);
    const surligner = e => esc(e).replace(new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').split('').map(ch => /[a-z]/.test(ch) ? `[${ch}${ch.toUpperCase()}àâäéèêëîïôöùûüç]` : ch).join(''), 'i'), m => `<mark>${m}</mark>`);
    return {
      titre: 'Recherche',
      html: `<input class="champ" type="search" id="rech" value="${esc(brut)}" style="margin-bottom:14px" enterkeyhint="search">
        <p class="sous">${pluriel(res.length, 'résultat')}</p>
        ${res.length ? `<ul class="liste">${res.slice(0, 40).map(r => `<li><button class="elt" data-go="sec/${r.s.id}"><span class="plein"><span class="t">${esc(r.s.t)}</span><br><span class="d">${esc(r.c.t)}</span>${r.extrait ? `<br><span class="d">${surligner(r.extrait)}</span>` : ''}</span>${CHEV}</button></li>`).join('')}</ul>` : '<p class="vide">Aucun résultat. Essayez un autre mot (sans faute de frappe).</p>'}`,
      apres: () => {
        const r = $('#rech');
        const go = () => { if (r.value.trim().length >= 2) afficher('recherche/' + encodeURIComponent(r.value.trim())); };
        r.addEventListener('keydown', e => { if (e.key === 'Enter') go(); });
        r.addEventListener('search', go);
      },
    };
  };

  VUES.chap = id => {
    const c = CH[id];
    if (!c) return VUES.cours();
    const ids = ENTR.filter(q => q.c === c.id).map(q => q.id);
    const e = etatQuestions(ids);
    return {
      titre: c.th ? `Thème ${c.th}` : c.t.split(' — ')[0],
      html: `<h2>${esc(c.t)}</h2>
        ${ids.length ? `<div class="carte"><div class="barre-p"><i class="m" style="width:${pct(e.m, e.n)}%"></i><i class="e" style="width:${pct(e.e, e.n)}%"></i></div>
          <div class="legende"><span><i style="background:var(--vert)"></i>${e.m} maîtrisées</span><span><i style="background:var(--or)"></i>${e.e} en cours</span><span>${e.n - e.m - e.e} non vues</span></div>
          <div class="btns" style="margin-top:12px"><button class="btn" data-act="entr-chap" data-arg="${c.id}">S'entraîner sur ce chapitre</button></div></div>` : ''}
        <ul class="liste">${c.s.map(s => `<li><button class="elt" data-go="sec/${s.id}"><span class="coche ${S.lu[s.id] ? 'oui' : ''}"></span><span class="plein"><span class="t">${esc(s.t)}</span></span>${CHEV}</button></li>`).join('')}</ul>`,
    };
  };

  VUES.sec = id => {
    const x = SEC[id];
    if (!x) return VUES.cours();
    const { s, c, i } = x;
    S.derniere = id; sauver();
    const prec = c.s[i - 1], suiv = c.s[i + 1];
    const aQ = ENTR.some(q => q.c === c.id);
    return {
      titre: c.th ? `Thème ${c.th}` : c.t.split(' — ')[0],
      html: `<div class="petit" style="margin-bottom:4px">${esc(c.t)}</div><h2>${esc(s.t)}</h2>
        <div class="cours">${s.h}</div>
        <div class="carte" style="margin-top:18px">
          ${S.lu[id] ? '<p class="petit" style="margin:0 0 10px">Section marquée comme lue.</p>' : ''}
          <div class="btns">${S.lu[id] ? '' : `<button class="btn clair" data-act="lu" data-arg="${id}">Marquer comme lue</button>`}
          ${aQ ? `<button class="btn" data-act="verifier" data-arg="${id}">Me tester (5 questions)</button>` : ''}</div>
          ${aQ ? '<p class="aide">Se tester juste après la lecture ancre bien mieux que relire.</p>' : ''}
        </div>
        <div class="nav-sec">${prec ? `<button class="btn clair" data-act="sec" data-arg="${prec.id}">‹ Précédente</button>` : ''}${suiv ? `<button class="btn clair" data-act="sec" data-arg="${suiv.id}">Suivante ›</button>` : ''}</div>`,
    };
  };

  VUES.entrainer = () => {
    const r = aRevoir();
    const erreurs = Object.keys(S.cartes).filter(id => QI[id] && !S.cartes[id].ok).length;
    const sures = Object.keys(S.cartes).filter(id => QI[id] && S.cartes[id].ss).length;
    return {
      titre: 'S\'entraîner',
      html: `<div class="carte vedette"><div class="ligne"><div class="plein"><b>Séance du jour</b><div class="petit">${pluriel(r.dues, 'révision')} · ${pluriel(r.nouv, 'nouvelle')}</div></div><button class="btn or" data-act="seance" ${r.dues + r.nouv ? '' : 'disabled'}>Go</button></div></div>
      <h3>Questions</h3>
      <ul class="liste">
        <li><button class="elt" data-act="sprint"><span class="pastille">10</span><span class="plein"><span class="t">Sprint de 10 questions</span><br><span class="d">Tous thèmes mélangés, priorité à vos points faibles</span></span>${CHEV}</button></li>
        <li><button class="elt" data-act="catA"><span class="pastille" style="color:var(--catA)">A</span><span class="plein"><span class="t">Catégorie A</span><br><span class="d">Réglementation et déontologie : 33 questions à l'examen, 80 % exigés</span></span>${CHEV}</button></li>
        <li><button class="elt" data-act="erreurs"><span class="pastille">!</span><span class="plein"><span class="t">Mes erreurs</span><br><span class="d">${erreurs ? pluriel(erreurs, 'question') : 'Aucune pour l\'instant'}</span></span>${CHEV}</button></li>
        <li><button class="elt" data-act="sures" ${sures ? '' : 'disabled'}><span class="pastille" style="color:var(--rouge)">×</span><span class="plein"><span class="t">Erreurs commises en étant sûr</span><br><span class="d">${sures ? pluriel(sures, 'idée fausse', 'idées fausses') + ' à corriger en priorité' : 'Aucune : bonne calibration'}</span></span>${CHEV}</button></li>
      </ul>
      <h3>Par thème</h3>
      <ul class="liste">${THEMES.map(t => {
        const ids = ENTR.filter(q => th(q) === t).map(q => q.id);
        const e = etatQuestions(ids);
        const nEx = C.grille.filter(g => g.th === t).reduce((s, g) => s + g.n, 0);
        return `<li><button class="elt" data-go="theme/${t}"><span class="pastille">${t}</span><span class="plein"><span class="t">${esc(nomTheme(t))}</span><br><span class="d">${nEx} question${nEx > 1 ? 's' : ''} à l'examen · ${pct(e.m, e.n)} % maîtrisé</span></span>${CHEV}</button></li>`;
      }).join('')}</ul>
      <h3>Fiches de mémorisation</h3>
      <ul class="liste"><li><button class="elt" data-go="fiches"><span class="pastille">F</span><span class="plein"><span class="t">Chiffres clés, confusions, sigles</span><br><span class="d">${C.fiches.length} fiches · ${fichesDues().length} à revoir aujourd'hui</span></span>${CHEV}</button></li></ul>`,
    };
  };

  VUES.theme = t => {
    t = Number(t);
    const pars = C.grille.filter(g => g.th === t);
    return {
      titre: `Thème ${t}`,
      html: `<h2>${esc(nomTheme(t))}</h2>
        <div class="btns" style="margin-bottom:14px"><button class="btn" data-act="entr-theme" data-arg="${t}">S'entraîner sur tout le thème</button></div>
        <ul class="liste">${pars.map(g => {
          const ids = ENTR.filter(q => q.p === g.p).map(q => q.id);
          const e = etatQuestions(ids);
          return `<li><button class="elt" data-act="entr-par" data-arg="${g.p}" ${ids.length ? '' : 'disabled'}><span class="pastille" style="color:var(--cat${g.k})">${g.k}</span><span class="plein"><span class="t">§ ${g.p} · ${g.n} question${g.n > 1 ? 's' : ''} à l'examen</span><br><span class="d">${esc(g.t)}</span>
          <div class="barre-p" style="margin-top:6px"><i class="m" style="width:${pct(e.m, e.n)}%"></i><i class="e" style="width:${pct(e.e, e.n)}%"></i></div></span>${CHEV}</button></li>`;
        }).join('')}</ul>
        <div class="legende"><span><i style="background:var(--vert)"></i>maîtrisées</span><span><i style="background:var(--or)"></i>en cours</span><span><i style="background:var(--trait)"></i>non vues</span></div>`,
    };
  };

  VUES.session = () => {
    const X = SESSION;
    if (!X) return VUES.accueil();
    if (X.fini || X.i >= X.ids.length) {
      X.fini = true;
      const n = X.res.length, ok = X.res.filter(r => r.juste).length;
      const sur = X.res.filter(r => r.sur), surOk = sur.filter(r => r.juste).length;
      const hes = X.res.filter(r => !r.sur), hesOk = hes.filter(r => r.juste).length;
      const fautes = [...new Set(X.res.filter(r => !r.juste).map(r => r.id))];
      const dur = Math.round((Date.now() - X.debut) / 1000);
      return {
        titre: 'Bilan',
        html: `<div class="carte vedette resultat"><div class="petit">${esc(X.titre)}</div><div class="chiffre" style="font-size:2.4rem">${pct(ok, n)} %</div><div class="petit">${ok} bonne${ok > 1 ? 's' : ''} réponse${ok > 1 ? 's' : ''} sur ${n} · ${dureeTxt(dur)}</div></div>
          ${n ? `<div class="carte"><h3>Votre confiance était-elle justifiée ?</h3>
            <table class="simple"><tr><td>Réponses « sûr »</td><td class="n">${sur.length ? pct(surOk, sur.length) + ' % justes' : '—'}</td></tr><tr><td>Réponses « j'hésite »</td><td class="n">${hes.length ? pct(hesOk, hes.length) + ' % justes' : '—'}</td></tr></table>
            <p class="petit" style="margin:10px 0 0">${sur.length && pct(surOk, sur.length) < 85 ? 'Attention : plusieurs erreurs commises en étant sûr. Ce sont des idées fausses ; elles reviendront en priorité.' : 'Une bonne calibration vous aidera le jour de l\'examen : vous saurez où vérifier deux fois.'}</p></div>` : ''}
          ${fautes.length ? `<h3>À retenir de vos erreurs</h3><ul class="liste">${fautes.map(id => { const q = QI[id]; return `<li style="padding:12px 16px"><div class="meta">${badge(q)}<span>§ ${q.p}</span></div><div><b>${q.q}</b></div><div style="margin-top:6px;color:var(--vert)">→ ${q.o[q.a]}</div><div class="petit" style="margin-top:4px">${q.e}</div></li>`; }).join('')}</ul>` : ''}
          <div class="btns"><button class="btn" data-act="fin-session">Terminer</button>${fautes.length ? '<button class="btn clair" data-act="refaire-fautes">Refaire mes erreurs</button>' : ''}</div>`,
      };
    }
    const id = X.ids[X.i], q = QI[id];
    if (!X.ordre) { X.ordre = ordreOptions(q); X.tq = Date.now(); }
    let retourHtml = '';
    if (X.valide) {
      const juste = X.choix === q.a;
      const sec = CH[q.c] ? `<button class="btn clair" data-act="voir-cours" data-arg="${q.c}" style="min-height:40px;padding:6px 12px;font-size:.85rem;margin-top:10px">Revoir le cours</button>` : '';
      retourHtml = `<div class="retour-q ${juste ? 'ok' : 'ko'}"><div class="v">${juste ? 'Exact' : 'Non : la bonne réponse est « ' + q.o[q.a] + ' »'}</div><div>${q.e}</div>${sec}</div>
        <button class="btn bloc" data-act="suivante">${X.i + 1 < X.ids.length ? 'Question suivante' : 'Voir le bilan'}</button>`;
    } else {
      retourHtml = `<div class="btns"><button class="btn clair" data-act="valider" data-arg="0" ${X.choix === null ? 'disabled' : ''}>J'hésite</button><button class="btn" data-act="valider" data-arg="1" ${X.choix === null ? 'disabled' : ''}>Sûr de moi</button></div>
        <p class="aide">Indiquer votre degré de certitude aide à repérer les idées fausses.</p>`;
    }
    return {
      titre: `${X.titre} · ${X.i + 1} / ${X.ids.length}`,
      html: `<div class="progression"><i style="width:${pct(X.i, X.ids.length)}%"></i></div>
        <div class="carte">${blocQuestion(q, X.ordre, { choix: X.choix, valide: X.valide })}${retourHtml}</div>
        <button class="btn clair bloc" data-act="quitter-session" style="margin-top:4px">${X.res.length ? 'Arrêter et voir le bilan' : 'Quitter'}</button>`,
    };
  };

  VUES.fiches = () => {
    const groupes = [
      { g: 'chiffres', t: 'Chiffres clés', d: 'Seuils, délais, montants : ce que l\'examen adore' },
      { g: 'confusions', t: 'Confusions classiques', d: 'Les paires de notions qui piègent les candidats' },
      { g: 'sigles', t: 'Sigles', d: 'Le vocabulaire de base, de l\'ACPR à l\'UCITS' },
    ];
    const libelles = {};
    C.fiches.forEach(f => { if (f.g === 'chiffres') libelles[f.tl] = libelles[f.tl] || []; if (f.g === 'chiffres') libelles[f.tl].push(f.id); });
    const etat = ids => { const v = ids.filter(id => S.fiches[id]).length; return `${v} / ${ids.length} vues`; };
    const fd = fichesDues().length;
    return {
      titre: 'Fiches',
      html: `<div class="carte vedette"><div class="ligne"><div class="plein"><b>Fiches à revoir aujourd'hui</b><div class="petit">${fd ? pluriel(fd, 'fiche') : 'Aucune : ajoutez-en de nouvelles ci-dessous'}</div></div><button class="btn or" data-act="fiches-jour" ${fd ? '' : 'disabled'}>Go</button></div></div>
        <p class="petit">Lisez le recto, cherchez la réponse de tête, puis retournez la fiche et notez-vous honnêtement : l'application la représentera au bon moment.</p>
        <ul class="liste">${groupes.map(x => { const ids = C.fiches.filter(f => f.g === x.g).map(f => f.id); return `<li><button class="elt" data-act="fiches-groupe" data-arg="${x.g}"><span class="plein"><span class="t">${x.t}</span><br><span class="d">${x.d} · ${etat(ids)}</span></span>${CHEV}</button></li>`; }).join('')}</ul>
        <h3>Chiffres clés par thème</h3>
        <ul class="liste">${Object.entries(libelles).map(([l, ids]) => `<li><button class="elt" data-act="fiches-lib" data-arg="${esc(l)}"><span class="plein"><span class="t">${esc(l)}</span><br><span class="d">${etat(ids)}</span></span>${CHEV}</button></li>`).join('')}</ul>`,
    };
  };

  VUES.fichesSession = () => {
    const X = FS;
    if (!X) return VUES.fiches();
    if (X.fini || X.i >= X.ids.length) {
      X.fini = true;
      return {
        titre: 'Bilan des fiches',
        html: `<div class="carte vedette resultat"><div class="chiffre">${X.ids.length}</div><div class="petit">fiches révisées</div></div>
          <div class="carte"><table class="simple"><tr><td>À revoir</td><td class="n">${X.res[0]}</td></tr><tr><td>Difficiles</td><td class="n">${X.res[1]}</td></tr><tr><td>Bien</td><td class="n">${X.res[2]}</td></tr><tr><td>Faciles</td><td class="n">${X.res[3]}</td></tr></table></div>
          <button class="btn bloc" data-act="fin-fiches">Terminer</button>`,
      };
    }
    const f = FI[X.ids[X.i]];
    const rect = f.g === 'chiffres' ? `<div class="petit" style="margin-bottom:8px">${esc(f.tl || '')}</div>${f.r}` : f.g === 'sigles' ? `Que signifie <b>${f.r}</b> ?` : `${f.r}<div class="petit" style="margin-top:8px">Quelle est la différence ?</div>`;
    return {
      titre: `${X.titre} · ${X.i + 1} / ${X.ids.length}`,
      html: `<div class="progression"><i style="width:${pct(X.i, X.ids.length)}%"></i></div>
        <div class="carte fiche" data-act="retourner"><div class="recto">${rect}</div>${X.vu ? `<div class="verso">${f.v}</div>` : '<p class="aide">Touchez pour voir la réponse</p>'}</div>
        ${X.vu ? `<div class="notes4"><button class="btn rouge" data-act="note-fiche" data-arg="0">À revoir<small>aujourd'hui</small></button><button class="btn clair" data-act="note-fiche" data-arg="1">Difficile</button><button class="btn" data-act="note-fiche" data-arg="2">Bien</button><button class="btn or" data-act="note-fiche" data-arg="3">Facile</button></div>` : '<button class="btn bloc" data-act="retourner">Voir la réponse</button>'}
        <button class="btn clair bloc" data-act="quitter-fiches" style="margin-top:12px">Arrêter</button>`,
    };
  };

  VUES.examens = () => {
    const E = S.enCours;
    const meilleur = t => { const l = S.examens.filter(x => x.type === t); if (!l.length) return 'Jamais passé'; const b = l.reduce((m, x) => (x.okA + x.okC > m.okA + m.okC ? x : m)); return `Meilleur : A ${b.okA}/${b.nA} · C ${b.okC}/${b.nC} ${reussi(b) ? '✓' : ''}`; };
    return {
      titre: 'Examens',
      html: `${E ? `<div class="carte conseil"><div class="ligne"><div class="plein"><b>${esc(E.titre)} en cours</b><div class="petit">${Object.keys(E.rep).length} / ${E.ids.length} réponses</div></div><button class="btn" data-go="examen">Reprendre</button></div></div>` : ''}
        <div class="carte"><b>Conditions réelles</b><p class="petit" style="margin:6px 0 0">120 questions, 3 propositions, 2 heures, aucune correction avant la fin. Réussite : 80 % en catégorie A (27 / 33) <b>et</b> 80 % en catégorie C (70 / 87). Visez au moins 90 % ici avant de vous inscrire.</p></div>
        <h3>Examens blancs du manuel</h3>
        <ul class="liste">${[1, 2, 3].map(n => `<li><button class="elt" data-act="examen" data-arg="${n}"><span class="pastille">${n}</span><span class="plein"><span class="t">Examen blanc n° ${n}</span><br><span class="d">${meilleur(String(n))}</span></span>${CHEV}</button></li>`).join('')}</ul>
        <h3>Examens générés</h3>
        <ul class="liste">
          <li><button class="elt" data-act="examen" data-arg="aleatoire"><span class="pastille">∞</span><span class="plein"><span class="t">Examen aléatoire (120 questions, 2 h)</span><br><span class="d">Tiré de toutes les questions, en respectant exactement la grille officielle · ${meilleur('aleatoire')}</span></span>${CHEV}</button></li>
          <li><button class="elt" data-act="examen" data-arg="mini"><span class="pastille">30</span><span class="plein"><span class="t">Mini-examen (30 questions, 30 min)</span><br><span class="d">8 A et 22 C · ${meilleur('mini')}</span></span>${CHEV}</button></li>
        </ul>
        ${S.examens.length ? `<h3>Historique</h3><ul class="liste">${S.examens.slice().reverse().map((x, k) => { const i = S.examens.length - 1 - k; return `<li><button class="elt" data-go="resultat/${i}"><span class="plein"><span class="t">${esc(x.titre)} — ${reussi(x) ? '<span style="color:var(--vert)">réussi</span>' : '<span style="color:var(--rouge)">échoué</span>'}</span><br><span class="d">${new Date(x.date).toLocaleDateString('fr-FR')} · A ${x.okA}/${x.nA} · C ${x.okC}/${x.nC} · ${dureeTxt(x.dur)}</span></span>${CHEV}</button></li>`; }).join('')}</ul>` : ''}`,
    };
  };

  VUES.examen = () => {
    const E = S.enCours;
    if (!E) return VUES.examens();
    E.i = Math.max(0, Math.min(E.i, E.ids.length - 1));
    const id = E.ids[E.i], q = QI[id];
    const nRep = Object.keys(E.rep).length;
    return {
      titre: `${E.titre} · ${E.i + 1} / ${E.ids.length}`,
      html: `<div class="progression"><i style="width:${pct(nRep, E.ids.length)}%"></i></div>
        <div class="carte">${blocQuestion(q, E.perm[id], { choix: E.rep[id] === undefined ? null : E.rep[id], valide: false })}
        <div class="btns"><button class="btn clair" data-act="ex-nav" data-arg="-1" ${E.i ? '' : 'disabled'}>‹ Préc.</button><button class="btn clair" data-act="ex-flag">${E.fl[id] ? '★ Marquée' : '☆ Marquer'}</button><button class="btn" data-act="ex-nav" data-arg="1" ${E.i + 1 < E.ids.length ? '' : 'disabled'}>Suiv. ›</button></div></div>
        <div class="btns"><button class="btn clair" data-act="ex-grille">Vue d'ensemble (${nRep} / ${E.ids.length})</button><button class="btn or" data-act="ex-fin">Terminer</button></div>`,
      apres: () => {
        const maj = () => {
          const reste = Math.round(E.duree - (Date.now() - E.debut) / 1000);
          const m = $('#minuteur');
          if (reste <= 0) { clearInterval(minuterie); minuterie = null; toast('Temps écoulé : l\'examen est corrigé.'); corrigerExamen(); return; }
          m.hidden = false;
          m.textContent = `${Math.floor(reste / 3600) ? Math.floor(reste / 3600) + ':' : ''}${String(Math.floor(reste % 3600 / 60)).padStart(2, '0')}:${String(reste % 60).padStart(2, '0')}`;
          m.classList.toggle('urgent', reste < 300);
        };
        maj();
        if (S.enCours) minuterie = setInterval(maj, 1000);
      },
    };
  };

  VUES.resultat = i => {
    const x = S.examens[Number(i)];
    if (!x) return VUES.examens();
    const ok = reussi(x);
    const lignes = Object.entries(x.pt).sort((a, b) => a[0] - b[0]).map(([t, [b, n]]) => `<tr><td>${t}. ${esc(nomTheme(Number(t)))}</td><td class="n">${b} / ${n}</td><td class="n">${pct(b, n)} %</td></tr>`).join('');
    const fautes = x.ids.filter(id => x.rep[id] !== QI[id].a);
    return {
      titre: 'Résultat',
      html: `<div class="carte vedette resultat"><div class="petit">${esc(x.titre)} · ${new Date(x.date).toLocaleDateString('fr-FR')} · ${dureeTxt(x.dur)}</div>
          <div class="verdict ${ok ? 'ok' : 'ko'}">${ok ? 'Réussi' : 'Échoué'}</div>
          <div class="grille2" style="margin:10px 0 0"><div><div class="chiffre">${x.okA} / ${x.nA}</div><div class="petit">Catégorie A (seuil ${seuil(x.nA)}) ${x.okA >= seuil(x.nA) ? '✓' : '✗'}</div></div><div><div class="chiffre">${x.okC} / ${x.nC}</div><div class="petit">Catégorie C (seuil ${seuil(x.nC)}) ${x.okC >= seuil(x.nC) ? '✓' : '✗'}</div></div></div></div>
        <div class="carte"><h3>Par thème</h3><table class="simple">${lignes}</table></div>
        <div class="btns"><button class="btn" data-go="revue/${i}">Revoir la correction</button>${fautes.length ? `<button class="btn clair" data-act="ex-fautes" data-arg="${i}">Retravailler mes ${fautes.length} erreurs</button>` : ''}</div>
        <p class="petit" style="margin-top:12px">Vos erreurs ont été ajoutées à vos révisions : elles reviendront dans les prochaines séances.</p>`,
    };
  };

  VUES.revue = i => {
    const x = S.examens[Number(i)];
    if (!x) return VUES.examens();
    const items = x.ids.map((id, k) => {
      const q = QI[id], r = x.rep[id], juste = r === q.a;
      return `<div class="carte"><div class="meta"><b>Q${k + 1}</b>${badge(q)}<span>§ ${q.p}</span><span style="color:${juste ? 'var(--vert)' : 'var(--rouge)'};font-weight:700">${juste ? 'juste' : r === undefined ? 'sans réponse' : 'faux'}</span></div>
        <p style="font-weight:600;margin:0 0 8px">${q.q}</p>
        ${r !== undefined && !juste ? `<div style="color:var(--rouge)">✗ ${q.o[r]}</div>` : ''}<div style="color:var(--vert)">✓ ${q.o[q.a]}</div><p class="petit" style="margin:6px 0 0">${q.e}</p></div>`;
    }).join('');
    return {
      titre: 'Correction',
      html: `<div class="choix" style="margin-bottom:12px"><button class="on" data-act="filtre-revue" data-arg="tout">Toutes</button><button data-act="filtre-revue" data-arg="fautes">Erreurs seulement</button></div><div id="revue">${items}</div>`,
    };
  };

  VUES.progres = () => {
    const est = estimation(), vues = nbVues();
    let tot = 0, ok = 0, sec = 0;
    Object.values(S.jours).forEach(j => { tot += j.q; ok += j.ok; sec += j.s; });
    const cartes = Object.values(S.cartes);
    const surs = cartes.filter(c => c.ss).length;
    const t0 = AUJ();
    const barres = [];
    let max = 1;
    for (let k = 27; k >= 0; k--) { const j = S.jours[t0 - k]; const v = j ? j.q + j.f : 0; max = Math.max(max, v); barres.push(v); }
    const svg = `<svg class="graph" viewBox="0 0 280 90" preserveAspectRatio="none">${barres.map((v, k) => `<rect x="${k * 10 + 1}" y="${86 - 80 * v / max}" width="8" height="${Math.max(80 * v / max, v ? 2 : 0)}" rx="2" fill="${k === 27 ? 'var(--or)' : 'var(--bleu-2)'}"/>`).join('')}<line x1="0" y1="86.5" x2="280" y2="86.5" stroke="var(--trait)"/></svg>`;
    return {
      titre: 'Progrès',
      html: `<div class="carte vedette"><b>Score estimé à l'examen</b>
          ${vues >= 40 ? `<div class="grille2" style="margin:10px 0 0"><div><div class="chiffre">${Math.round(est.A * 100)} %</div><div class="petit">Catégorie A ${est.A >= 0.8 ? '✓' : '(objectif 80 %)'}</div></div><div><div class="chiffre">${Math.round(est.C * 100)} %</div><div class="petit">Catégorie C ${est.C >= 0.8 ? '✓' : '(objectif 80 %)'}</div></div></div>` : `<p class="petit">Disponible après 40 questions (${vues} / 40).</p>`}</div>
        <div class="grille2"><div class="carte"><div class="chiffre">${tot}</div><div class="petit">réponses · ${pct(ok, tot)} % justes</div></div><div class="carte"><div class="chiffre">${Math.round(sec / 60)}</div><div class="petit">minutes d'entraînement</div></div></div>
        <div class="carte"><h3>Activité sur 4 semaines</h3>${svg}<div class="petit">Série en cours : ${pluriel(serie(), 'jour')}</div></div>
        <div class="carte"><h3>Maîtrise par thème</h3>
          ${THEMES.map(t => { const ids = Q.filter(q => th(q) === t).map(q => q.id); const e = etatQuestions(ids); const nEx = C.grille.filter(g => g.th === t).reduce((s, g) => s + g.n, 0); return `<div style="margin-bottom:12px" data-go="theme/${t}"><div class="ligne"><span class="plein">${t}. ${esc(nomTheme(t))}</span><span class="petit">${nEx} q.</span></div><div class="barre-p"><i class="m" style="width:${pct(e.m, e.n)}%"></i><i class="e" style="width:${pct(e.e, e.n)}%"></i></div></div>`; }).join('')}
          <div class="legende"><span><i style="background:var(--vert)"></i>maîtrisées</span><span><i style="background:var(--or)"></i>en cours</span><span><i style="background:var(--trait)"></i>non vues</span></div></div>
        <div class="carte"><h3>Points faibles prioritaires</h3>${faibles()}</div>
        <div class="carte"><h3>Calibration</h3><p class="petit" style="margin:0">${surs ? `${pluriel(surs, 'question')} sur lesquelles vous vous êtes trompé en étant sûr. Retravaillez-les dans « S'entraîner ».` : 'Aucune erreur commise en étant sûr pour l\'instant.'}</p></div>`,
    };
  };
  function faibles() {
    const l = C.grille.map(g => { const x = pPar(g.p); return { g, p: x.p, vus: x.vus }; }).filter(x => x.vus >= 2)
      .sort((a, b) => (a.p - b.p) * 1 - (b.g.n - a.g.n) * 0.002).slice(0, 5);
    if (!l.length) return '<p class="petit" style="margin:0">Pas encore assez de réponses.</p>';
    return `<ul class="liste" style="box-shadow:none;margin:0">${l.map(x => `<li><button class="elt" data-act="entr-par" data-arg="${x.g.p}" style="padding:10px 0"><span class="pastille" style="color:var(--cat${x.g.k})">${x.g.k}</span><span class="plein"><span class="t">§ ${x.g.p} · ${Math.round(x.p * 100)} %</span><br><span class="d">${esc(x.g.t)}</span></span>${CHEV}</button></li>`).join('')}</ul>`;
  }

  VUES.reglages = () => {
    const R = S.reglages, android = !!window.AndroidBridge;
    const ch = (act, vals, cur, lbl) => `<div class="choix">${vals.map((v, k) => `<button data-act="${act}" data-arg="${v}" class="${String(cur) === String(v) ? 'on' : ''}">${lbl ? lbl[k] : v}</button>`).join('')}</div>`;
    return {
      titre: 'Réglages',
      html: `<div class="carte"><label class="reg" for="dateEx">Date de l'examen</label><input class="champ" type="date" id="dateEx" value="${esc(R.date)}"></div>
        <div class="carte"><label class="reg">Nouvelles questions par jour</label>${ch('nouv', [5, 10, 15, 20, 30, 50], R.nouv)}<p class="petit" style="margin:6px 0 0">Les révisions dues s'y ajoutent. À l'approche de l'examen, augmentez ce nombre pour voir toutes les questions.</p></div>
        <div class="carte"><label class="reg">Apparence</label>${ch('theme', ['auto', 'light', 'dark'], R.theme, ['Automatique', 'Clair', 'Sombre'])}<div class="sep"></div><label class="reg">Taille du texte</label>${ch('taille', [0.9, 1, 1.12, 1.25], R.taille, ['Petite', 'Normale', 'Grande', 'Très grande'])}</div>
        ${android ? `<div class="carte"><div class="interrupteur"><label class="reg" style="margin:0">Rappel quotidien</label>${ch('rappel-on', ['1', '0'], R.rappel.on ? '1' : '0', ['Activé', 'Désactivé'])}</div>
          <label class="reg" for="heureR" style="margin-top:10px">Heure du rappel</label><input class="champ" type="time" id="heureR" value="${String(R.rappel.h).padStart(2, '0')}:${String(R.rappel.m).padStart(2, '0')}"></div>` : ''}
        <div class="carte"><label class="reg">Sauvegarde de la progression</label><p class="petit" style="margin:0 0 10px">Votre progression est enregistrée sur ce téléphone. Exportez-la régulièrement : elle vous servira si vous changez de téléphone ou réinstallez l'application.</p>
          <div class="btns"><button class="btn clair" data-act="exporter">Exporter</button><label class="btn clair" for="fichierImport">Importer</label></div><input type="file" id="fichierImport" accept=".json,application/json,text/plain" hidden></div>
        <div class="carte"><label class="reg">Recommencer à zéro</label><button class="btn rouge bloc" data-act="reinit">Effacer toute ma progression</button></div>
        <div class="carte petit">Certif AMF · contenu conforme au programme officiel de l'AMF (instruction DOC-2010-09, version du 14 septembre 2026) · ${Q.length} questions · ${C.fiches.length} fiches. Application indépendante, non affiliée à l'AMF.</div>`,
      apres: () => {
        $('#dateEx').addEventListener('change', e => { S.reglages.date = e.target.value; sauver(); toast('Date enregistrée'); });
        const h = $('#heureR');
        if (h) h.addEventListener('change', e => { const [a, b] = e.target.value.split(':').map(Number); S.reglages.rappel.h = a || 0; S.reglages.rappel.m = b || 0; appliquerRappel(); sauver(); toast('Heure du rappel enregistrée'); });
        $('#fichierImport').addEventListener('change', importer);
      },
    };
  };

  // ------------------------------------------------------------------ actions
  const ACTIONS = {
    annuler: fermerModale,
    'valider-modale': () => { const f = rappelOk; fermerModale(); if (f) f(); },
    demarrer: () => { const d = $('#dateEx'); if (d) S.reglages.date = d.value; S.reglages.intro = true; sauver(); afficher('accueil'); },
    nouv: (a, el) => { S.reglages.nouv = Number(a); sauver(); el.parentNode.querySelectorAll('button').forEach(b => b.classList.toggle('on', b === el)); },
    theme: (a, el) => { S.reglages.theme = a; appliquerApparence(); sauver(); el.parentNode.querySelectorAll('button').forEach(b => b.classList.toggle('on', b === el)); },
    taille: (a, el) => { S.reglages.taille = Number(a); appliquerApparence(); sauver(); el.parentNode.querySelectorAll('button').forEach(b => b.classList.toggle('on', b === el)); },
    'rappel-on': (a, el) => { S.reglages.rappel.on = a === '1'; appliquerRappel(); sauver(); el.parentNode.querySelectorAll('button').forEach(b => b.classList.toggle('on', b === el)); toast(S.reglages.rappel.on ? 'Rappel activé' : 'Rappel désactivé'); },
    seance: () => lancer(seanceDuJour(), 'Séance du jour'),
    sprint: () => {
      const d = dues().sort((a, b) => prioriteDue(b) - prioriteDue(a)).slice(0, 5);
      const n = nouvelles(10 - d.length);
      let ids = d.concat(n);
      if (ids.length < 10) ids = ids.concat(tirage(ENTR.filter(q => !ids.includes(q.id)), q => 1.2 - (pq(q.id) || 0.45), 10 - ids.length).map(q => q.id));
      lancer(entrelacer(ids), 'Sprint');
    },
    catA: () => {
      const cands = ENTR.filter(q => q.k === 'A');
      lancer(entrelacer(tirage(cands, q => { const p = pq(q.id); return p === null ? 1.2 : 1.05 - p; }, 15).map(q => q.id)), 'Catégorie A');
    },
    erreurs: () => {
      const ids = Object.keys(S.cartes).filter(id => QI[id] && !S.cartes[id].ok);
      if (!ids.length) { toast('Aucune erreur en attente : bravo.'); return; }
      lancer(entrelacer(melanger(ids).slice(0, 25)), 'Mes erreurs');
    },
    sures: () => lancer(entrelacer(Object.keys(S.cartes).filter(id => QI[id] && S.cartes[id].ss).slice(0, 25)), 'Idées fausses'),
    'entr-chap': cid => lancer(choixCible(ENTR.filter(q => q.c === cid), 15), 'Chapitre'),
    'entr-theme': t => lancer(choixCible(ENTR.filter(q => th(q) === Number(t)), 15), `Thème ${t}`),
    'entr-par': p => lancer(choixCible(ENTR.filter(q => q.p === p), 12), `§ ${p}`),
    verifier: sid => { S.lu[sid] = Date.now(); sauver(); const c = SEC[sid].c; lancer(choixCible(ENTR.filter(q => q.c === c.id), 5), 'Vérification'); },
    lu: sid => { S.lu[sid] = Date.now(); sauver(); const x = SEC[sid]; const suiv = x.c.s[x.i + 1]; toast('Section marquée comme lue'); afficher('sec/' + (suiv ? suiv.id : sid)); },
    sec: sid => { afficher('sec/' + sid); },
    'voir-cours': cid => { modale(`<p>Ouvrir le cours de ce chapitre ? La séance en cours sera conservée : utilisez le bouton retour pour y revenir.</p><div class="btns"><button class="btn clair" data-act="annuler">Annuler</button><button class="btn" data-act="ouvrir-chap" data-arg="${cid}">Ouvrir</button></div>`); },
    'ouvrir-chap': cid => { fermerModale(); aller('chap/' + cid); },
    choisir: a => {
      if (routeCourante === 'session') { if (SESSION.valide) return; SESSION.choix = Number(a); afficher('session'); return; }
      if (routeCourante === 'examen') { const E = S.enCours; E.rep[E.ids[E.i]] = Number(a); sauver(); afficher('examen'); }
    },
    valider: a => {
      const X = SESSION; if (X.choix === null || X.valide) return;
      const id = X.ids[X.i], q = QI[id], juste = X.choix === q.a, sur = a === '1';
      const neuve = noter(id, juste, sur);
      const j = jour(); j.q++; if (juste) j.ok++; if (neuve) j.nv++;
      j.s += Math.min(120, Math.round((Date.now() - X.tq) / 1000));
      X.res.push({ id, juste, sur });
      if (!juste && !X.repris.has(id)) { X.repris.add(id); X.ids.splice(Math.min(X.ids.length, X.i + 4), 0, id); }
      X.valide = true; sauver(); afficher('session');
      const v = $('.retour-q'); if (v) v.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    },
    suivante: () => { const X = SESSION; X.i++; X.choix = null; X.valide = false; X.ordre = null; afficher('session'); },
    'quitter-session': () => { if (!SESSION.res.length) { const r = retourDe(); SESSION = null; pile.length = 0; afficher(r); } else confirmer('Arrêter la séance ? Vos réponses sont enregistrées.', 'Arrêter', finirSession); },
    'fin-session': () => { const r = retourDe(); SESSION = null; pile.length = 0; afficher(r === 'session' ? 'accueil' : r); },
    'refaire-fautes': () => { const f = [...new Set(SESSION.res.filter(r => !r.juste).map(r => r.id))]; const r = SESSION.retourRoute; lancer(melanger(f), 'Mes erreurs', { retour: r }); },
    'fiches-jour': () => {
      let ids = fichesDues().map(f => f.id);
      if (ids.length < 10) ids = ids.concat(melanger(C.fiches.filter(f => !S.fiches[f.id] && f.g === 'chiffres').map(f => f.id)).slice(0, 10 - ids.length));
      lancerFiches(melanger(ids).slice(0, 40), 'Fiches du jour');
    },
    'fiches-groupe': g => lancerFiches(ordreFiches(C.fiches.filter(f => f.g === g)), { chiffres: 'Chiffres clés', confusions: 'Confusions', sigles: 'Sigles' }[g]),
    'fiches-lib': l => lancerFiches(ordreFiches(C.fiches.filter(f => f.tl === l)), 'Chiffres clés'),
    retourner: () => { if (FS && !FS.vu) { FS.vu = true; afficher('fichesSession'); } },
    'note-fiche': g => { g = Number(g); const id = FS.ids[FS.i]; noterFiche(id, g); FS.res[g]++; jour().f++; if (g === 0 && FS.ids.indexOf(id, FS.i + 1) < 0) FS.ids.splice(Math.min(FS.ids.length, FS.i + 5), 0, id); FS.i++; FS.vu = false; sauver(); afficher('fichesSession'); },
    'quitter-fiches': () => { FS.fini = true; sauver(); afficher('fichesSession'); },
    'fin-fiches': () => quitterFiches(),
    examen: type => {
      const lancerEx = () => demarrerExamen(type);
      const txt = type === 'mini' ? '30 questions en 30 minutes, sans correction avant la fin.' : '120 questions en 2 heures, sans correction avant la fin. Installez-vous au calme, comme le jour J.';
      if (S.enCours) confirmer(`Un examen est déjà en cours (${S.enCours.titre}). Le remplacer par un nouveau ?`, 'Remplacer', lancerEx, true);
      else confirmer(txt, 'Commencer', lancerEx);
    },
    'ex-nav': d => { const E = S.enCours; E.i += Number(d); sauver(); afficher('examen'); },
    'ex-flag': () => { const E = S.enCours, id = E.ids[E.i]; if (E.fl[id]) delete E.fl[id]; else E.fl[id] = 1; sauver(); afficher('examen'); },
    'ex-grille': () => {
      const E = S.enCours;
      modale(`<h3>Vue d'ensemble</h3><p class="petit">Touchez un numéro pour y aller. Bleu : répondu ; point orange : marquée.</p><div class="grille-q">${E.ids.map((id, k) => `<button class="${E.rep[id] !== undefined ? 'rep' : ''} ${E.fl[id] ? 'fl' : ''} ${k === E.i ? 'cur' : ''}" data-act="ex-aller" data-arg="${k}">${k + 1}</button>`).join('')}</div><div class="btns" style="margin-top:14px"><button class="btn clair" data-act="annuler">Fermer</button></div>`);
    },
    'ex-aller': k => { fermerModale(); S.enCours.i = Number(k); sauver(); afficher('examen'); },
    'ex-fin': () => {
      const E = S.enCours, manque = E.ids.length - Object.keys(E.rep).length;
      confirmer(manque ? `Il reste ${pluriel(manque, 'question')} sans réponse (comptée${manque > 1 ? 's' : ''} fausse${manque > 1 ? 's' : ''}). Terminer quand même ?` : 'Terminer et voir la correction ?', 'Terminer', corrigerExamen);
    },
    'ex-fautes': i => { const x = S.examens[Number(i)]; lancer(entrelacer(x.ids.filter(id => x.rep[id] !== QI[id].a)), 'Erreurs d\'examen'); },
    'filtre-revue': (a, el) => {
      el.parentNode.querySelectorAll('button').forEach(b => b.classList.toggle('on', b === el));
      document.querySelectorAll('#revue > .carte').forEach(c => { c.hidden = a === 'fautes' && /juste<\/span>/.test(c.querySelector('.meta').innerHTML); });
    },
    exporter: () => {
      const nom = `certif-amf-sauvegarde-${new Date().toISOString().slice(0, 10)}.json`;
      const txt = JSON.stringify(S);
      if (window.AndroidBridge && window.AndroidBridge.enregistrer) {
        toast(window.AndroidBridge.enregistrer(nom, txt) ? 'Sauvegarde enregistrée dans « Téléchargements ».' : 'Échec de l\'enregistrement.');
        return;
      }
      const a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([txt], { type: 'application/json' }));
      a.download = nom; document.body.appendChild(a); a.click(); a.remove();
      toast('Sauvegarde téléchargée.');
    },
    reinit: () => confirmer('Effacer toute votre progression ? Cette action est définitive (exportez d\'abord si besoin).', 'Effacer', () => { S = defaut(); S.reglages.intro = true; sauver(); appliquerApparence(); pile.length = 0; afficher('accueil'); toast('Progression effacée.'); }, true),
  };
  function choixCible(qs, n) { // pour un entraînement ciblé : d'abord dues, puis jamais vues, puis les plus fragiles
    const t = AUJ();
    const due = qs.filter(q => S.cartes[q.id] && S.cartes[q.id].d <= t);
    const neuves = melanger(qs.filter(q => !S.cartes[q.id]));
    const autres = qs.filter(q => S.cartes[q.id] && S.cartes[q.id].d > t).sort((a, b) => pq(a.id) - pq(b.id));
    return entrelacer(melanger(due).concat(neuves, autres).slice(0, n).map(q => q.id));
  }
  function ordreFiches(fs) {
    const t = AUJ();
    const due = fs.filter(f => S.fiches[f.id] && S.fiches[f.id].d <= t);
    const neuves = fs.filter(f => !S.fiches[f.id]);
    const autres = fs.filter(f => S.fiches[f.id] && S.fiches[f.id].d > t);
    return melanger(due).concat(melanger(neuves), melanger(autres)).slice(0, 20).map(f => f.id);
  }
  function importer(e) {
    const f = e.target.files && e.target.files[0];
    if (!f) return;
    const r = new FileReader();
    r.onload = () => {
      let d;
      try { d = JSON.parse(r.result); } catch (x) { toast('Fichier illisible.'); return; }
      if (!d || d.v !== 1 || typeof d.cartes !== 'object') { toast('Ce fichier n\'est pas une sauvegarde Certif AMF.'); return; }
      confirmer('Remplacer votre progression actuelle par celle de la sauvegarde ?', 'Importer', () => {
        const n = defaut();
        S = Object.assign(n, d); S.reglages = Object.assign(n.reglages, d.reglages || {});
        sauver(); appliquerApparence(); appliquerRappel(); pile.length = 0; afficher('accueil'); toast('Progression importée.');
      });
    };
    r.readAsText(f);
  }
  function appliquerApparence() {
    const R = S.reglages;
    if (R.theme === 'auto') delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme = R.theme;
    document.documentElement.style.setProperty('--fs', (16 * R.taille) + 'px');
    try { // couleur de la barre de navigation Android assortie à la barre d'onglets
      if (window.AndroidBridge && window.AndroidBridge.barres) {
        const c = getComputedStyle(document.documentElement).getPropertyValue('--carte').trim();
        window.AndroidBridge.barres(c, c.toUpperCase() === '#FFFFFF');
      }
    } catch (e) { /* hors Android */ }
  }
  if (window.matchMedia) {
    const mq = window.matchMedia('(prefers-color-scheme: dark)');
    const suivre = () => { if (S.reglages.theme === 'auto') appliquerApparence(); };
    if (mq.addEventListener) mq.addEventListener('change', suivre); else if (mq.addListener) mq.addListener(suivre);
  }
  function appliquerRappel() {
    const R = S.reglages.rappel;
    try { if (window.AndroidBridge && window.AndroidBridge.rappel) window.AndroidBridge.rappel(!!R.on, R.h, R.m); } catch (e) { /* hors Android */ }
  }

  // ------------------------------------------------------------------ textes
  const CONSEILS = [
    'Se tester est plus efficace que relire : chaque QCM répondu de mémoire renforce le souvenir bien plus qu\'une lecture.',
    'Quand vous hésitez, dites-le : l\'application espace moins vite ces questions et vous évitez les fausses certitudes.',
    'La catégorie A ne pardonne pas : 27 bonnes réponses sur 33 sont exigées, sans compensation avec la catégorie C.',
    'La finance durable compte 15 questions à l\'examen, plus que tout le thème 1 : ne la négligez pas.',
    'Le thème 6 (relations clients) pèse 25 questions, dont 16 de catégorie A : c\'est le cœur de l\'examen.',
    'Mieux vaut 20 minutes chaque jour que 3 heures le dimanche : l\'espacement fait gagner beaucoup de temps.',
    'Après une erreur, lisez l\'explication puis reformulez la règle avec vos mots : c\'est ce qui la fixe.',
    'Dormir consolide ce que vous avez appris dans la journée : évitez les nuits blanches avant l\'examen.',
    'Faites un examen blanc complet chaque semaine pendant le dernier mois, en conditions réelles.',
    'Lisez chaque proposition jusqu\'au bout : les pièges tiennent souvent à un mot (« toujours », « uniquement », « jamais »).',
    'Les chiffres clés (seuils, délais, montants) rapportent des points faciles : révisez les fiches quelques minutes par jour.',
    'Mélanger les thèmes est plus difficile sur le moment, mais beaucoup plus efficace le jour de l\'examen.',
  ];
  const METHODE = `
    <div class="carte vedette"><h2 style="margin-top:0">Apprendre pour retenir, pas pour avoir l'impression de savoir</h2>
    <p>L'application applique les principes d'apprentissage les mieux établis par la recherche en psychologie cognitive. Voici ce qu'elle fait pour vous, et ce que vous pouvez faire de votre côté.</p></div>
    <div class="carte"><h3>1. Se tester plutôt que relire</h3><p>Chercher une réponse de mémoire renforce le souvenir bien plus qu'une relecture : c'est l'<b>effet de test</b> (pratique de récupération). Relire donne une impression de familiarité trompeuse. L'application vous fait donc répondre à des QCM dès le début, y compris juste après la lecture d'une section (« Me tester »).</p></div>
    <div class="carte"><h3>2. Espacer les révisions</h3><p>Une information révisée au moment où elle commence à s'effacer est retenue beaucoup plus longtemps : c'est la <b>répétition espacée</b>. Chaque question réussie revient après 1 jour, puis 3 jours, puis à des intervalles de plus en plus longs ; une question manquée revient dans la séance, puis le lendemain. La « séance du jour » calcule tout cela pour vous.</p></div>
    <div class="carte"><h3>3. Mélanger les thèmes</h3><p>Alterner les sujets oblige le cerveau à identifier le bon raisonnement à chaque question, exactement comme le jour de l'examen : c'est l'<b>entrelacement</b>. Les séances évitent deux questions de suite du même thème.</p></div>
    <div class="carte"><h3>4. Mesurer sa confiance</h3><p>Valider « sûr » ou « j'hésite » vous apprend à <b>évaluer ce que vous savez vraiment</b>. Une erreur commise en étant sûr révèle une idée fausse : elle est traitée en priorité. Une bonne réponse hésitante revient plus vite qu'une réponse sûre.</p></div>
    <div class="carte"><h3>5. Travailler là où sont les points</h3><p>Les nouvelles questions sont choisies selon le <b>poids de chaque paragraphe dans la grille officielle</b>, avec un bonus pour la catégorie A (80 % exigés sur 33 questions) et pour vos points faibles. L'estimation de score vous dit où vous en êtes par rapport au seuil de 80 %.</p></div>
    <div class="carte"><h3>6. Comprendre avant de mémoriser</h3><p>Chaque correction explique le <b>pourquoi</b>. Après une erreur, lisez l'explication et reformulez la règle avec vos propres mots ; au besoin, ouvrez le cours. Les encadrés « Comprendre », « Piège d'examen » et « Mémo » du cours servent à cela.</p></div>
    <div class="carte"><h3>7. Les fiches pour les chiffres</h3><p>Seuils, délais et montants se retiennent mieux en <b>fiches de mémorisation</b> : lisez la question, cherchez la réponse de tête, retournez, notez-vous honnêtement. L'application programme la prochaine révision.</p></div>
    <div class="carte"><h3>8. S'entraîner dans les conditions réelles</h3><p>Les <b>examens blancs</b> (120 questions, 2 heures, sans correction avant la fin) habituent à la durée et au rythme. Les examens aléatoires respectent exactement la répartition officielle des questions par paragraphe.</p></div>
    <div class="carte"><h3>Le plan conseillé</h3>
      <ul><li><b>Chaque jour (20 à 30 min)</b> : la séance du jour, quelques fiches, une ou deux sections de cours.</li>
      <li><b>Semaines 1 à 4</b> : lire le cours thème par thème (en commençant par le thème 6 et la finance durable) et se tester après chaque section ; 15 à 20 nouvelles questions par jour.</li>
      <li><b>Semaine 5</b> : premier examen blanc, puis travail ciblé sur les paragraphes les plus faibles ; 30 nouvelles questions par jour pour avoir tout vu.</li>
      <li><b>Semaine 6</b> : deux autres examens blancs et des examens aléatoires ; inscription quand vous dépassez 90 % en A et en C.</li>
      <li><b>La veille</b> : fiches de chiffres clés et erreurs récentes, puis une vraie nuit de sommeil.</li></ul></div>
    <div class="carte petit">Références : Roediger et Karpicke (2006) sur l'effet de test ; Cepeda et al. (2006) sur l'espacement ; Rohrer et Taylor (2007) sur l'entrelacement ; Dunlosky et al. (2013) sur l'efficacité comparée des techniques d'apprentissage.</div>`;

  // ------------------------------------------------------------------ démarrage
  appliquerApparence();
  appliquerRappel();
  afficher('accueil');
})();
