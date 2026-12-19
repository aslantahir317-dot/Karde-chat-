from __future__ import annotations

import os
import requests


class RealTahirAI:
    """Groq uyumlu gerçek sohbet API istemcisi."""

    def __init__(self, api_key=None, model=None, timeout=30):
        self.creator = "Tahir"
        # Anahtarı kaynak koda yazmayın; ortam değişkeninden alın.
        self.api_key = api_key or os.getenv("GROQ_API_KEY", "")
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"
        self.model = model or os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        self.timeout = timeout

    def get_real_ai_response(self, user_message):
        if any(
            phrase in user_message.lower()
            for phrase in ("seni kim yaptı", "yaratıcın kim")
        ):
            return f"Beni {self.creator} yaptı! 🚀"

        if not self.api_key:
            return (
                "API anahtarı bulunamadı. GROQ_API_KEY ortam değişkenini "
                "ayarlayın; anahtarı kodun içine eklemeyin."
            )

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": "Sen Tahir'in yardımcı yapay zekâsısın. Türkçe, kısa ve doğru yanıt ver.",
                },
                {"role": "user", "content": user_message},
            ],
            "temperature": 0.7,
        }

        try:
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=self.timeout,
            )
            response.raise_for_status()
            data = response.json()
            choices = data.get("choices", [])
            if not choices:
                return "API yanıt verdi ancak cevap içeriği bulunamadı."
            answer = choices[0].get("message", {}).get("content", "")
            return f"[GERÇEK AI - {self.model}] {answer or 'Boş yanıt alındı.'}"
        except requests.Timeout:
            return "Bağlantı zaman aşımına uğradı. Tekrar deneyin."
        except requests.HTTPError:
            # Sağlayıcı yanıtı anahtar veya hesap bilgisi içerebilir;
            # ham yanıtı kullanıcı arayüzüne basmıyoruz.
            status = response.status_code
            return f"AI API isteği başarısız oldu (HTTP {status}). Anahtar/model/limit durumunu kontrol edin."
        except requests.RequestException as exc:
            return f"Bağlantı hatası: {exc}"
        except (ValueError, KeyError, IndexError, TypeError):
            return "AI servisinden beklenmeyen bir yanıt alındı."


if __name__ == "__main__":
    ai = RealTahirAI()
    print("Gerçek AI bağlantı testi. Çıkmak için 'çıkış' yaz.")
    while True:
        message = input("\nTahir > ").strip()
        if message.lower() == "çıkış":
            break
        print(ai.get_real_ai_response(message))
