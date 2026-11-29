import json
from pathlib import Path

DATEI = Path(__file__).resolve().parent / "gewerbe.json" # Im selben Ordner unsere Daten also gewerbe.json nehmen.


def lade_alle():
    with open(DATEI, "r", encoding="utf-8") as f:
        return json.load(f)


def speichere_alle(daten):
    with open(DATEI, "w", encoding="utf-8") as f:
        json.dump(daten, f, indent=2, ensure_ascii=False) # ensure_ascii=False damit öäü gespeichert werden. indent=2 damit es eingerückt wird um 2 leerzeichen.