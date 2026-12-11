# Saving a high score safely

The example is a DIFFERENT game (the best lap time in a racing game), so the method is yours to apply.

```python
from pathlib import Path

BEST_FILE = Path(__file__).with_name("best_lap.txt")

def load_best(path=BEST_FILE):
    try:
        return float(Path(path).read_text(encoding="utf-8").strip())
    except (FileNotFoundError, ValueError):
        return None          # no file yet, or the file does not hold a number

def save_best(seconds, path=BEST_FILE):
    Path(path).write_text(str(seconds), encoding="utf-8")
```

## Rules
- The first run has no file: return a default (0 for a score) instead of crashing.
- Someone may edit the file by hand: a ValueError must not crash the game either.
- Build the path from the script's folder (Path(__file__)), or the file moves when you start the game from
  another folder.
- Save only when the new score is higher, and tell the player ("New high score!").
- Add the score file to .gitignore so your test scores are not in the repository.
