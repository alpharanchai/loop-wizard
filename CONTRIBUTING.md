# Contributing to Merlin's Loop

Thanks for helping make agent loops safer. Merlin's Loop is deliberately tiny and dependency-free — keep it that way.

## Ground rules
- **No runtime dependencies.** The CLI is pure Python 3; the web app is one self-contained `index.html` with no external requests (CSP-safe). PRs that add a dependency need a strong reason.
- **The CLI and the web app must agree.** They share one engine and one set of templates. If you change a template or the output logic, change it in both `templates/` (CLI) and the embedded copies in `web/index.html`, and confirm the output is byte-identical.
- **The done-condition guardrail is sacred.** A loop with no checkable done-condition must be refused. Don't add an escape hatch.

## Running the tests
```bash
python3 -m pytest tests/ -q
```
On Windows, add `-s` if pytest's output capture trips `WinError 6`.

## Adding an output format
1. Add a template to `templates/<name>.md` (and the matching `<script type="text/template" data-dialect="<name>">` block in `web/index.html`).
2. Add `<name>` to `DIALECTS` in both `loop_wizard.py` and `web/index.html`.
3. Add it to `test_all_dialects_render_clean`.

## Regenerating the screenshots
The README images are captured headless from the live web app:
```bash
chrome --headless=new --window-size=1360,1180 --force-device-scale-factor=2 \
  --screenshot=assets/screenshot-loop.png "http://localhost:8641/?demo=replies"
```
(`assets/banner.html` rasterizes to `assets/banner.png` the same way.)

PRs welcome. Keep it simple, keep it guard-railed.
