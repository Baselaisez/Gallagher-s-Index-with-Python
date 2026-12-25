#!/usr/bin/env python3
"""scene_cards.py (v491-GOR) — a story card's painting is cut from the scene its page already ships, never from the large original.

    python3 tools/scene_cards.py            → prototype/pictures/card-<story>-<hash>.avif for every story of content/scenes.json → «cards»
    python3 tools/scene_cards.py --check    every painted story has its card, cut from the scene of today, and no card is left over

The scene is a 780×390 strip; the card is a 3:2 window of it (585×390) drawn at 480×320, sharp on a phone at 2× and 3×. «cards» gives the window's
left edge for each story, set by eye so that the animal or the thing stays in the frame. A new scene needs a line there; --check says so.
The strips are clean; the 1280×720 originals carry marks at their lower edge in five pictures, so a new cut from those needs a new look.
"""
import hashlib, io, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PICS, MAP = ROOT / "prototype/pictures", ROOT / "content/scenes.json"
SIZE, WINDOW, QUALITY = (480, 320), 585, 45


def files():
    out = {}
    for f in PICS.glob("*"):
        m = re.fullmatch(r"([a-z0-9-]+)-[0-9a-f]{10}\.(?:webp|avif)", f.name)
        if m:
            out.setdefault(m[1], []).append(f)
    return out


def cut(strip, x):
    from PIL import Image
    im = Image.open(strip).convert("RGB")
    if im.size != (780, 390):
        raise SystemExit(f"{strip.name}: {im.size}, a scene is 780×390")
    if not 0 <= x <= 780 - WINDOW:
        raise SystemExit(f"{strip.name}: the window's edge {x} lies outside 0–{780 - WINDOW}")
    b = io.BytesIO()
    im.crop((x, 0, x + WINDOW, 390)).resize(SIZE, Image.LANCZOS).save(b, "AVIF", quality=QUALITY, speed=4)
    return b.getvalue()


def faults(m, have):
    out, st, cards = [], m["stories"], m.get("cards") or {}
    painted = {s for s, n in st.items() if n in have}
    out += [f"{s}: a scene and no line in «cards»" for s in sorted(painted - set(cards))]
    out += [f"{s}: a line in «cards» and no scene" for s in sorted(set(cards) - painted)]
    for s in sorted(painted & set(cards)):
        fs = have.get("card-" + s, [])
        if len(fs) != 1:
            out.append(f"{s}: {len(fs)} card files, one is right")
        elif cards[s]["of"] != have[st[s]][0].name.rsplit("-", 1)[1][:10]:
            out.append(f"{s}: its card was cut from an older scene")
    out += [f"{n}: a card of no painted story" for n in sorted(have) if n.startswith("card-") and n[5:] not in painted]
    return out


def main(a):
    m, have = json.loads(MAP.read_text(encoding="utf-8")), files()
    if a == ["--check"]:
        bad = faults(m, have)
        if bad:
            sys.exit("\n".join(bad))
        n = [f for k, v in have.items() if k.startswith("card-") for f in v]
        print(f"scene cards: {len(n)} files, {sum(f.stat().st_size for f in n) // 1024} KB, all right")
        return
    if a:
        sys.exit(__doc__)
    total = 0
    for s, c in m["cards"].items():
        strip = have[m["stories"][s]][0]
        b = cut(strip, c["x"])
        c["of"] = strip.name.rsplit("-", 1)[1][:10]
        name = f"card-{s}-{hashlib.sha256(b).hexdigest()[:10]}.avif"
        for old in have.get("card-" + s, []):
            if old.name != name:
                old.unlink()
        (PICS / name).write_bytes(b)
        total += len(b)
    MAP.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(m['cards'])} cards, {total // 1024} KB")


if __name__ == "__main__":
    main(sys.argv[1:])
