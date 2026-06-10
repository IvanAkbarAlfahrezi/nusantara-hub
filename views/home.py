import streamlit as st

def render_home():
    # Hero Section
    st.markdown("""
        <div style='text-align: center; margin-top: 10px; margin-bottom: 30px;'>
            <div style='background-color: #FFDE4D; border: 3px solid #1E232A; display: inline-block; padding: 6px 20px; font-weight: bold; font-size: 14px; margin-bottom: 20px; transform: rotate(-1deg); box-shadow: 3px 3px 0px #1E232A;'>
                NUSANTARA HUB CHATBOT
            </div>
            <h1 class="huge-title">
                Jelajahi <span class="highlight-pink">Olahraga</span> dan <br>
                <span class="highlight-orange">Kebudayaan</span> Nusantara
            </h1>
            <p style='font-size: 18px; max-width: 750px; margin: 20px auto 30px auto; font-weight: 500; line-height: 1.5;'>
                Chatbot pintar yang siap menemani Anda belajar tentang kekayaan olahraga tradisional, 
                budaya daerah, dan warisan Nusantara secara interaktif dan menyenangkan.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Statistik
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
            <div style="text-align: center; background-color: #FFFFFF; border: 3px solid #1E232A; padding: 15px; border-radius: 4px; box-shadow: 4px 4px 0px #1E232A;">
                <h2 style="margin: 0; color: #FF6B35;">40+</h2>
                <p style="margin: 0; font-weight: bold;">Topik Materi</p>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
            <div style="text-align: center; background-color: #FFFFFF; border: 3px solid #1E232A; padding: 15px; border-radius: 4px; box-shadow: 4px 4px 0px #1E232A;">
                <h2 style="margin: 0; color: #00C1A0;">15+</h2>
                <p style="margin: 0; font-weight: bold;">Olahraga Tradisional</p>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
            <div style="text-align: center; background-color: #FFFFFF; border: 3px solid #1E232A; padding: 15px; border-radius: 4px; box-shadow: 4px 4px 0px #1E232A;">
                <h2 style="margin: 0; color: #FF2E93;">20+</h2>
                <p style="margin: 0; font-weight: bold;">Kebudayaan dan Seni</p>
            </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
            <div style="text-align: center; background-color: #FFFFFF; border: 3px solid #1E232A; padding: 15px; border-radius: 4px; box-shadow: 4px 4px 0px #1E232A;">
                <h2 style="margin: 0; color: #FFDE4D;">24/7</h2>
                <p style="margin: 0; font-weight: bold;">Siap Membantu</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Dua kolom utama
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("""
            <div class="brutal-card card-pink" style="height: 100%;">
                <h3 style="margin-top: 0;"> Ensiklopedia Olahraga</h3>
                <p style="font-size: 15px; line-height: 1.5;">
                    Dari olahraga modern seperti sepak bola, basket, F1, MotoGP hingga olahraga tradisional 
                    seperti pencak silat, lompat batu Nias, egrang, karapan sapi, dan gasing. 
                    Chatbot siap memberikan aturan main, sejarah, hingga filosofi di balik setiap gerakan.
                </p>
                <ul style="margin-top: 15px; margin-bottom: 0;">
                    <li>Aturan main lengkap dengan nomor</li>
                    <li>Penjelasan detail dan mudah dipahami</li>
                    <li>Dilengkapi fakta unik dan sejarah</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
            <div class="brutal-card card-tosca" style="height: 100%;">
                <h3 style="margin-top: 0;"> Ruang Budaya Nusantara</h3>
                <p style="font-size: 15px; line-height: 1.5;">
                    Eksplorasi tarian adat seperti Tari Kecak, Tari Saman, Tari Piring, alat musik daerah 
                    seperti Angklung, Gamelan, Sasando, Kolintang, hingga senjata tradisional Keris 
                    dan boneka raksasa Ondel-Ondel dari Betawi.
                </p>
                <ul style="margin-top: 15px; margin-bottom: 0;">
                    <li>Informasi lengkap asal daerah dan sejarah</li>
                    <li>Penjelasan nilai filosofis setiap budaya</li>
                    <li>Data terverifikasi dari sumber terpercaya</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Call to Action
    st.markdown("""
        <div class="brutal-card card-orange" style="text-align: center;">
            <h3 style="margin: 0 0 10px 0;">Mulai Eksplorasi Sekarang</h3>
            <p style="margin: 0 0 15px 0; font-size: 16px;">
                Klik menu Chat di atas untuk mulai mengobrol langsung dengan Asisten Nusantara Hub.
            </p>
            <div style="background-color: #1E232A; display: inline-block; padding: 8px 20px; border-radius: 4px;">
                <span style="color: #FFFFFF; font-weight: bold;">Contoh: </span>
                <span style="color: #FFDE4D;">"Apa itu reog?"</span>
                <span style="color: #FFFFFF;"> atau </span>
                <span style="color: #FFDE4D;">"Aturan main sepak bola"</span>
            </div>
        </div>
    """, unsafe_allow_html=True)