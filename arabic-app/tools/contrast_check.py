#!/usr/bin/env python3
"""contrast_check.py [--table] — the colours of the reader's themes, read off its stylesheet and measured without a browser (v491-DSA).

A theme's quiet ink and its accent on its ground and its panel: at least 4.5 : 1 in the four themes and in the device's own dark, at least 7 : 1 in the
high-contrast mode, on the second surface and in the sepia and night columns too; the mode's red, green, level and iʿrāb colours at least 7 : 1 on the ground
and the panel, its lines 3 : 1, the lines of the eight roles 4.5 : 1 (--role-tabi, which colours text too, 7 : 1); what fills a bar on the bar's ground and the
flame on the hero 3 : 1, and never less than without the mode. The mode's token list stands twice in the page (a media query and a selector cannot be
joined): both must be the same. Two more things are read off the rules themselves: no white is written on a colour of the theme (it is light in the dark
theme and in the mode: --accent-ink is what stands on it), and no text is smaller than --t-xs but for the few named in SMALL, so that all of it grows.
Exit 1 with the pairs that fail. --table prints every ratio. Standard library only.
"""
import re, sys
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "prototype/reader.html"


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + .05) / (b + .05)


def rules(css):
    """[(media or '', selector, {token: value})] of every rule that sets a custom property; comments are gone, one level of @media is read."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out, media, depth, at = [], "", 0, 0
    for m in re.finditer(r"([^{};]*)\{|\}", css):
        if m[0] == "}":
            if depth: depth -= 1
            if depth == 0: media = ""
            continue
        head = m[1].strip()
        if head.startswith("@media"): media, depth = head[6:].strip(), 1; continue
        end = css.find("}", m.end())
        if css.find("{", m.end(), end) >= 0: depth += 1; continue          # @keyframes and the like
        d = dict(re.findall(r"--([\w-]+)\s*:\s*([^;}]+)", css[m.end():end]))
        depth += 1
        if d: out.append((media, re.sub(r"\s+", " ", head), {k: v.strip() for k, v in d.items()}))
    return out


def weight(s):
    """a selector's specificity: ids, classes with attributes and :root, elements (what stands in :not() counts, :not itself does not)"""
    x = re.sub(r":not\(([^)]*)\)", r"\1", s)
    ids, cls = len(re.findall(r"#[\w-]+", x)), len(re.findall(r"\.[\w-]+|\[[^\]]+\]|:root", x))
    return ids, cls, len(re.findall(r"(?:^| )(?:html|body|main)", x))


def tokens(rs, fits):
    """The tokens one state of the page ends with: every rule that fits it, by specificity, then in the page's order."""
    hits = [(max(weight(s) for s in sel.split(", ") if fits(media, s)), i, d) for i, (media, sel, d) in enumerate(rs) if any(fits(media, s) for s in sel.split(", "))]
    out = {}
    for _, _, d in sorted(hits, key=lambda h: h[:2]): out.update(d)
    for _ in range(3): out = {k: re.sub(r"^var\(--([\w-]+)\)$", lambda m: out.get(m[1], m[0]), v) for k, v in out.items()}
    return out


def state(theme=None, dark=False, more=None, column=None):
    """fits() of one state: a named theme or none (the device's, dark or not), the mode asked for by the device or the learner, a tinted column"""
    col = "main#story:not(.shelf350)"
    def fits(media, s):
        if media not in ("", "(prefers-color-scheme: dark)", "(prefers-contrast: more)"): return False
        if "color-scheme" in media and not dark: return False
        if "prefers-contrast" in media and more != "device": return False
        m = re.fullmatch(r'(?:((?::root)+|html)?((?:\[[^\]]+\]|:not\(\[[^\]]+\]\))*))(?: ?body\[data-rt="(\w+)"\] ' + re.escape(col) + ")?", s)
        if not m or (not m[1] and not m[3]): return False
        if m[3] and m[3] != column: return False
        for no, a, v in re.findall(r'(:not\()?\[data-([\w-]+)(?:="([\w-]+)")?\]', m[2] or ""):
            have = {"theme": theme, "contrast": "more" if more == "learner" else None}.get(a, "?")
            if ((have == v) if v else have is not None) == bool(no): return False
        return True
    return fits


ROLES = ["role-" + r for r in ("fail", "maful", "mubtada", "khabar", "mudaf", "hal", "tabi", "jarr")]
# the only fixed sizes under .8125rem, the scale's smallest (v491-GOR; .72 before): the meaning under a word, an ornament, and the figures inside a drawing (px of the drawing's own scale)
SMALL = {".word.stacked .w-gl": "the meaning under a word", ".lib-card .t::after": "an ornament"}
DRAWN = r"(?:^|, )(?:\.sj-[nc]|\.at-star text|\.kn-rungn|\.ts-(?:shape|sub)|\.ts-(?:rank|ta|num) text|\.map366 text)(?:$|, )"


