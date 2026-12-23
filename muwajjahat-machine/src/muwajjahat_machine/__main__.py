"""Module and PyInstaller entry point for `python -m muwajjahat_machine` / `MuwajjahatMakinesi.exe`."""

import sys
import traceback

from muwajjahat_machine.cli import main


def _run() -> int:
    is_frozen = bool(getattr(sys, "frozen", False))
    argv = None
    if is_frozen and len(sys.argv) == 1:
        argv = ["serve", "--host", "127.0.0.1", "--port", "8000", "--open"]
    try:
        return main(argv)
    except Exception:
        if is_frozen:
            traceback.print_exc()
            try:
                if sys.stdin and sys.stdin.isatty():
                    input("Kapatmak için Enter'a basın...")
            except (EOFError, OSError):
                pass
            return 1
        raise


if __name__ == "__main__":
    raise SystemExit(_run())
