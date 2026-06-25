from models.chatbot import Chatbot


class EduBuddy(Chatbot):
    def __init__(self):
        super().__init__(
            name="EduBuddy",
            model_name="gemini-2.5-flash",
            system_prompt="",
        )

    def generate_response(self, user_prompt, service):
        return super().generate_response(user_prompt, service)


class CodingAssistant(Chatbot):
    def __init__(self):
        super().__init__(name="CodingAssistant", model_name="gemini-2.5-flash")

    def generate_response(self, user_prompt, service):
        self._history.add_user_message(user_prompt)
        response_text = service.generate_response(self._history, "Kamu adalah asisten coding yang ringkas dan langsung ke inti.")
        self._history.add_assistant_message(response_text)
        return response_text
