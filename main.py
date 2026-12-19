from core.engine import OmniEngine
from ui.interface import TerminalUI


def main():
    print("🚀 Tahir OMNI Sistemi Başlatılıyor...")
    # Tahir'in izniyle sistemi başlat
    engine = OmniEngine(creator="Tahir")
    ui = TerminalUI(engine)
    ui.start()


if __name__ == "__main__":
    main()
