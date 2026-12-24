#!/usr/bin/env python3
"""Write index.json: every theme's card data, sorted by name. Stdlib only."""
import json, sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
themes = []
for f in root.glob("themes/*/theme.json"):
    t, d = json.loads(f.read_text()), f.parent
    c = t.get("colors", {})
    themes.append({
        "id": t["id"], "name": t["name"], "author": t.get("author", ""), "license": t.get("license", ""),
        "accent": c.get("accent", "#4DE3FF"), "background": c.get("background", "#07080D"),
        "url": f"themes/{d.name}/theme.json",
        "preview": f"themes/{d.name}/preview.png" if (d / "preview.png").exists() else None,
    })
themes.sort(key=lambda x: x["name"].lower())
(root / "index.json").write_text(json.dumps({"version": 1, "themes": themes}, indent=2) + "\n")
print(f"index.json: {len(themes)} themes")
