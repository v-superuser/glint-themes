# Contributing a theme

1. Make it in the [editor](editor/index.html) (or by hand, see the README) and export `<id>.json`.
2. Add `themes/<id>/theme.json`. The `id` must match the folder name: lowercase letters, digits, `-`.
3. Optional but nice: `themes/<id>/preview.png`, a 1920x1080 screenshot or editor export.
4. Run `python3 tools/validate.py`. CI runs it too and regenerates `index.json` after merge, so don't edit that file.
5. Open a PR. By submitting you license your theme under MIT.

Rules: data only, bundled fonts only, https image wallpapers you have the right to share, no trademarks or logos.
