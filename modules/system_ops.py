import os
import platform


class SystemOps:
    def list_files(self):
        return os.listdir('.')

    def get_system_info(self):
        return {
            "os": platform.system(),
            "processor": platform.processor(),
            "creator_permission": "Tahir",
        }
