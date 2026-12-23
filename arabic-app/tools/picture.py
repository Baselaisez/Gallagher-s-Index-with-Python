#!/usr/bin/env python3
"""picture.py (v375-WEB) — a picture enters the app under the name of its content, so a cache may keep it for good.

    python3 tools/picture.py add FILE NAME     → prototype/pictures/NAME-<10 hex of its sha256>.<ext>, and the line to write in the page
    python3 tools/picture.py --check           every file there carries its own hash, is a picture, is within the size limits

NAME: small letters, digits, hyphens. webp or avif for a large picture; at most MAX_KB a file (a phone on a slow link waits for it: 100 KB
are half a second) and MAX_PX on its longer side. The page asks for it with a relative address, «pictures/NAME-….webp»: the hosted copy serves it, the
worker keeps it once seen (prototype/sw.js, PICS); in the one-file reader and in the APK the address does not exist, so every <img> needs what
is drawn without it (its onerror, or a background behind it) and a fixed width and height, or the page jumps when it arrives.
"""
import hashlib, re, shutil, sys
from pathlib import Path

HOME = Path(__file__).resolve().parents[1] / "prototype/pictures"
MAX_KB, MAX_PX = 180, 1600
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*-([0-9a-f]{10})\.(webp|avif|jpg|png)")
MAGIC = {"webp": lambda b: b[:4] == b"RIFF" and b[8:12] == b"WEBP", "avif": lambda b: b[4:12] in (b"ftypavif", b"ftypavis"), "jpg": lambda b: b[:3] == b"\xff\xd8\xff", "png": lambda b: b[:8] == b"\x89PNG\r\n\x1a\n"}


def faults(f):
    m, b = NAME.fullmatch(f.name), f.read_bytes(); out = []
    if not m: return [f"{f.name}: not NAME-<10 hex>.webp|avif|jpg|png (use «add»)"]
    if hashlib.sha256(b).hexdigest()[:10] != m[1]: out.append(f"{f.name}: its content has another hash — add it again under a new name")
    if not MAGIC[m[2]](b): out.append(f"{f.name}: not a {m[2]} file")
    if len(b) > MAX_KB * 1024: out.append(f"{f.name}: {len(b) // 1024} KB, the limit is {MAX_KB}")
    try:
        from PIL import Image
        with Image.open(f) as im:
            if max(im.size) > MAX_PX: out.append(f"{f.name}: {im.size[0]}×{im.size[1]}, the longer side is at most {MAX_PX}")
    except ImportError: pass
    except Exception as e: out.append(f"{f.name}: cannot be opened as a picture ({e})")
    return out


def main(a):
    if a[:1] == ["add"] and len(a) == 3:
        src, name = Path(a[1]), a[2]; ext = src.suffix.lower().lstrip(".").replace("jpeg", "jpg"); HOME.mkdir(parents=True, exist_ok=True)
        f = HOME / f"{name}-{hashlib.sha256(src.read_bytes()).hexdigest()[:10]}.{ext}"; shutil.copyfile(src, f); bad = faults(f)
        if bad: f.unlink(); sys.exit("\n".join(bad))
        print(f"{f}\npictures/{f.name}"); return
    if a != ["--check"]: sys.exit(__doc__)
    files = sorted(f for f in HOME.glob("*") if f.is_file() and f.suffix != ".json") if HOME.is_dir() else []; bad = [x for f in files for x in faults(f)]
    if bad: sys.exit("\n".join(bad))
    print(f"pictures: {len(files)} files, {sum(f.stat().st_size for f in files) // 1024} KB, all right")


if __name__ == "__main__": main(sys.argv[1:])
