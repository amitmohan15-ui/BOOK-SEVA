"""
pwa_helper.py - PWA Integration for Streamlit
Provides mobile-first meta tags and mobile installation guidance.
"""
import streamlit as st


def inject_pwa_headers():
    """
    Injects mobile-friendly PWA metadata safely without cross-origin iframe errors.
    """
    st.markdown("""
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="default">
    <meta name="apple-mobile-web-app-title" content="Book Seva">
    <meta name="theme-color" content="#E65100">
    <meta name="mobile-web-app-capable" content="yes">
    """, unsafe_allow_html=True)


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
                <h4 style="margin: 0; color: #E65100; font-weight: 700;">Install Book Seva on Your Mobile Screen</h4>
                <p style="margin: 4px 0 0 0; color: #5D4037; font-size: 14px;">
                    Fast, lightweight, and opens in fullscreen directly from your phone's home screen.
                </p>
            </div>
        </div>
        <div style="margin-top: 14px; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px;">
            <div style="background: #FFF; padding: 12px 14px; border-radius: 8px; border-left: 4px solid #E65100;">
                <strong>🤖 Android / Chrome:</strong><br>
                Tap the browser menu (<strong>⋮</strong> in top right) &rarr; Tap <strong>"Install app"</strong> or <strong>"Add to Home screen"</strong>.
            </div>
            <div style="background: #FFF; padding: 12px 14px; border-radius: 8px; border-left: 4px solid #FB8C00;">
                <strong>🍏 iPhone / Safari:</strong><br>
                Tap the <strong>Share</strong> button (<span style="font-size: 14px;">⎙ / ⬆</span> at the bottom) &rarr; Scroll down & tap <strong>"Add to Home Screen"</strong>.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
