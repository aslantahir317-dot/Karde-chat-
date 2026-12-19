from __future__ import annotations

import random

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput


Window.clearcolor = (0.1, 0.1, 0.1, 1)


class TahirAndroidAI(App):
    """Kivy tabanlı basit Android sohbet arayüzü."""

    def build(self):
        self.title = "Tahir Android AI Core"
        layout = BoxLayout(orientation="vertical", padding=10, spacing=10)

        header = Label(
            text="👑 TAHIR ANDROID AI CORE",
            font_size="20sp",
            bold=True,
            color=(0, 1, 0, 1),
            size_hint=(1, 0.1),
        )
        layout.add_widget(header)

        self.chat_scroll = ScrollView(size_hint=(1, 0.7))
        self.chat_label = Label(
            text="Sistem hazır. Bir komut yazabilirsin.\n",
            font_size="14sp",
            color=(1, 1, 1, 1),
            halign="left",
            valign="top",
            size_hint_y=None,
        )
        self.chat_label.bind(texture_size=self._update_chat_height)
        self.chat_scroll.add_widget(self.chat_label)
        layout.add_widget(self.chat_scroll)

        input_layout = BoxLayout(size_hint=(1, 0.15), spacing=5)
        self.input_text = TextInput(
            hint_text="Bir komut girin...",
            font_size="16sp",
            background_color=(0.2, 0.2, 0.2, 1),
            foreground_color=(1, 1, 1, 1),
            multiline=False,
        )
        self.input_text.bind(on_text_validate=self.process_command)
        input_layout.add_widget(self.input_text)

        send_btn = Button(
            text="GÖNDER",
            background_color=(0, 0.8, 0, 1),
            color=(0, 0, 0, 1),
        )
        send_btn.bind(on_press=self.process_command)
        input_layout.add_widget(send_btn)
        layout.add_widget(input_layout)

        button_layout = BoxLayout(size_hint=(1, 0.08), spacing=5)
        apk_btn = Button(
            text="APK BİLGİSİ",
            background_color=(0.2, 0.2, 0.8, 1),
        )
        apk_btn.bind(on_press=lambda *_: self.quick_cmd("apk oluştur"))
        code_btn = Button(
            text="KOD YAZ",
            background_color=(0.8, 0.4, 0, 1),
        )
        code_btn.bind(on_press=lambda *_: self.quick_cmd("kod yaz"))
        button_layout.add_widget(apk_btn)
        button_layout.add_widget(code_btn)
        layout.add_widget(button_layout)

        return layout

    def _update_chat_height(self, label, texture_size):
        label.height = texture_size[1] + 20
        label.text_size = (self.chat_scroll.width - 20, None)

    def quick_cmd(self, command):
        self.input_text.text = command
        self.process_command(None)

    def process_command(self, _instance):
        user_msg = self.input_text.text.strip()
        if not user_msg:
            return

        self.add_to_chat(f"👤 {user_msg}")
        self.input_text.text = ""
        response = self.ai_brain(user_msg)
        self.add_to_chat(f"🤖 {response}")

    def add_to_chat(self, message):
        self.chat_label.text += message + "\n\n"
        self.chat_scroll.scroll_y = 0

    def ai_brain(self, message):
        lower_msg = message.lower()

        if any(
            phrase in lower_msg
            for phrase in ("seni kim yaptı", "yaratıcın kim", "patronun kim")
        ):
            return "Bu uygulama Tahir tarafından geliştiriliyor. 👑"

        if "apk" in lower_msg or "uygulama" in lower_msg:
            return (
                "📱 APK derlemesi bu sohbet modülünde yapılmıyor. "
                "Bu ekran yalnızca APK oluşturma isteğini algılar; "
                "gerçek APK için Android derleme araçları gerekir."
            )

        if "kod" in lower_msg or "yaz" in lower_msg:
            return (
                "💻 Örnek Python kodu:\n"
                "print('Hello from Tahir')\n"
                "Not: Bu örnek ekranda gösterilir; dosyaya kaydedilmez."
            )

        if "çiz" in lower_msg or "göster" in lower_msg:
            return "🎨\n  /\\_/\\\n ( o.o )\n  > ^ <"

        responses = [
            f"'{message}' isteğini aldım. Bu sürüm temel kural tabanlı yanıt verir.",
            "Komut alındı. Bu uygulamada henüz harici AI bağlantısı yok.",
            "Bu isteği aldım. Daha gelişmiş yanıtlar için bir AI API bağlantısı gerekir.",
        ]
        return random.choice(responses)


if __name__ == "__main__":
    TahirAndroidAI().run()
