"""
pwa_helper.py - PWA Integration for Streamlit
Injects Web App Manifest, Service Worker registration, and mobile install guidance.
"""
import streamlit as st
import streamlit.components.v1 as components


def inject_pwa_headers():
    """
    Injects PWA service worker and metadata into the Streamlit web environment.
    """
    pwa_code = """
    <script>
    // Service Worker Registration for Book Seva PWA
    if ('serviceWorker' in navigator) {
        window.addEventListener('load', function() {
            navigator.serviceWorker.register('/sw.js')
                .then(function(reg) {
                    console.log('Book Seva PWA Service Worker registered:', reg.scope);
                })
                .catch(function(err) {
                    console.log('PWA ServiceWorker registration notice (expected on some sandboxed iframes):', err);
                });
        });
    }

    // Capture install prompt for PWA
    let deferredPrompt;
    window.addEventListener('beforeinstallprompt', (e) => {
        e.preventDefault();
        deferredPrompt = e;
        const installBtn = parent.document.getElementById('pwa-install-banner');
        if (installBtn) {
            installBtn.style.display = 'block';
        }
    });
    </script>
    """
    components.html(pwa_code, height=0, width=0)


def render_pwa_install_guide():
    """
    Displays an aesthetic mobile-friendly PWA installation guide card.
    """
    st.markdown("""
    <div style="background: linear-gradient(135deg, #FFF3E0 0%, #FFE0B2 100%);
                border: 1px solid #FFB74D; border-radius: 12px; padding: 16px 20px; margin: 15px 0;">
        <div style="display: flex; align-items: center; gap: 12px;">
            <span style="font-size: 28px;">📱</span>
            <div>
                <h4 style="margin: 0; color: #E65100; font-weight: 700;">Install Book Seva as a Mobile App (PWA)</h4>
                <p style="margin: 4px 0 0 0; color: #5D4037; font-size: 14px;">
                    Fast, offline-ready, and works directly from your home screen on any phone.
                </p>
            </div>
        </div>
        <div style="margin-top: 12px; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px;">
            <div style="background: #FFF; padding: 10px 14px; border-radius: 8px; border-left: 4px solid #E65100;">
                <strong>🤖 Android / Chrome:</strong><br>
                Tap browser menu (<strong>⋮</strong>) &rarr; Select <strong>"Install app"</strong> or <strong>"Add to Home screen"</strong>.
            </div>
            <div style="background: #FFF; padding: 10px 14px; border-radius: 8px; border-left: 4px solid #FB8C00;">
                <strong>🍏 iPhone / Safari:</strong><br>
                Tap the <strong>Share</strong> button (<span style="font-size: 14px;">⎙ / ⬆</span>) &rarr; Scroll and tap <strong>"Add to Home Screen"</strong>.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
