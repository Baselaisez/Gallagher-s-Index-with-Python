"""(v377-SUI) loaded by the python processes a smoke check starts while tools/smoke_affected.py --record runs: notes every file opened and every
folder listed (sys.addaudithook) in SMOKE_TOUCH_KIDS. Without that variable it does nothing."""
import os, sys
_k = os.environ.get("SMOKE_TOUCH_KIDS")
if _k:
    _s = set()
    def _h(ev, a):
        try:
            if ev == "open" and isinstance(a[0], (str, bytes)): _s.add(os.path.abspath(os.fsdecode(a[0])))
            elif ev in ("os.listdir", "os.scandir"): _s.add(os.path.abspath(os.fsdecode(a[0] or ".")) + "/")
        except Exception: pass
    def _w():
        t = "".join(p + "\n" for p in list(_s) if "\n" not in p)
        fd = os.open(_k, os.O_WRONLY | os.O_APPEND | os.O_CREAT); os.write(fd, t.encode()); os.close(fd)
    sys.addaudithook(_h)
    import atexit; atexit.register(_w)
