# Magic AI — platform site (preview)

Static multilingual site for Magic AI: Russian (root), English (`/en/`) and Chinese (`/zh/`).

Live preview: https://magic-ai-platform-preview.netlify.app/

## Structure
- `site/` — ready-to-publish static site (Netlify `publish = "."` inside this folder).
- `tools/build.py` — generates the Russian pages into a folder: `python3 tools/build.py <out_dir>`.
- `tools/i18n/` — translations. `extract.py` collects Russian strings into `ru.json`; `en.txt` and `zh.txt` hold translations by line number; `apply.py <ru_dir> <out_dir>` builds the EN and ZH versions and the language switcher.

## Notes
- Product screens are illustrations on test data marked «ПРИМЕР» (EXAMPLE); companies, factories and amounts are fictional. The screen images themselves are in Russian.
- Photos are loaded from commagic.ai.
- The pilot form uses Netlify Forms.
