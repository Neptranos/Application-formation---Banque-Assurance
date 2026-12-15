package fr.certifamf.app;

import android.Manifest;
import android.app.Activity;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.MediaStore;
import android.view.View;
import android.view.WindowInsets;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.LinearLayout;
import android.view.WindowInsetsController;
import android.widget.Toast;

import androidx.webkit.WebViewAssetLoader;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

public class MainActivity extends Activity {
    private static final String HOTE = "appassets.androidplatform.net";
    private static final String ACCUEIL = "https://" + HOTE + "/assets/www/index.html";
    private static final int CHOIX_FICHIER = 41;

    private WebView webView;
    private View haut, bas;
    private ValueCallback<Uri[]> rappelFichier;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        LinearLayout racine = new LinearLayout(this);
        racine.setOrientation(LinearLayout.VERTICAL);
        racine.setBackgroundColor(Color.parseColor("#1B3A6B"));
        haut = new View(this);
        haut.setBackgroundColor(Color.parseColor("#1B3A6B"));
        bas = new View(this);
        bas.setBackgroundColor(getResources().getColor(R.color.fond, getTheme()));
        webView = new WebView(this);
        racine.addView(haut, new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, 0));
        racine.addView(webView, new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f));
        racine.addView(bas, new LinearLayout.LayoutParams(LinearLayout.LayoutParams.MATCH_PARENT, 0));
        setContentView(racine);
        bordABord();
        barreNavClaire((getResources().getConfiguration().uiMode & android.content.res.Configuration.UI_MODE_NIGHT_MASK) != android.content.res.Configuration.UI_MODE_NIGHT_YES);

        // Affichage bord à bord (imposé depuis Android 15) : on réserve la place des barres
        // système et du clavier.
        racine.setOnApplyWindowInsetsListener((v, insets) -> {
            int g, h, d, b;
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                android.graphics.Insets i = insets.getInsets(
                        WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout() | WindowInsets.Type.ime());
                g = i.left; h = i.top; d = i.right; b = i.bottom;
            } else {
                g = insets.getSystemWindowInsetLeft(); h = insets.getSystemWindowInsetTop();
                d = insets.getSystemWindowInsetRight(); b = insets.getSystemWindowInsetBottom();
            }
            v.setPadding(g, 0, d, 0);
            haut.getLayoutParams().height = h;
            bas.getLayoutParams().height = b;
            haut.requestLayout();
            bas.requestLayout();
            return insets;
        });

        final WebViewAssetLoader chargeur = new WebViewAssetLoader.Builder()
                .setDomain(HOTE)
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        WebSettings s = webView.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100);
        s.setMediaPlaybackRequiresUserGesture(true);

        webView.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return chargeur.shouldInterceptRequest(request.getUrl());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri u = request.getUrl();
                if (HOTE.equals(u.getHost())) return false;
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, u));
                } catch (Exception e) {
                    Toast.makeText(MainActivity.this, "Lien impossible à ouvrir", Toast.LENGTH_SHORT).show();
                }
                return true;
            }
        });

        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView w, ValueCallback<Uri[]> cb, FileChooserParams p) {
                if (rappelFichier != null) rappelFichier.onReceiveValue(null);
                rappelFichier = cb;
                Intent i = new Intent(Intent.ACTION_GET_CONTENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("*/*");
                try {
                    startActivityForResult(Intent.createChooser(i, "Choisir une sauvegarde"), CHOIX_FICHIER);
                } catch (Exception e) {
                    rappelFichier = null;
                    return false;
                }
                return true;
            }
        });

        webView.addJavascriptInterface(new Pont(), "AndroidBridge");

        if (savedInstanceState != null) webView.restoreState(savedInstanceState);
        else webView.loadUrl(ACCUEIL);
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        super.onSaveInstanceState(outState);
        webView.saveState(outState);
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == CHOIX_FICHIER && rappelFichier != null) {
            Uri[] r = null;
            if (resultCode == RESULT_OK && data != null && data.getData() != null) r = new Uri[]{data.getData()};
            rappelFichier.onReceiveValue(r);
            rappelFichier = null;
        }
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        webView.evaluateJavascript("(window.appBack && window.appBack()) ? 'oui' : 'non'", r -> {
            if (r == null || !r.contains("oui")) finish();
        });
    }

    @Override
    protected void onPause() {
        super.onPause();
        webView.evaluateJavascript("window.appPause && window.appPause()", null);
    }

    /** Même affichage bord à bord sur toutes les versions : l'application dessine elle-même
     *  le fond des barres système (vues « haut » et « bas »). */
    @SuppressWarnings("deprecation")
    private void bordABord() {
        getWindow().setStatusBarColor(Color.TRANSPARENT);
        getWindow().setNavigationBarColor(Color.TRANSPARENT);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) getWindow().setNavigationBarContrastEnforced(false);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
            getWindow().setDecorFitsSystemWindows(false);
        } else {
            getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                    | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        }
    }

    @SuppressWarnings("deprecation")
    private void barreNavClaire(boolean claire) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
            WindowInsetsController c = getWindow().getInsetsController();
            if (c == null) return;
            int nav = WindowInsetsController.APPEARANCE_LIGHT_NAVIGATION_BARS;
            c.setSystemBarsAppearance(claire ? nav : 0, nav | WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS);
        } else if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            View d = getWindow().getDecorView();
            int f = d.getSystemUiVisibility() & ~View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
            f = claire ? (f | View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR) : (f & ~View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);
            d.setSystemUiVisibility(f);
        }
    }

    /** Fonctions natives appelées depuis l'application web. */
    private class Pont {
        @JavascriptInterface
        public void partager(String titre, String texte) {
            Intent i = new Intent(Intent.ACTION_SEND);
            i.setType("text/plain");
            i.putExtra(Intent.EXTRA_SUBJECT, titre);
            i.putExtra(Intent.EXTRA_TEXT, texte);
            runOnUiThread(() -> startActivity(Intent.createChooser(i, titre)));
        }

        @JavascriptInterface
        public boolean enregistrer(String nom, String contenu) {
            byte[] octets = contenu.getBytes(StandardCharsets.UTF_8);
            try {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                    ContentValues v = new ContentValues();
                    v.put(MediaStore.Downloads.DISPLAY_NAME, nom);
                    v.put(MediaStore.Downloads.MIME_TYPE, "application/json");
                    v.put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS);
                    Uri u = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v);
                    if (u == null) return false;
                    try (OutputStream o = getContentResolver().openOutputStream(u)) {
                        if (o == null) return false;
                        o.write(octets);
                    }
                } else {
                    File f = new File(getExternalFilesDir(null), nom);
                    try (FileOutputStream o = new FileOutputStream(f)) { o.write(octets); }
                }
                return true;
            } catch (Exception e) {
                return false;
            }
        }

        @JavascriptInterface
        public void rappel(boolean actif, int heure, int minute) {
            if (actif && Build.VERSION.SDK_INT >= 33
                    && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
                runOnUiThread(() -> requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 7));
            }
            Rappel.enregistrer(MainActivity.this, actif, heure, minute);
        }

        @JavascriptInterface
        public void barres(String couleurBas, boolean claire) {
            runOnUiThread(() -> {
                try {
                    bas.setBackgroundColor(Color.parseColor(couleurBas));
                } catch (Exception e) {
                    return;
                }
                barreNavClaire(claire);
            });
        }

        @JavascriptInterface
        public String version() {
            return "android";
        }
    }
}
