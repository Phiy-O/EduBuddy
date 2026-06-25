from google import genai


class GeminiService:
    def __init__(self, api_key="", model_name="gemini-2.5-flash"):
        self._api_key = api_key
        self._model_name = model_name

    def set_api_key(self, api_key):
        self._api_key = api_key

    def get_api_key(self):
        return self._api_key

    def configure(self):
        if not self._api_key:
            raise ValueError("API key belum diisi")

    def generate_response(self, history, system_prompt):
        self.configure()
        client = genai.Client(api_key=self._api_key)

        try:
            response = client.models.generate_content(
                model=self._model_name,
                contents=history.to_gemini_history(),
                config={"system_instruction": system_prompt},
            )
            return response.text
        except Exception as exc:
            error_text = str(exc)
            if "API_KEY_INVALID" in error_text:
                raise ValueError("❌ API Key Google yang kamu masukkan salah.")
            if "429" in error_text:
                raise ValueError("❌ Limit tercapai (Rate Limit). Tunggu sebentar ya!")
            raise RuntimeError(f"Terjadi kesalahan: {exc}")
