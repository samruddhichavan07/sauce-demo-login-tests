# Sauce Demo login tests

Three login checks written with Python, pytest and Playwright.

| Test | Expected |
|---|---|
| `standard_user` with the correct password | Products page opens with 6 products |
| `locked_out_user` with the correct password | Refused: "Epic sadface: Sorry, this user has been locked out." |
| `standard_user` with a wrong password | Refused: "Epic sadface: Username and password do not match any user in this service" |

## Run

Needs Python 3.10 or newer and an internet connection.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest -v
```

Add `--headed --slowmo 500` to watch the browser. Expected result: `3 passed`.

To test another copy of the site, set `SITE_URL` (for example `http://localhost:4173/`).

## Why the results are repeatable

- Each test gets a fresh browser context, so no cart or login carries over.
- There are no fixed waits; Playwright's `expect` waits for each condition.
- Locators use the site's `data-test` attributes where available.

## AI use

The code was drafted with an AI assistant (Claude).
