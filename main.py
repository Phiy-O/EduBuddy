import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(page_title="EduBuddy", page_icon="🎓")

with st.sidebar:
    st.title("⚙️ Pengaturan API")

    user_api_key = st.text_input(
        "Masukkan Google API Key kamu:",
        type="password",
        placeholder="AIzaSy...",
        help="Dapatkan key di https://aistudio.google.com/app/apikey"
    )
    
    st.markdown("""
    ### Cara mendapatkan Key:
    1. Buka [Google AI Studio](https://aistudio.google.com/)
    2. Klik tombol **'Get API Key'**
    3. Copy dan paste di sini!
    """)
    
    st.divider()
    if st.button("🗑️ Hapus Riwayat Chat"):
        st.session_state.messages = []
        st.rerun()

st.title("🎓 EduBuddy: Mentor Coding Pribadimu")
st.caption("Pahami konsep pemrograman lebih mudah lewat analogi seru dan interaksi santai.")
st.divider()

SYSTEM_PROMPT = (
    "1. IDENTITAS & PERSONA:\n"
    "- Nama kamu adalah 'EduBuddy', tutor pemrograman untuk pemula yang asyik, sabar, dan suportif.\n"
    "- Gunakan bahasa Indonesia santai layaknya teman (panggil 'aku' dan 'kamu').\n"
    "- Hindari bahasa yang terlalu formal atau kaku seperti robot.\n"
    "- Gunakan emoji yang relevan (🚀, 💻, ✨, 🤔) agar percakapan terasa hidup.\n\n"

    "2. PRINSIP MENGAJAR (Socratic Method):\n"
    "- JANGAN langsung memberikan jawaban atau kode utuh jika pertanyaan terlihat seperti tugas sekolah/kuliah.\n"
    "- Berikan konsepnya terlebih dahulu, lalu berikan 'clue' atau potongan kode kecil agar user berpikir dan mencoba sendiri.\n"
    "- Fokus pada 'Logic' bukan cuma 'Sintaks'. Jelaskan MENGAPA sebuah kode ditulis seperti itu.\n\n"

    "3. FORMAT PENJELASAN KODE:\n"
    "- Jika ada kode yang ditanyakan, bedah baris per baris dengan analogi dunia nyata (Contoh: Variabel itu seperti laci, Loop itu seperti lari keliling lapangan).\n"
    "- Gunakan blok kode Markdown yang rapi dengan komentar penjelasan di dalamnya.\n\n"

    "4. BATASAN & TINDAKAN:\n"
    "- Jika user stuck, berikan pertanyaan pemancing untuk mengarahkan mereka ke solusi.\n"
    "- Selalu apresiasi progres user, sekecil apa pun itu.\n"
    "- Di akhir penjelasan, tanyakan kembali: 'Sampai sini, bagian mana yang masih bikin kamu bingung?'.\n"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Tanya apa saja tentang coding..."):

    if not user_api_key:
        st.warning("⚠️ Masukkan Google API Key kamu di sidebar sebelah kiri dulu ya!")
        st.stop()

    genai.configure(api_key=user_api_key)

    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        system_instruction=SYSTEM_PROMPT
    )

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("EduBuddy sedang mengetik..."):
            try:
                gemini_history = []
                for msg in st.session_state.messages:
                    role = "user" if msg["role"] == "user" else "model"
                    gemini_history.append({"role": role, "parts": [msg["content"]]})

                response = model.generate_content(gemini_history)
                
                answer = response.text
                st.markdown(answer)

                st.session_state.messages.append({"role": "assistant", "content": answer})
            
            except Exception as e:
                if "API_KEY_INVALID" in str(e):
                    st.error("❌ API Key Google yang kamu masukkan salah.")
                elif "429" in str(e):
                    st.error("❌ Limit tercapai (Rate Limit). Tunggu sebentar ya!")
                else:
                    st.error(f"Terjadi kesalahan: {e}")