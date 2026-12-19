import os
import platform
import random
import subprocess
import threading
import tkinter as tk
from tkinter import Listbox, scrolledtext

try:
    import speech_recognition as sr
    VOICE_ENABLED = True
except ImportError:
    sr = None
    VOICE_ENABLED = False


class TahirUniversalCenter:
    def __init__(self, root):
        self.root = root
        self.creator = "Tahir"
        self.system_active = True
        self.root.title("Tahir's Universal Center v8.0")
        self.root.geometry("1100x700")
        self.root.configure(bg="#000000")
        self.ai_models = {
            "ChatGPT-Sim": "Sohbet ve metin şablonları",
            "Gemini-Sim": "Araştırma simülasyonu",
            "Claude-Sim": "Uzun metin analizi simülasyonu",
            "Llama-3-Sim": "Yerel kod şablonları",
            "Midjourney-Sim": "ASCII görsel",
            "Code-Llama": "Kod şablonları",
            "Math-Bot": "Temel hesaplama",
            "Security-AI": "Güvenlik bilgilendirmesi",
            "Network-AI": "Bağlantı bilgilendirmesi",
            "Data-Miner": "Dosya listesi",
            "Voice-AI": "Sesli komut",
            "Builder-AI": "APK proje taslağı",
        }
        self.setup_ui()

    def setup_ui(self):
        top = tk.Frame(self.root, bg="#111111")
        top.pack(fill=tk.X)
        tk.Label(top, text="UNIVERSAL CENTER | Creator: Tahir | Local demo",
                 font=("Consolas", 12), fg="#00ff00", bg="#111111").pack(padx=10, pady=12)
        main = tk.Frame(self.root, bg="#000000")
        main.pack(fill=tk.BOTH, expand=True, padx=8, pady=5)
        chat = tk.LabelFrame(main, text="COMMAND CENTER", fg="#00ff00", bg="#1a1a1a")
        chat.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=4)
        self.chat_area = scrolledtext.ScrolledText(chat, wrap=tk.WORD, bg="#222222", fg="white")
        self.chat_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.chat_area.config(state="disabled")
        controls = tk.Frame(chat, bg="#1a1a1a")
        controls.pack(fill=tk.X, padx=5, pady=5)
        self.entry = tk.Entry(controls, bg="#333333", fg="white", insertbackground="white")
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.entry.bind("<Return>", lambda event: self.process_input())
        tk.Button(controls, text="EXECUTE", command=self.process_input).pack(side=tk.RIGHT)
        if VOICE_ENABLED:
            tk.Button(controls, text="VOICE", command=self.listen_voice).pack(side=tk.RIGHT, padx=4)
        panel = tk.LabelFrame(main, text="AI MODELS", fg="#00ffff", bg="#1a1a1a")
        panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=4)
        self.listbox = Listbox(panel, bg="#222222", fg="#cccccc")
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        for name, description in self.ai_models.items():
            self.listbox.insert(tk.END, f"[SIM] {name} — {description}")
        visual = tk.LabelFrame(main, text="VISUAL & LOGS", fg="#ff00ff", bg="#1a1a1a")
        visual.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=4)
        self.visual_area = tk.Text(visual, bg="#000000", fg="#00ffff", wrap=tk.WORD)
        self.visual_area.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.visual_area.insert(tk.END, "Local visual panel ready.")
        self.visual_area.config(state="disabled")

    def log_chat(self, message, is_user=False):
        self.chat_area.config(state="normal")
        prefix = f"{self.creator}: " if is_user else "UNIVERSAL AI: "
        self.chat_area.insert(tk.END, prefix + str(message) + "\n\n")
        self.chat_area.see(tk.END)
        self.chat_area.config(state="disabled")

    def show_visual(self, key):
        arts = {"kedi": " /\\_/\\ \n( o.o )\n > ^ <", "robot": " [o_o] \n/|_|\\\n d b ", "tahir": " TAHİR \n KING "}
        self.visual_area.config(state="normal")
        self.visual_area.delete("1.0", tk.END)
        self.visual_area.insert(tk.END, arts.get(key, f"[ {key} ]"))
        self.visual_area.config(state="disabled")

    def listen_voice(self):
        if not VOICE_ENABLED:
            self.log_chat("Ses paketi kurulu değil.")
            return
        threading.Thread(target=self._voice_worker, daemon=True).start()

    def _voice_worker(self):
        try:
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            spoken = recognizer.recognize_google(audio, language="tr-TR")
            self.root.after(0, lambda: self._insert_voice_text(spoken))
        except Exception as error:
            self.root.after(0, lambda: self.log_chat(f"Ses algılanamadı: {error}"))

    def _insert_voice_text(self, spoken):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, spoken)
        self.process_input()

    def process_input(self):
        message = self.entry.get().strip()
        if not message:
            return
        self.log_chat(message, is_user=True)
        self.entry.delete(0, tk.END)
        response = self.universal_brain(message)
        self.log_chat(response)

    def universal_brain(self, message):
        lower = message.lower()
        if any(p in lower for p in ("seni kim yaptı", "yaratıcın kim")):
            return f"Beni {self.creator} yaptı! Bu uygulama yerel demo modunda çalışıyor."
        if "aç" in lower or "çalıştır" in lower:
            if "hesap makinesi" in lower or "calculator" in lower:
                try:
                    if platform.system() == "Windows":
                        subprocess.Popen(["calc.exe"])
                        return "Hesap Makinesi açılıyor."
                    return "Bu cihazda hesap makinesi açma komutu tanımlı değil."
                except OSError as error:
                    return f"Uygulama açılamadı: {error}"
            return "Bu uygulama için güvenli bir açma komutu tanımlı değil."
        if "çiz" in lower or "göster" in lower:
            for key in ("kedi", "robot", "tahir"):
                if key in lower:
                    self.show_visual(key)
                    return f"{key} ASCII görseli gösterildi."
            return "Görsel isteği alındı; desteklenenler: kedi, robot, tahir."
        if "apk" in lower:
            name = "Tahir_Universal_App"
            os.makedirs(name, exist_ok=True)
            return f"{name} klasörü oluşturuldu. Bu bir proje klasörüdür; APK henüz derlenmedi."
        selected = random.choice(list(self.ai_models))
        return f"[{selected} simülasyonu]: '{message}' isteği alındı. Gerçek bir çevrimiçi AI servisi çağrılmadı."

    def close(self):
        self.system_active = False
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = TahirUniversalCenter(root)
    root.protocol("WM_DELETE_WINDOW", app.close)
    root.mainloop()
