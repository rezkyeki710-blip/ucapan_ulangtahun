import time
import streamlit as st

# Mengatur konfigurasi halaman web
st.set_page_config(page_title="Happy Birthday!", page_icon="🎂", layout="centered")

# Judul Utama
st.title("🎉Ada Pesan Spesial Buat Kamu🎉")
st.write("Silakan isi nama kamu di bawah ini untuk membuka kado digitalnya.")

# Input Nama
nama = st.text_input("Masukkan Nama Kamu:", placeholder="Tulis namamu di sini...")

# Tombol untuk membuka ucapan
if st.button("Buka Kado 🎁"):
    if nama:
        # Efek animasi balon/confetti di layar web
        st.balloons()
        
        # Loading bar biar dramatis
        progress_text = "Sedang merangkai doa terbaik..."
        my_bar = st.progress(0, text=progress_text)
        for percent_complete in range(100):
            time.sleep(0.01)
            my_bar.progress(percent_complete + 1, text=progress_text)
        time.sleep(0.5)
        my_bar.empty() # Menghilangkan loading bar setelah selesai

        # Tampilan Ucapan ala Website
        st.success(f"### ✨ HAPPY BIRTHDAY, {nama.upper()}! ✨")
        
        # Menggunakan kolom untuk layout yang rapi
        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown("# 🎂🎈🧀")
        with col2:
            st.write(
                "Selamat ulang tahun! Semoga dengan bertambahnya usiamu, "
                "kamu selalu diberikan kesehatan, kebahagiaan, dan kemudahan "
                "dalam segala urusan. Semoga semua impianmu segera terwujud! 🌟"
            )
            
        # Menambahkan quotes atau pesan tambahan
        st.info("*“Nikmati hari ini, karena hari ini sepenuhnya milikmu!”*")
    else:
        st.warning("Eits, namanya diisi dulu dong supaya kadonya bisa dibuka! 🤭")