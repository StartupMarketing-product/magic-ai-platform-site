# Magic AI — platform site (preview)

Static multilingual site for Magic AI: Russian (root), English (`/en/`), Chinese (`/zh/`) and Hebrew (`/he/`, right-to-left).

Live preview: https://magic-ai-platform-preview.netlify.app/

## Structure
- `site/` — ready-to-publish static site (Netlify: publish this folder).
- `tools/build.py` — generates the Russian pages: `python3 tools/build.py <ru_dir>`.
- `tools/i18n/` — translations. `extract.py` collects Russian strings into `ru.json`; `en.txt`, `zh.txt`, `he.txt` hold translations by line number; `apply.py <ru_dir> <out_dir>` builds all language versions and the language switcher.
- `tools/screens/` — product screen illustrations (English). `python3 screens.py html && node render.js` renders them to PNG.

## Notes
- Product screens are illustrations on test data marked EXAMPLE; companies, factories and amounts are fictional.
- Photos are loaded from commagic.ai.
- The pilot form uses Netlify Forms.
- Translations were made with AI and have not yet been checked by native speakers.
