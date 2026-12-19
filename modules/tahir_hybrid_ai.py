from __future__ import annotations

import os
import random

from modules.real_tahir_ai import RealTahirAI


class TahirHybridAI:
    """API anahtarı varsa gerçek Groq API'sini, yoksa açık simülasyonu kullanır."""

    def __init__(self, api_key=None, service="groq", model=None):
        self.creator = "Tahir"
        self.api_key = api_key or os.getenv("GROQ_API_KEY", "")
        self.service = service.lower()
        self.model = model or os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        self.real_ai = RealTahirAI(
            api_key=self.api_key,
            model=self.model,
        )

    @property
    def real_mode(self):
        return bool(self.api_key) and self.service == "groq"

    def get_response(self, user_input):
        lower_input = user_input.lower()

        if any(
            phrase in lower_input
            for phrase in ("seni kim yaptı", "yaratıcın kim")
        ):
            return f"👑 Beni {self.creator} yaptı!"

        if self.real_mode:
            return self.real_ai.get_real_ai_response(user_input)

        if self.api_key and self.service != "groq":
            return (
                f"'{self.service}' servisi bu sürümde desteklenmiyor. "
                "Şu anda Groq bağlantısı uygulanmıştır."
            )

        return self.simulate_advanced_ai(user_input)

    def simulate_advanced_ai(self, prompt):
        lower_prompt = prompt.lower()
        responses = {
            "kod": "Kod isteği algılandı. Bu yalnızca simülasyondur; gerçek kod modeli çağrılmadı.",
            "resim": "Görsel isteği algılandı. Bu sürüm görsel üretmez; yalnızca simülasyon yapar.",
            "default": (
                f"'{prompt}' isteği alındı. Simülasyon modu açık. "
                "Gerçek yanıt için GROQ_API_KEY ayarlayın."
            ),
        }
        for key, value in responses.items():
            if key != "default" and key in lower_prompt:
                return f"[SİMÜLASYON] {value}"
        return f"[SİMÜLASYON] {responses['default']}"

    def start(self):
        mode = "GERÇEK GROQ API" if self.real_mode else "SİMÜLASYON"
        print(f"\n{self.creator}'s Hybrid AI Bridge")
        print(f"Durum: {mode}")
        print("Çıkmak için 'çıkış' yaz.")
        while True:
            message = input("\nTahir > ").strip()
            if message.lower() == "çıkış":
                break
            print(self.get_response(message))


if __name__ == "__main__":
    TahirHybridAI().start()
