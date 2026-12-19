from __future__ import annotations

import hashlib
import platform
import socket
import time

from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput


Window.clearcolor = (0.0, 0.0, 0.0, 1)


class TahirDeltaCore(App):
    """Güvenli, salt-okunur sistem bilgi terminali."""

    def build(self):
        self.title = "TAHIR DELTA CORE"
        layout = BoxLayout(orientation="vertical", padding=8, spacing=8)

        header = Label(
            text="TAHIR DELTA CORE",
            font_size="22sp",
            bold=True,
            color=(1, 0.2, 0.2, 1),
            size_hint=(1, 0.1),
        )
        layout.add_widget(header)

        self.chat_scroll = ScrollView(size_hint=(1, 0.75))
        self.term_label = Label(
            text="[DELTA] Güvenli terminal hazır. 'help' yaz.\n",
            font_size="14sp",
            color=(0, 1, 0, 1),
            halign="left",
            valign="top",
            size_hint_y=None,
        )
        self.term_label.bind(texture_size=self._update_label_size)
        self.chat_scroll.add_widget(self.term_label)
        layout.add_widget(self.chat_scroll)

        input_layout = BoxLayout(size_hint=(1, 0.15), spacing=5)
        self.cmd_input = TextInput(
            hint_text="Komut: help, sysinfo, netinfo, hash",
            font_size="16sp",
            background_color=(0.1, 0, 0, 1),
            foreground_color=(1, 0.4, 0.4, 1),
            multiline=False,
        )
        self.cmd_input.bind(on_text_validate=self.run_delta)
        input_layout.add_widget(self.cmd_input)

        exec_btn = Button(
            text="ÇALIŞTIR",
            background_color=(1, 0, 0, 1),
            color=(0, 0, 0, 1),
        )
        exec_btn.bind(on_press=self.run_delta)
        input_layout.add_widget(exec_btn)
        layout.add_widget(input_layout)
        return layout

    def _update_label_size(self, label, texture_size):
        label.height = texture_size[1] + 20
        label.text_size = (max(self.chat_scroll.width - 20, 100), None)

    def run_delta(self, _instance):
        command = self.cmd_input.text.strip()
        if not command:
            return
        self.log(f"[USER]$ {command}")
        self.cmd_input.text = ""
        self.log(self.process_delta_command(command))

    def log(self, message):
        self.term_label.text += message + "\n"
        self.chat_scroll.scroll_y = 0

    def process_delta_command(self, command):
        lower = command.lower()

        if lower in {"help", "yardım", "?"}:
            return (
                "[HELP] Komutlar:\n"
                "sysinfo - Cihaz ve Python bilgileri\n"
                "netinfo - Yerel ağ adı ve IP bilgisi\n"
                "hash - Örnek metnin SHA-256 özeti\n"
                "who - Uygulamanın geliştiricisi\n"
                "status - Bu uygulamanın yetki durumu"
            )

        if any(term in lower for term in ("seni kim yaptı", "yaratıcın kim", "owner", "who")):
            return "[INFO] Bu uygulama Tahir tarafından geliştiriliyor."

        if "sysinfo" in lower or "bilgi" in lower:
            return (
                "[SYSINFO]\n"
                f"OS: {platform.system()}\n"
                f"Version: {platform.version()}\n"
                f"Machine: {platform.machine()}\n"
                f"Python: {platform.python_version()}"
            )

        if "netinfo" in lower or lower == "ağ":
            try:
                hostname = socket.gethostname()
                ip = socket.gethostbyname(hostname)
                return (
                    "[NETINFO]\n"
                    f"Hostname: {hostname}\n"
                    f"Resolved local address: {ip}\n"
                    "Not: Bu bilgi açık portların tarandığı veya internetin doğrulandığı anlamına gelmez."
                )
            except OSError as exc:
                return f"[NETINFO] Ağ bilgisi alınamadı: {exc}"

        if "hash" in lower:
            digest = hashlib.sha256(b"TahirDelta").hexdigest()
            return f"[CRYPTO] SHA-256 (TahirDelta):\n{digest}"

        if "status" in lower:
            return (
                "[STATUS] Normal uygulama izinleriyle çalışır.\n"
                "Root erişimi yok; sistem korumalarını aşmaz.\n"
                "Enjeksiyon veya güvenlik atlatma işlemi yapılmaz."
            )

        if "inject" in lower or "bypass" in lower or "crack" in lower:
            return (
                "[BLOCKED] Bu komut gerçek sistem enjeksiyonu, güvenlik atlatma "
                "veya parola kırma işlemi yapmaz. Güvenli bilgi komutlarını kullan."
            )

        if "dosya" in lower:
            return (
                "[INFO] Bu örnek sürüm dosya oluşturmaz veya değiştirmez. "
                "İstersen güvenli bir günlük dosyası özelliği ayrıca eklenebilir."
            )

        return f"[DELTA] Bilinmeyen komut: {command!r}. 'help' yaz."


if __name__ == "__main__":
    TahirDeltaCore().run()
