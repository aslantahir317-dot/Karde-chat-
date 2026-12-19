import os
import requests

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput

Window.clearcolor = (0.04, 0.04, 0.07, 1)


class TahirAndroidApp(App):
    def build(self):
        self.title = "Tahir AI"
        self.api_key = os.environ.get("GROQ_API_KEY", "")
        root = BoxLayout(orientation="vertical", padding=10, spacing=8)

        root.add_widget(Label(
            text="TAHIR AI",
            font_size="24sp",
            bold=True,
            color=(0.2, 1, 0.55, 1),
            size_hint_y=None,
            height=55,
        ))

        self.scroll = ScrollView()
        self.history = Label(
            text="Merhaba! Tahir AI hazır.\n",
            color=(1, 1, 1, 1),
            halign="left",
            valign="top",
            size_hint_y=None,
        )
        self.history.bind(texture_size=self._resize_history)
        self.scroll.add_widget(self.history)
        root.add_widget(self.scroll)

        bar = BoxLayout(size_hint_y=None, height=52, spacing=6)
        self.prompt = TextInput(
            hint_text="Mesajını yaz...",
            multiline=False,
            foreground_color=(1, 1, 1, 1),
        )
        self.prompt.bind(on_text_validate=self.send_message)
        bar.add_widget(self.prompt)
        send = Button(text="GÖNDER", size_hint_x=None, width=100)
        send.bind(on_press=self.send_message)
        bar.add_widget(send)
        root.add_widget(bar)

        self.append("Sistem", "Gerçek Groq bağlantısı için sunucu tarafında API anahtarı gerekir.")
        return root

    def _resize_history(self, label, size):
        label.height = size[1] + 20
        label.text_size = (max(self.scroll.width - 20, 100), None)

    def append(self, who, text):
        self.history.text += f"\n{who}: {text}\n"
        self.scroll.scroll_y = 0

    def send_message(self, _instance):
        message = self.prompt.text.strip()
        if not message:
            return
        self.prompt.text = ""
        self.append("Sen", message)
        answer = self.ask_ai(message)
        self.append("Tahir AI", answer)

    def ask_ai(self, message):
        if any(x in message.lower() for x in ("seni kim yaptı", "yaratıcın kim")):
            return "Beni Tahir geliştiriyor. 👑"

        if not self.api_key:
            return (
                "Şu anda API anahtarı ayarlanmamış. Güvenlik için anahtarı APK içine "
                "gömmedim. Gerçek AI bağlantısı için güvenli bir backend gerekir."
            )

        try:
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={
                    "model": "llama-3.1-8b-instant",
                    "messages": [
                        {"role": "system", "content": "Türkçe, kısa ve doğru yanıt veren yardımcı asistansın."},
                        {"role": "user", "content": message},
                    ],
                    "temperature": 0.7,
                },
                timeout=25,
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except requests.Timeout:
            return "Bağlantı zaman aşımına uğradı."
        except requests.RequestException as exc:
            return f"API bağlantı hatası: {exc}"
        except (KeyError, IndexError, TypeError, ValueError):
            return "API yanıtı okunamadı."


if __name__ == "__main__":
    TahirAndroidApp().run()
