import ast
import operator
import os


class TahirOmniOS:
    def __init__(self):
        self.creator = "Tahir"
        self.version = "2.0.0 (Offline Edition)"
        self.settings = {
            "ai_personality": "Profesyonel",
            "auto_route": True,
            "save_history": True,
            "max_response_length": 500,
            "theme": "Dark",
            "creator_mode": True,
        }
        self.local_brains = {
            "Logic-Core": self.logic_core,
            "Code-Smith": self.code_smith,
            "Creative-Soul": self.creative_soul,
            "Data-Miner": self.data_miner,
            "System-Guard": self.system_guard,
        }
        self.history = []

    def change_setting(self, key, value):
        if key not in self.settings:
            return f"Ayar bulunamadı: {key}"
        if key in ("auto_route", "save_history", "creator_mode"):
            if value.lower() not in ("true", "false"):
                return f"{key} için true veya false gir."
            value = value.lower() == "true"
        elif key == "max_response_length":
            try:
                value = int(value)
                if not 50 <= value <= 10000:
                    return "max_response_length 50 ile 10000 arasında olmalı."
            except ValueError:
                return "max_response_length sayı olmalı."
        elif key == "ai_personality" and value not in ("Profesyonel", "Şakacı", "Kısa", "Detaylı"):
            return "Geçersiz kişilik seçeneği."
        old_value = self.settings[key]
        self.settings[key] = value
        return f"Ayar güncellendi: {key} = {value} (Eski: {old_value})"

    def show_settings(self):
        lines = ["--- Tahir OMNI AYARLARI ---"]
        lines.extend(f"  {key}: {value}" for key, value in self.settings.items())
        lines.append("Kullanım: ayar değiştir <anahtar> <değer>")
        return "\n".join(lines)

    @staticmethod
    def _safe_calculate(expression):
        allowed = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.Pow: operator.pow, ast.UAdd: operator.pos, ast.USub: operator.neg}
        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)
            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
                return node.value
            if isinstance(node, ast.BinOp) and type(node.op) in allowed:
                left, right = evaluate(node.left), evaluate(node.right)
                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Üs değeri çok büyük.")
                result = allowed[type(node.op)](left, right)
                if abs(result) > 10**100:
                    raise ValueError("Sonuç sınırı aşıldı.")
                return result
            if isinstance(node, ast.UnaryOp) and type(node.op) in allowed:
                return allowed[type(node.op)](evaluate(node.operand))
            raise ValueError("İzin verilmeyen ifade.")
        return evaluate(ast.parse(expression, mode="eval"))

    def logic_core(self, prompt):
        clean = "".join(c for c in prompt if c.isdigit() or c in "+-*/%.() ").strip()
        if not clean or not any(c.isdigit() for c in clean):
            return "[Logic-Core]: Geçerli bir matematiksel ifade gir."
        try:
            return f"[Logic-Core]: Sonuç = {self._safe_calculate(clean)}"
        except (ValueError, SyntaxError, ZeroDivisionError, OverflowError):
            return "[Logic-Core]: İfade hesaplanamadı."

    def code_smith(self, prompt):
        templates = {"hello": "print('Merhaba Dünya')", "loop": "for i in range(10):\n    print(i)", "func": "def topla(a, b):\n    return a + b"}
        for key, code in templates.items():
            if key in prompt.lower():
                return f"[Code-Smith]:\n{code}"
        return "[Code-Smith]: Hangi dilde ve ne konuda kod istediğini belirt."

    def creative_soul(self, prompt):
        personality = self.settings["ai_personality"]
        if personality == "Şakacı":
            return f"[Creative-Soul]: '{prompt}' için eğlenceli bir fikir hazırlayalım!"
        if personality == "Detaylı":
            return f"[Creative-Soul]: '{prompt}' konusu için ayrıntılı bir taslak hazırlanabilir."
        if personality == "Kısa":
            return f"[Creative-Soul]: '{prompt}' için taslak hazır."
        return f"[Creative-Soul]: '{prompt}' için yaratıcı bir metin taslağı oluşturuldu."

    def data_miner(self, prompt):
        if any(w in prompt.lower() for w in ("dosyalar", "listele", "klasör")):
            try:
                files = sorted(os.listdir("."))
                return "[Data-Miner]: Bulunan öğeler:\n" + "\n".join(files[:15])
            except OSError as error:
                return f"[Data-Miner]: Dosyalar okunamadı: {error}"
        return "[Data-Miner]: 'dosyaları listele' komutunu kullan."

    def system_guard(self, prompt):
        parts = prompt.split(maxsplit=3)
        if len(parts) >= 4 and parts[0].lower() == "ayar" and parts[1].lower() == "değiştir":
            return self.change_setting(parts[2], parts[3])
        return self.show_settings()

    def process_input(self, user_input):
        lower = user_input.lower()
        if any(p in lower for p in ("seni kim yaptı", "yaratıcın kim", "patronun kim")):
            response = f"Beni {self.creator} yaptı! API'siz yerel kural ve şablon motoruyum."
        elif "ayar" in lower:
            response = self.system_guard(user_input)
        elif self.settings["auto_route"]:
            if any(w in lower for w in ("hesapla", "topla", "kaç")):
                response = self.logic_core(user_input)
            elif any(w in lower for w in ("kod", "yaz", "program")):
                response = self.code_smith(user_input)
            elif any(w in lower for w in ("dosya", "klasör", "bilgisayar")):
                response = self.data_miner(user_input)
            else:
                response = self.creative_soul(user_input)
        else:
            response = "[Main-Brain]: Otomatik yönlendirme kapalı."
        response = response[:self.settings["max_response_length"]]
        if self.settings["save_history"]:
            self.history.append({"input": user_input, "response": response})
        return response

    def start_terminal(self):
        print(f"\nTahir OMNI OS v{self.version} başlatıldı")
        print("Durum: OFFLINE — yerel kural/şablon motoru")
        print("Komutlar: ayarlar, çıkış")
        while True:
            try:
                command = input("\nTahirOmniOS > ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nKapatılıyor...")
                break
            if command.lower() in ("çıkış", "quit", "exit"):
                print("Kapatılıyor...")
                break
            if command:
                print(self.process_input(command))


if __name__ == "__main__":
    TahirOmniOS().start()
