import requests


class OpenRouterService:
    def __init__(self, api_key="", model_name="openai/gpt-4o-mini"):
        self._api_key = api_key
        self._model_name = model_name

    def set_api_key(self, api_key):
        self._api_key = api_key

    def get_api_key(self):
        return self._api_key

    def generate_response(self, history, system_prompt):
        if not self._api_key:
            raise ValueError("API key OpenRouter belum diisi")

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})

        for message in history.get_messages():
            messages.append({
                "role": "user" if message["role"] == "user" else "assistant",
                "content": message["content"],
            })

        payload = {
            "model": self._model_name,
            "messages": messages,
        }

        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }

        try:
            response = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=60,
            )
        except requests.exceptions.ConnectionError as exc:
            raise RuntimeError(
                "❌ Gagal terhubung ke OpenRouter. Periksa koneksi internet Anda atau coba lagi nanti."
            ) from exc
        except requests.exceptions.Timeout as exc:
            raise RuntimeError("❌ Permintaan ke OpenRouter timeout. Coba lagi sebentar.") from exc

        if response.status_code != 200:
            error_detail = response.text
            if response.status_code == 401:
                raise ValueError("❌ API Key OpenRouter salah atau tidak valid.")
            if response.status_code == 429:
                raise ValueError("❌ Limit OpenRouter tercapai. Tunggu sebentar ya!")
            raise RuntimeError(f"Terjadi kesalahan OpenRouter: {error_detail}")

        data = response.json()
        return data["choices"][0]["message"]["content"]
