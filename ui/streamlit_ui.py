import streamlit as st


class StreamlitUI:
    def __init__(self, prompt_manager):
        self._prompt_manager = prompt_manager

    def configure_page(self):
        st.set_page_config(page_title="EduBuddy", page_icon="🎓")

    def render_header(self):
        st.title("🎓 EduBuddy: Mentor Coding Pribadimu")
        st.caption("Pahami konsep pemrograman lebih mudah lewat analogi seru dan interaksi santai.")
        st.divider()

    def render_sidebar(self):
        with st.sidebar:
            st.title("⚙️ Pengaturan API")

            if "provider" not in st.session_state:
                st.session_state.provider = "gemini"
            if "assistant_mode" not in st.session_state:
                st.session_state.assistant_mode = "EduBuddy"
            if "api_key" not in st.session_state:
                st.session_state.api_key = ""

            provider = st.radio(
                "Pilih provider API:",
                ["gemini", "openrouter"],
                horizontal=False,
                format_func=lambda x: "Google Gemini" if x == "gemini" else "OpenRouter",
                key="provider",
            )

            api_key_label = "Masukkan Google API Key kamu:" if provider == "gemini" else "Masukkan OpenRouter API Key kamu:"
            api_key_placeholder = "AIzaSy..." if provider == "gemini" else "sk-or-..."
            api_key_help = "Dapatkan key di https://aistudio.google.com/app/apikey" if provider == "gemini" else "Dapatkan key di https://openrouter.ai/keys"

            api_key = st.text_input(
                api_key_label,
                type="password",
                placeholder=api_key_placeholder,
                help=api_key_help,
                key="api_key",
            )

            st.markdown(
                """
                ### Cara mendapatkan Key:
                1. Buka [Google AI Studio](https://aistudio.google.com/) untuk Gemini
                2. Atau buka [OpenRouter Keys](https://openrouter.ai/keys) untuk OpenRouter
                3. Copy dan paste di sini!
                """
            )

            assistant_mode = st.radio(
                "Pilih mode chatbot:",
                ["EduBuddy", "CodingAssistant"],
                horizontal=False,
                key="assistant_mode",
            )

            st.divider()

            if st.button("🗑️ Hapus Riwayat Chat"):
                st.session_state.messages = []
                st.rerun()

        return api_key, assistant_mode, provider

    def render_chat_history(self, history):
        for message in history.get_messages():
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    def render_message(self, role, content):
        with st.chat_message(role):
            st.markdown(content)

    def get_chat_input(self):
        return st.chat_input("Tanya apa saja tentang coding...")

    def show_warning(self, message):
        st.warning(message)

    def show_error(self, message):
        st.error(message)
