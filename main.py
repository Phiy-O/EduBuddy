import streamlit as st
from dotenv import load_dotenv

from config.prompt_manager import PromptManager
from models.edubuddy import CodingAssistant, EduBuddy
from services.gemini_service import GeminiService
from services.openrouter_service import OpenRouterService
from ui.streamlit_ui import StreamlitUI


load_dotenv()
st.set_page_config(page_title="EduBuddy", page_icon="🎓")


class App:
    def __init__(self):
        self._prompt_manager = PromptManager()
        self._ui = StreamlitUI(self._prompt_manager)
        self._gemini_service = GeminiService()
        self._openrouter_service = OpenRouterService()
        self._chatbot = None
        self._provider = "gemini"

    def _create_chatbot(self, mode):
        if mode == "CodingAssistant":
            chatbot = CodingAssistant()
            prompt_key = "coding"
        else:
            chatbot = EduBuddy()
            prompt_key = "edubuddy"

        chatbot.set_system_prompt(self._prompt_manager.get_system_prompt(prompt_key))

        if self._chatbot is not None:
            chatbot.get_history().load_from_serialized(self._chatbot.get_history().serialize())

        if self._provider == "openrouter" and self._openrouter_service.get_api_key():
            chatbot.set_api_key(self._openrouter_service.get_api_key())
        elif self._gemini_service.get_api_key():
            chatbot.set_api_key(self._gemini_service.get_api_key())

        return chatbot

    def run(self):
        self._ui.render_header()

        try:
            api_key, assistant_mode, provider = self._ui.render_sidebar()
        except Exception as exc:
            self._ui.show_error(f"Sidebar error: {exc}")
            st.stop()

        self._provider = provider

        if provider == "openrouter":
            self._openrouter_service.set_api_key(api_key)
        else:
            self._gemini_service.set_api_key(api_key)

        if self._chatbot is None or assistant_mode != ("CodingAssistant" if isinstance(self._chatbot, CodingAssistant) else "EduBuddy"):
            self._chatbot = self._create_chatbot(assistant_mode)

        if "messages" not in st.session_state:
            st.session_state.messages = []

        self._chatbot.get_history().load_from_serialized(st.session_state.messages)
        self._ui.render_chat_history(self._chatbot.get_history())

        prompt = self._ui.get_chat_input()
        if prompt:
            if not self._chatbot.get_api_key():
                if self._provider == "openrouter":
                    self._ui.show_warning("⚠️ Masukkan OpenRouter API Key kamu di sidebar sebelah kiri dulu ya!")
                else:
                    self._ui.show_warning("⚠️ Masukkan Google API Key kamu di sidebar sebelah kiri dulu ya!")
                return

            self._ui.render_message("user", prompt)

            try:
                if self._provider == "openrouter":
                    response = self._chatbot.generate_response(prompt, self._openrouter_service)
                else:
                    response = self._chatbot.generate_response(prompt, self._gemini_service)
                self._ui.render_message("assistant", response)
                st.session_state.messages = self._chatbot.get_history().serialize()
            except ValueError as exc:
                self._ui.show_error(str(exc))
            except RuntimeError as exc:
                self._ui.show_error(str(exc))


if __name__ == "__main__":
    app = App()
    app.run()