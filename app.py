import streamlit as st
import os

# Import fungsi render halaman dari folder views
from views.home import render_home
from views.chat import render_chat
from views.repository import render_repository

# Konfigurasi Halaman Utama (Wajib Wide)
st.set_page_config(page_title="Nusantara HUB", layout="wide")

# --- SISTEM PENYAMBUNG CSS GLOBAL VIA ASSETS ---
current_dir = os.path.dirname(os.path.abspath(__file__))
css_path = os.path.join(current_dir, "assets", "styles.css")

if os.path.exists(css_path):
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


st.markdown("""
    <style>
    /* 1. Singkirkan total header bawaan Streamlit */
    [data-testid="stHeader"] {
        display: none !important;
    }
    
    /* 2. Normalkan padding utama Streamlit agar scrollbar lancar */
    .block-container {
        padding-top: 0px !important;
        padding-bottom: 3rem !important;
        padding-left: 3rem !important;
        padding-right: 3rem !important;
        max-width: 100% !important;
    }
    
    /* 3. DESAIN NAVBAR UTAMA */
    .custom-html-navbar {
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        right: 0 !important;
        height: 90px !important;
        background-color: #FDFBF7 !important;
        border-bottom: 4px solid #1E232A !important;
        z-index: 9999999 !important;
        display: flex !important;
        justify-content: space-between !important;
        align-items: center !important;
        padding: 0px 4rem !important;
    }
    
    /* 4. DESAIN LOGO - WARNA SOLID ORANGE */
    .nav-logo {
        font-size: 28px !important;
        font-weight: 900 !important;
        color: #FF6B35 !important;
        font-family: 'Arial Black', Gadget, sans-serif !important;
        letter-spacing: -0.5px !important;
        text-decoration: none !important;
    }
    
    /* 5. Bungkus Tombol Menu Kanan */
    .nav-menu-right {
        display: flex !important;
        gap: 20px !important;
    }
    
    /* 6. Desain Tombol Menu Link */
    .nav-link-btn {
        background-color: #FFF275 !important;               
        color: #1E232A !important;
        font-weight: 900 !important;
        font-family: 'Courier New', Courier, monospace !important;
        text-decoration: none !important;
        padding: 10px 25px !important;
        border: 3px solid #1E232A !important;
        box-shadow: 4px 4px 0px #1E232A !important;
        border-radius: 4px !important;
        font-size: 14px !important;
        transition: all 0.1s ease !important;
    }
    .nav-link-btn:hover {
        background-color: #FFDE4D !important;
        transform: translate(-1px, -1px) !important;
        box-shadow: 5px 5px 0px #1E232A !important;
    }
    .nav-link-btn:active {
        transform: translate(2px, 2px) !important;
        box-shadow: 2px 2px 0px #1E232A !important;
    }
    
    /* 7. Dorong Konten Halaman Utama ke Bawah */
    div.brutal-page-body {
        margin-top: 130px !important;
        position: relative !important;
        z-index: 10 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Mengambil parameter "?p=" dari URL browser, default-nya 'Home'
query_params = st.query_params

if "p" in query_params:
    st.session_state.page = query_params["p"]
else:
    st.session_state.page = "Home"

if "last_checked_page" not in st.session_state:
    st.session_state.last_checked_page = st.session_state.page

if st.session_state.page == "Chat" and st.session_state.last_checked_page != "Chat":
    if "current_session" in st.session_state:
        del st.session_state["current_session"]

st.session_state.last_checked_page = st.session_state.page


# RENDER FIXED NAVBAR
st.markdown("""
    <div class="custom-html-navbar">
        <div class="nav-logo">Nusantara HUB</div>
        <div class="nav-menu-right">
            <a href="/?p=Home" target="_self" class="nav-link-btn"> HOME</a>
            <a href="/?p=Chat" target="_self" class="nav-link-btn"> CHAT</a>
            <a href="/?p=Repository" target="_self" class="nav-link-btn"> REPOSITORY</a>
        </div>
    </div>
""", unsafe_allow_html=True)


# RENDER KONTEN UTAMA 
st.markdown('<div class="brutal-page-body">', unsafe_allow_html=True)

if st.session_state.page == 'Home':
    render_home()
elif st.session_state.page == 'Chat':
    render_chat()
elif st.session_state.page == 'Repository':
    render_repository()

st.markdown('</div>', unsafe_allow_html=True)