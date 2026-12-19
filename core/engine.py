import random

from modules.ai_bridge import AIBridge
from modules.system_ops import SystemOps
from modules.data_handler import DataHandler


class OmniEngine:
    def __init__(self, creator="Tahir"):
        self.creator = creator
        self.ai_bridge = AIBridge()
        self.sys_ops = SystemOps()
        self.data_handler = DataHandler()
        self.history = []

    def process(self, command):
        # Kimlik kontrolü
        if "kim yaptı" in command.lower():
            return f"Beni {self.creator} yaptı! 🚀 Ben tüm AI ağlarını yönetiyorum."

        # Komut analizi ve yönlendirme
        if "kod" in command:
            return self.ai_bridge.request_code(command)
        elif "dosya" in command:
            return self.sys_ops.list_files()
        else:
            return self.ai_bridge.chat(command)
