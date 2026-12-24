# Glint themes

Community themes for Glint, the Android TV launcher.
A theme is one JSON file: data only, never code. Glint clamps every field and falls back to Classic per field, so a bad
theme can't crash or slow the launcher.

## Make one

- **Editor**: open `editor/index.html` (or the hosted copy on GitHub Pages). From the QR code on your TV it can apply
  themes live. Export gives you `<id>.json`.
- **By hand**: copy a file from `themes/` and edit it. Every field is optional.

## Format (`"glint-theme": 1`)

Colours are CSS order: `#RRGGBB` or `#RRGGBBAA`.

| Field | Values | Default (Classic) |
|---|---|---|
| `glint-theme` | `1` (required) | |
| `id` | lowercase letters, digits, `-`; max 40; must match the folder | `custom` |
| `name` / `author` / `license` | text; max 40 / 60 / 20 | `Untitled` / empty / empty |
| `colors.background` | Ink behind everything, text on light chips | `#07080D` |
| `colors.panel` | tiles before their photo loads, icon tiles | `#151827` |
| `colors.accent` | focus glow / ring, highlights | `#4DE3FF` |
| `colors.text` | main text | `#FFFFFF` |
| `colors.muted` | meta lines; dimmer text derives from it | `#FFFFFFCC` |
| `colors.glass` | glass tint over the blurred backdrop | `#16182A59` |
| `colors.glassSolid` | glass when blur is off | `#10121EDB` |
| `colors.glassEdge` | glass edge line | `#FFFFFF21` |
| `colors.warn` | move mode | `#FFC35C` |
| `colors.scrim` | backdrop scrim strength, 0.4 to 1.4 | `1` |
| `type.display`, `type.body` | `unbounded`, `figtree`, `pixel` | `unbounded`, `figtree` |
| `type.scale` | 0.85 to 1.25 | `1` |
| `shape.tileRadius` | dp, whole number 0 to 24 | `12` |
| `shape.tabs` | `pill`, `square` | `pill` |
| `focus.style` | `glow`, `ring`, `lift` | `glow` |
| `focus.scale` | 1.0 to 1.12 | `1.07` |
| `wallpaper.kind` | `none`, `gradient` (`colors`: two colours), `image` (`url`: https only) | `none` |
| `layout.rows` | any of `continue`, `apps`, `appRow`, `discover`, in order; `apps` must stay | all four in that order |
| `layout.hero`, `layout.clock` | `true` / `false` | `true` |
| `layout.tileSize` | `S`, `M`, `L` | `M` |
| `layout.scanlines` | `true` / `false` (baked into the backdrop, not a live layer) | `false` |
| `sounds` | `classic`, `soft`, `chiptune`, `off` | `classic` |
| `pet.kind` | `cat`, `dog`, `off` | `cat` |
| `pet.coat` | `orange`, `black`, `white`, `calico`, `grey` | `orange` |

Keep text readable: aim for a text/background contrast of 7:1 or better and accent/background of 3:1 or better.

## Rules

- Data only. No code, no scripts.
- Bundled fonts only (`unbounded`, `figtree`, `pixel`).
- Image wallpapers must be `https://` and yours to share.
- No trademarks or logos.

## Submit

Open a PR adding `themes/<id>/theme.json` and `themes/<id>/preview.png` (a 1920x1080 screenshot or editor export).
`python3 tools/validate.py` checks the rules; CI runs it and rebuilds `index.json`. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT, see [LICENSE](LICENSE). Themes derived from other palettes credit them in `author`.
