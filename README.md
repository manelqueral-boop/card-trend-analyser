# card-trend-analyser
Personal project to track the prices of several TCG prices across cardmarket to determine the benefit margin between low and trending price.

## Local development

Use Node.js 24.15 or later in the 24.x series, Python 3.14, and uv. If you use the repository-local Node.js installation, prepend its bin directory in each frontend terminal.

```powershell
$env:Path = "$(Resolve-Path .dev-tools\node_modules\.bin);$env:Path"
```

From the repository root, install the dependencies in PowerShell.

```powershell
uv venv --python 3.14 .venv
uv pip install --python .venv\Scripts\python.exe -r src/backend/requirements.txt
npm.cmd --prefix src/frontend ci
```

Run the backend and frontend in separate terminals from the repository root.

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --app-dir src/backend/app --reload
npm.cmd --prefix src/frontend start
```

Open http://localhost:4200 and type a card name, such as **Black Lotus**. After a short pause, Angular sends `GET /cardNames?q=Black%20Lotus` through its development proxy to FastAPI on port 8000. Select a suggestion to fill the search field.

Card search reads from `data/cards.sqlite`. If the card catalog is missing, run `python data/extraction_scripts/import_mtg_cards.py` with `data/mtg/mtg_cards.json` in place to populate it.

Run `npm.cmd --prefix src/frontend run build` to check the production frontend build.
