#!/usr/bin/env python3
"""Validate themes/<id>/theme.json with the same rules as Glint's parseTheme (Theme.kt), but strict:
anything the app would silently clamp or replace is an error here. Stdlib only."""
import json, re, sys
from pathlib import Path

ROWS = {"continue", "apps", "appRow", "discover"}
FONTS = {"unbounded", "figtree", "pixel"}
SOUNDS = {"classic", "soft", "chiptune", "off"}
COATS = {"orange", "black", "white", "calico", "grey"}
COLORS = ["background", "panel", "accent", "text", "muted", "glass", "glassSolid", "glassEdge", "warn"]
HEX = re.compile(r"^#([0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")


def check(t, folder):
    e = []
    if not isinstance(t, dict) or t.get("glint-theme") != 1:
        return ['missing "glint-theme": 1']

    def sec(k):
        v = t.get(k, {})
        if not isinstance(v, dict):
            e.append(f"{k}: must be an object")
            return {}
        return v

    def num(o, k, lo, hi, path, integer=False):
        if k not in o:
            return
        v = o[k]
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            e.append(f"{path}: must be a number")
        elif not lo <= v <= hi:
            e.append(f"{path}: {v} outside {lo}-{hi}")
        elif integer and v != int(v):
            e.append(f"{path}: must be a whole number")

    def one(o, k, allowed, path, ci=False):
        if k in o and (o[k].lower() if ci and isinstance(o[k], str) else o[k]) not in allowed:
            e.append(f"{path}: {o[k]!r} not one of {sorted(allowed)}")

    for k, mx in (("id", 40), ("name", 40), ("author", 60), ("license", 20)):
        v = t.get(k)
        if not isinstance(v, str) or not v.strip():
            e.append(f"{k}: required, non-empty string")
        elif len(v) > mx:
            e.append(f"{k}: longer than {mx} characters")
    i = t.get("id")
    if isinstance(i, str):
        if not re.fullmatch(r"[a-z0-9-]+", i):
            e.append("id: only lowercase letters, digits and '-'")
        if i != folder:
            e.append(f"id {i!r} must match the folder name {folder!r}")
    c = sec("colors")
    for k in COLORS:
        if k in c and not (isinstance(c[k], str) and HEX.match(c[k])):
            e.append(f"colors.{k}: {c[k]!r} is not #RRGGBB or #RRGGBBAA")
    num(c, "scrim", 0.4, 1.4, "colors.scrim")
    ty = sec("type")
    one(ty, "display", FONTS, "type.display"); one(ty, "body", FONTS, "type.body")
    num(ty, "scale", 0.85, 1.25, "type.scale")
    sh = sec("shape")
    num(sh, "tileRadius", 0, 24, "shape.tileRadius", True)
    one(sh, "tabs", {"pill", "square"}, "shape.tabs")
    fo = sec("focus")
    one(fo, "style", {"glow", "ring", "lift"}, "focus.style", True)
    num(fo, "scale", 1.0, 1.12, "focus.scale")
    wp = sec("wallpaper")
    kind = wp.get("kind", "none")
    if kind not in ("none", "gradient", "image"):
        e.append(f"wallpaper.kind: {kind!r} not one of none, gradient, image")
    if kind == "gradient":
        a = wp.get("colors")
        if not (isinstance(a, list) and len(a) >= 2 and all(isinstance(x, str) and HEX.match(x) for x in a[:2])):
            e.append("wallpaper.colors: gradient needs two valid colours")
    if kind == "image":
        u = wp.get("url")
        if not (isinstance(u, str) and u.startswith("https://")):
            e.append("wallpaper.url: image wallpapers must be https URLs")
    ly = sec("layout")
    if "rows" in ly:
        r = ly["rows"]
        if not isinstance(r, list) or any(x not in ROWS for x in r) or len(set(r)) != len(r):
            e.append(f"layout.rows: must be unique values from {sorted(ROWS)}")
        elif "apps" not in r:
            e.append('layout.rows: "apps" must stay in the list')
    for k in ("hero", "clock", "scanlines"):
        if k in ly and not isinstance(ly[k], bool):
            e.append(f"layout.{k}: must be true or false")
    one(ly, "tileSize", {"s", "m", "l"}, "layout.tileSize", True)
    one(t, "sounds", SOUNDS, "sounds")
    pe = sec("pet")
    one(pe, "kind", {"cat", "dog", "off"}, "pet.kind", True)
    one(pe, "coat", COATS, "pet.coat")
    return e


def main(root="."):
    bad = 0
    files = sorted(Path(root, "themes").glob("*/theme.json"))
    if not files:
        print("no themes found"); return 1
    for f in files:
        try:
            errs = check(json.loads(f.read_text()), f.parent.name)
        except Exception as ex:
            errs = [f"not valid JSON: {ex}"]
        if not (f.parent / "preview.png").exists():
            print(f"note: {f.parent.name} has no preview.png (optional)")
        for m in errs:
            print(f"{f}: {m}")
        bad += len(errs)
    print(f"{len(files)} themes, {bad} errors")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
