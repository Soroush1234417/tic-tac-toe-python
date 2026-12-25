# Tic-Tac-Toe (Python CLI)

A modular, object-oriented terminal-based **Tic-Tac-Toe** game written in Python. It supports customizable board sizes (`N × N`), local 1v1 multiplayer, three levels of AI difficulty, and JSON-based game saving/loading.

## Features

- **Dynamic Board Size:** Play on the classic `3x3` grid or any custom `N × N` board (`N >= 3`).
- **Win Condition:** Fill an entire row, column, or main diagonal (N in a row).
- **Game Modes:** Three AI difficulty levels and local 1 vs 1:
  - **Easy AI:** Makes random valid moves.
  - **Medium AI:** Detects and blocks the player's immediate winning moves.
  - **Hard AI:** Prioritizes winning moves first, then blocks the player's winning threats.
  - **1 vs 1 (Local Multiplayer):** Play against another player on the same machine.
- **Save & Resume:** Press `0` on any turn to save the current match state to a local JSON file (`tic_tac_toe_save.json`) and continue later from the main menu.
- **Clean OOP Design:** Built using Python's `abc` (Abstract Base Classes) and `@property` setters for input validation.
- **Zero External Dependencies:** Uses only the Python Standard Library (`os`, `sys`, `json`, `random`, `time`, `abc`).

## Project Structure

```text
.
├── main.py                # Application entry point
├── secondary_source.py    # Core game engine, AI, board rendering, and save/load logic
├── .gitignore             # Excludes cache files and local save data
├── LICENSE                # MIT License
└── README.md              # Project documentation
```

## Prerequisites

- **Python 3.10+**

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/Soroush1234417/tic-tac-toe-python.git
   cd tic-tac-toe-python
   ```

2. Run the game:
   ```bash
   python main.py
   ```

## Controls

- Enter the **cell number** shown on the board to place your mark (`X` or `O`).
- Enter **`0`** during your turn to save the game progress.

## License

This project is open-source and available under the [MIT License](LICENSE).
