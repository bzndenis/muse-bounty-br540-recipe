import os

TEXT = "Baccarat Rouge 540 at Home - inspired-by extrait, 100 ml (about 8% fragrance). Blend in drops: saffron infusion 10% 25, jasmine absolute 10% 20, amberwood 15, ambergris tincture 10% 15, fir balsam 12, cedarwood oil 18, sugar cane absolute 10% 12, ambroxan 10% dilution 40, oakmoss absolute 10% 8; top up 90 ml perfumer's alcohol (96%). Macerate 4 weeks dark + cool, chill-filter, rest 48h. It is settled when the alcohol edge fades and the scent smells the same from morning to night. Wear: 1-2 sprays, wrists and neck; let it dry before judging, the sugar-amber base blooms after 20 minutes. Safety: patch test 24h, oakmoss can sensitise, alcohol flammable, ventilate, store cool/dark."


def main():
    assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} chars, limit is 1-1000"
    assert TEXT.strip() == TEXT and "\n" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
