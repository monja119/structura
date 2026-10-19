if __package__:
    from .ui import lancer
else:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from dalot.ui import lancer


if __name__ == "__main__":
    lancer()
