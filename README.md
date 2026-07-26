# Tic-Tac-Toe Game

A browser-based Tic-Tac-Toe game built as a single self-contained HTML file. Two players take turns placing **X** and **O** on a 3×3 grid until one player wins or the board is full.

## Features

- **Two-player gameplay** — Players alternate between X and O on each turn.
- **Win detection** — Automatically detects wins across rows, columns, and diagonals.
- **Visual feedback** — Winning cells are highlighted with a glow animation; draw games are clearly indicated.
- **Restart** — Use the **Restart / Play Again** button to start a new game at any time.
- **Responsive design** — Layout adapts to different screen sizes, including mobile devices.
- **Accessible UI** — Cells include ARIA labels for screen readers.

## Getting Started

No build step or dependencies are required. The game runs entirely in the browser.

### Option 1: Open the file directly

1. Clone or download this repository.
2. Open `prueba.py` in any modern web browser (Chrome, Firefox, Edge, Safari).

> **Note:** Despite the `.py` extension, `prueba.py` is an HTML file containing embedded CSS and JavaScript. Browsers will render it correctly when opened directly.

### Option 2: Serve locally (optional)

If you prefer serving the file over HTTP:

```bash
# Python 3
python -m http.server 8000
```

Then open [http://localhost:8000/prueba.py](http://localhost:8000/prueba.py) in your browser.

## How to Play

1. Player **X** goes first.
2. Click an empty cell to place your mark.
3. The status bar shows whose turn it is.
4. The first player to get three marks in a row (horizontal, vertical, or diagonal) wins.
5. If all nine cells are filled with no winner, the game is a draw.
6. Click **Restart / Play Again** to reset the board.

## Project Structure

```
test1260726/
├── prueba.py    # Single-file Tic-Tac-Toe game (HTML + CSS + JavaScript)
└── README.md    # Project documentation
```

## Technology

| Layer        | Details                                      |
| ------------ | -------------------------------------------- |
| Markup       | HTML5                                        |
| Styling      | CSS (custom properties, Grid, animations)    |
| Logic        | Vanilla JavaScript (no frameworks)           |

## License

This project is open source. Feel free to use and modify it for learning or personal use.
