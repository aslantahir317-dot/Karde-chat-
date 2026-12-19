import os
import random
import time


class TahirUltimateFactory:
    def __init__(self):
        self.creator = "Tahir"
        self.ai_brains = {
            "Chat": self.chat_mode,
            "Code": self.code_generator,
            "System": self.system_analyzer,
            "Builder": self.apk_builder_simulator,
        }

    def who_made_me(self):
        return f"Beni {self.creator} yaptı! API'siz fabrika simülasyonuyum."

    def chat_mode(self, msg):
        responses = [
            f"{self.creator}, bu konuda seninle hemfikirim.",
            "Harika bir fikir! Hemen işleme alıyorum.",
            "İsteğini değerlendirmek için modüllerimi hazırlıyorum.",
            "Bu konuda yardımcı olmaya hazırım.",
        ]
        return random.choice(responses)

    def code_generator(self, request):
        return (
            f"# {self.creator} için kod taslağı\n"
            f"# İstek: {request}\n\n"
            "def main():\n"
            "    print('Kod taslağı hazır.')\n\n"
            "if __name__ == '__main__':\n"
            "    main()\n"
        )

    def system_analyzer(self, request=""):
        return f"Sistem analizi isteği alındı: {request}"

    def apk_builder_simulator(self, project_name):
        safe_name = "".join(
            char for char in project_name if char.isalnum() or char in "-_"
        ).strip("._-") or "TahirApp"
        folder_name = f"{safe_name}_APK_Project"
        os.makedirs(folder_name, exist_ok=True)

        main_path = os.path.join(folder_name, "main.py")
        instructions_path = os.path.join(folder_name, "build_instructions.txt")

        if not os.path.exists(main_path):
            with open(main_path, "w", encoding="utf-8") as file:
                file.write("# Tahir's Android project starter\nprint('Hello Android')\n")
        if not os.path.exists(instructions_path):
            with open(instructions_path, "w", encoding="utf-8") as file:
                file.write(
                    "Bu klasör yalnızca başlangıç taslağıdır; APK derlenmedi.\n"
                    "Oluşturan: Tahir\n"
                )

        return (
            f"Proje klasörü hazır: {folder_name}\n"
            "Not: Bu işlem gerçek APK derlemesi veya imzalama yapmadı."
        )

    def process_command(self, user_input):
        lower = user_input.lower()
        if any(phrase in lower for phrase in ("seni kim yaptı", "yaratıcın kim")):
            return self.who_made_me()
        if "apk" in lower or "uygulama yap" in lower:
            name = lower.replace("apk", "").replace("uygulama yap", "").strip()
            return self.apk_builder_simulator(name or "TahirApp")
        if "kod" in lower or "yaz" in lower:
            return self.code_generator(user_input)
        if "sistem" in lower or "analiz" in lower:
            return self.system_analyzer(user_input)
        return self.chat_mode(user_input)

    def start_factory(self):
        print(f"\n{self.creator}'s ULTIMATE FACTORY")
        print("Sohbet | Kodlama | APK proje taslağı")
        print("-" * 50)
        while True:
            try:
                command = input("TahirUltimateFactory > ").strip()
                if command.lower() in ("çıkış", "quit", "exit"):
                    print("Fabrika kapatılıyor...")
                    break
                if command:
                    print(self.process_command(command))
            except (EOFError, KeyboardInterrupt):
                print("\nFabrika kapatılıyor...")
                break
            except Exception as error:
                print(f"Hata: {error}")


if __name__ == "__main__":
    TahirUltimateFactory().start_factory()