def written(css):
    """what the rules say themselves: white on a theme's colour, a fixed size under --t-xs"""
    out = []
    for sel, body in re.findall(r"([^{};]+)\{([^{}]*)\}", re.sub(r"/\*.*?\*/", "", css, flags=re.S)):
        sel = re.sub(r"\s+", " ", sel).strip()
        if re.search(r"background[\w-]*:\s*var\(--(?:accent|ok|danger|gold|fire|lvl\d)\b", body) and re.search(r"(?:^|[;\s])(?:color|fill):\s*(?:#fff\b|#ffffff\b|white\b)", body, re.I):
            out.append(f"{sel}: white on a colour of the theme (write var(--accent-ink))")
        for n, u in re.findall(r"font(?:-size)?:[^;]*?(?<![\w.])(\d*\.?\d+)(rem|px)", body):
            if 0 < float(n) * (16 if u == "rem" else 1) < 12.9 and sel not in SMALL and not re.search(DRAWN, sel): out.append(f"{sel}: {n}{u} is smaller than --t-xs")
    return out


def main():
    css = "\n".join(re.findall(r"<style>(.*?)</style>", PAGE.read_text(encoding="utf-8").split("\n<script>", 1)[0], re.S))
    rs, bad, table = rules(css), [], "--table" in sys.argv
    twice = [d for m, s, d in rs if d.get("ink") == "var(--hc-ink)"]
    if len(twice) != 2 or twice[0] != twice[1]: bad.append(f"the high-contrast token list must stand twice and alike: {len(twice)} found")
    # the few sheets that stand in the code (one rule a line, from its selector on)
    code = PAGE.read_text(encoding="utf-8").split("\n<script>", 1)[1]
    bad += written(css) + written("\n".join(l for l in code.split("\n") if re.match(r"[.#][\w-]+[^={}();]*\{ [\w-]+: ", l))); n = 0
    for name, theme, dark in [("paper", "paper", 0), ("mürekkep", "murekkep", 0), ("gece", "gece", 0), ("bahçe", "bahce", 0), ("device", None, 0), ("device, dark", None, 1)]:
        for more in (None, "device", "learner"):
            for column in (None,) if not more else (None, "sepia", "night"):
                t = tokens(rs, state(theme, dark, more, column))
                was = tokens(rs, state(theme, dark, None, column)) if more else None
                grounds = ["ground", "panel"] + (["sf2"] if more else []) if not column else ["bg", "panel"]
                pairs = [(a, g, 7 if more else 4.5) for a in ("ink", "ink-soft", "accent") for g in grounds]
                if more: pairs += [(a, g, 7) for a in ("danger", "ok", "lvl1", "lvl2", "lvl3", "lvl4", "irab-ink") for g in grounds[:2]] + [("line", g, 3) for g in grounds[:2]] + [("accent-ink", "accent", 7)] \
                    + [(a, g, 7 if a == "role-tabi" else 4.5) for a in ROLES for g in grounds] + [(a, "track", 3) for a in ("accent", "ok", "lvl3", "lvl4")] \
                    + ([("fire-hero", "hero", 7), ("fire-today", "hero-ink", 7)] if not column else [])
                for a, g, least in pairs:
                    if not all(re.fullmatch(r"#[0-9A-Fa-f]{6}", t.get(x, "")) for x in (a, g)): bad.append(f"{name}/{more}/{column}: --{a} or --{g} is no plain colour: {t.get(a)} {t.get(g)}"); continue
                    r = ratio(t[a], t[g]); n += 1
                    if table: print(f"{name:13} {more or '-':8} {column or '-':6} {a:10} on {g:7} {r:5.2f}")
                    b = [was.get({"track": "line", "fire-hero": "fire", "fire-today": "fire"}.get(x, x), "") for x in (a, g)] if more and not column else None
                    if b and all(re.fullmatch(r"#[0-9A-Fa-f]{6}", x) for x in b) and r < ratio(*b): bad.append(f"{name}/{more}: --{a} on --{g} is worse in the mode: {r:.2f}, before {ratio(*b):.2f}")
                    if r < least: bad.append(f"{name}, contrast {more or 'as it is'}{', ' + column if column else ''}: --{a} on --{g} {r:.2f} < {least}")
                if more and (t.get("t-xs"), t.get("t-sm")) != (".875rem", ".9375rem"): bad.append(f"{name}/{more}: --t-xs {t.get('t-xs')}, --t-sm {t.get('t-sm')}")
    if bad: sys.exit("contrast_check: " + "\n  ".join(bad))
    print(f"contrast: {n} pairs in 6 themes, all at or above their floor")


if __name__ == "__main__":
    main()
