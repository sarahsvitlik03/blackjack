# Blackjack 2.0 – Fox Project (Flask)

The game logic in `blackjack_game.py` is copied unchanged from `Blackjack Project.ipynb`.
`app.py` (Flask) runs it on the server and connects its `print()`/`input()` to the web page.
Everything runs in Python; the page is rendered with Jinja and uses no JavaScript.
The game's typewriter pauses (`tw`, `fast_tw`, `slow_tw`) are recorded in Python and replayed with CSS, so text and cards appear at the game's own pace. Click **Skip** to show everything at once.

## Run locally
```
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app app run --debug --port 5001
```
Open http://127.0.0.1:5001 (on a Mac, port 5000 is used by AirPlay Receiver).

Type your answer in the box and press Enter. Saving (option 5) writes `blackjack_save.json` in this folder. A new game offers to load it.

## Files
- `app.py` – Flask routes: `/` (table page), `/answer` (sends your answer to the game), `/new` (new game after game over)
- `blackjack_game.py` – your notebook's game code
- `templates/index.html`, `static/style.css` – the table design; cards and scores come from the game's `player`, `dealer` and `CARDHAND`

## GitHub Pages (`docs/`)
GitHub Pages only serves static files, so it can't run Flask. `docs/` is a static copy that runs the same `blackjack_game.py` in the browser with [Pyodide](https://pyodide.org):
- `docs/web.py` – the game runner and table views from `app.py`, without Flask. Each answer replays the game from the start with the same random seed, so it stops at the same `input()` the Flask app would.
- `docs/page.html` – the table template (same as `templates/index.html`); `docs/index.html` loads Pyodide and passes your answers to `web.py`.
- Your game and saves are kept in the browser's localStorage.

If you change `blackjack_game.py` or `static/style.css`, copy them into `docs/` too. Test locally with `python3 -m http.server -d docs` and open http://localhost:8000.
