from models.chat_history import ChatHistory


class Chatbot:
    def __init__(self, name, model_name="gemini-2.5-flash", system_prompt=""):
        self._name = name
        self._model_name = model_name
        self._system_prompt = system_prompt
        self._history = ChatHistory()
        self._api_key = ""

    def set_api_key(self, api_key):
        self._api_key = api_key

    def get_api_key(self):
        return self._api_key

    def get_model_name(self):
        return self._model_name

    def get_history(self):
        return self._history

    def set_system_prompt(self, system_prompt):
        self._system_prompt = system_prompt

    def get_system_prompt(self):
        return self._system_prompt

    def clear_history(self):
        self._history.clear()

    def generate_response(self, user_prompt, service):
        self._history.add_user_message(user_prompt)
        response_text = service.generate_response(self._history, self._system_prompt)
        self._history.add_assistant_message(response_text)
        return response_text
