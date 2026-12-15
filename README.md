# itsbea
Static portfolio. No build step on host.
- Rebuild: `pip install pillow && python3 build/build.py` (regenerates html, thumbs/, assets/)
- Cloudflare Pages: framework none, build command empty, output dir `/`
- Content: `content/**/meta.json` + webp. Missing uploads: `MISSING-IMAGES.md`
- Landing video: drop `assets/landing.mp4` (muted loop). Fallback = blurred photo cuts.
- Article rows: `build/articles.json`. Per-set short line: `LINES` in `build/build.py`
