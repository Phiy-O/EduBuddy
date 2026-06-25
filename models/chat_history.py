from google.genai import types


class ChatHistory:
    def __init__(self, messages=None):
        self._messages = []
        if messages:
            self._messages = [dict(message) for message in messages]

    def get_messages(self):
        return self._messages

    def add_message(self, role, content):
        self._messages.append({"role": role, "content": content})

    def add_user_message(self, content):
        self.add_message("user", content)

    def add_assistant_message(self, content):
        self.add_message("assistant", content)

    def clear(self):
        self._messages.clear()

    def serialize(self):
        return [dict(message) for message in self._messages]

    def load_from_serialized(self, messages):
        self._messages = [dict(message) for message in (messages or [])]
        return self

    def to_gemini_history(self):
        return [
            types.Content(
                role="user" if message["role"] == "user" else "model",
                parts=[types.Part.from_text(text=message["content"])],
            )
            for message in self._messages
        ]
