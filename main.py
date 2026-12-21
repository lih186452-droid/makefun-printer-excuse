from pathlib import Path

ENTRY = "I know your cab's here, but you slammed Tray 2 shut with your knee again, so I'm not letting go of your boarding pass until you apologize to the tray."


if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
