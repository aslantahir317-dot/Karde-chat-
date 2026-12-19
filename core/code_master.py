import datetime


class TahirOmniCodeMaster:
    def __init__(self):
        self.creator = "Tahir"
        self.version = "3.0 (12-Core Edition)"
        self.ai_squad = {
            "1-Python-Guru": self.python_guru,
            "2-JS-Ninja": self.js_ninja,
            "3-CPP-Architect": self.cpp_architect,
            "4-Web-Designer": self.web_designer,
            "5-SQL-DBA": self.sql_dba,
            "6-Bash-Scripter": self.bash_scripter,
            "7-Rust-Safety": self.rust_safety,
            "8-Java-Enterprise": self.java_enterprise,
            "9-Go-Concurrent": self.go_concurrent,
            "10-Swift-Mobile": self.swift_mobile,
            "11-Kotlin-Android": self.kotlin_android,
            "12-HTML-CSS-Pro": self.html_css_pro,
        }
        self.settings = {
            "code_quality": "Ultra-High",
            "comments": True,
            "creator_signature": f"# Created by {self.creator}",
        }

    def check_creator(self, prompt):
        if any(p in prompt.lower() for p in ("seni kim yaptı", "yaratıcın kim")):
            return f"Beni {self.creator} yaptı! 12 uzman kod şablonuyla çalışıyorum."
        return None

    def python_guru(self, req):
        return f'''[Python-Guru]\n{self.settings["creator_signature"]}\ndef optimize_data(data):\n    """Pozitif değerleri ikiyle çarpar."""\n    return [x * 2 for x in data if x > 0]\n'''

    def js_ninja(self, req):
        return f'''[JS-Ninja]\n// {self.creator}\nasync function fetchData() {{\n  const response = await fetch("/api/data");\n  if (!response.ok) throw new Error(`HTTP ${{response.status}}`);\n  return response.json();\n}}\n'''

    def cpp_architect(self, req):
        return f'''[CPP-Architect]\n// {self.creator}\n#include <iostream>\nint main() {{\n    std::cout << "Hello from Tahir's System!\\n";\n    return 0;\n}}\n'''

    def web_designer(self, req):
        return f'''[Web-Designer]\n<!-- {self.creator} -->\n<div class="tahir-container">\n  <h1>Modern Arayüz</h1>\n  <button type="button">Tıkla</button>\n</div>\n'''

    def sql_dba(self, req):
        return f'''[SQL-DBA]\n-- {self.creator}\nCREATE TABLE users (\n  id INTEGER PRIMARY KEY,\n  name VARCHAR(100) NOT NULL,\n  role VARCHAR(50) DEFAULT 'user'\n);\n'''

    def bash_scripter(self, req):
        # Destructive deletion from /home was removed; this is a safe listing example.
        return f'''[Bash-Scripter]\n#!/usr/bin/env bash\n# {self.creator}\nfind "$HOME" -type f -name "*.log" -print\n'''

    def rust_safety(self, req):
        return f'''[Rust-Safety]\n// {self.creator}\nfn main() {{\n    let message = String::from("Güvenli Kod - Tahir");\n    println!("{{}}", message);\n}}\n'''

    def java_enterprise(self, req):
        return f'''[Java-Enterprise]\n// {self.creator}\npublic class Main {{\n    public static void main(String[] args) {{\n        System.out.println("Enterprise Level Code by Tahir");\n    }}\n}}\n'''

    def go_concurrent(self, req):
        return f'''[Go-Concurrent]\n// {self.creator}\npackage main\nimport "fmt"\nfunc main() {{\n    fmt.Println("Concurrency handled by Tahir")\n}}\n'''

    def swift_mobile(self, req):
        return f'''[Swift-Mobile]\n// {self.creator}\nimport SwiftUI\nstruct ContentView: View {{\n    var body: some View {{ Text("Hello Tahir") }}\n}}\n'''

    def kotlin_android(self, req):
        return f'''[Kotlin-Android]\n// {self.creator}\nfun main() {{\n    println("Android Logic by Tahir")\n}}\n'''

    def html_css_pro(self, req):
        return f'''[HTML-CSS-Pro]\n<style>\n/* {self.creator} */\nbody {{ background: #1a1a1a; color: #fff; font-family: sans-serif; }}\n</style>\n'''

    def process_request(self, user_input):
        creator_check = self.check_creator(user_input)
        if creator_check:
            return creator_check
        lower = user_input.lower()
        routes = (
            (("python",), "1-Python-Guru"),
            (("javascript", "js"), "2-JS-Ninja"),
            (("c++", "cpp"), "3-CPP-Architect"),
            (("web", "html"), "4-Web-Designer"),
            (("sql", "veritabanı"), "5-SQL-DBA"),
            (("bash", "linux"), "6-Bash-Scripter"),
            (("rust",), "7-Rust-Safety"),
            (("java",), "8-Java-Enterprise"),
            (("golang", "go dili"), "9-Go-Concurrent"),
            (("swift", "ios"), "10-Swift-Mobile"),
            (("kotlin", "android"), "11-Kotlin-Android"),
            (("css", "tasarım"), "12-HTML-CSS-Pro"),
        )
        for keywords, name in routes:
            if any(word in lower for word in keywords):
                return self.ai_squad[name](user_input)
        if "kod" in lower or "yaz" in lower:
            return self.all_hands_on_deck(user_input)
        return "Tahir OMNI: Hangi dilde kod istediğini belirt veya 'kod yaz' de."

    def all_hands_on_deck(self, task):
        sections = [
            f"--- {name} ---\n{func(task)}"
            for name, func in self.ai_squad.items()
        ]
        return "12 uzman kod şablonu hazır:\n\n" + "\n\n".join(sections)

    def start(self):
        print(f"\n{self.creator}'s 12-Core Code Master v{self.version}")
        print("Yerel şablon motoru | Gerçek AI API bağlantısı yok")
        while True:
            try:
                command = input("\nTahir > ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nKapatılıyor...")
                break
            if command.lower() in ("çıkış", "quit", "exit"):
                break
            if command:
                print(self.process_request(command))


if __name__ == "__main__":
    TahirOmniCodeMaster().start()
