"""Server entry point for hosting (Embarko and any other PaaS).

Reads PORT from the environment, binds 0.0.0.0 and runs exactly the same app as run.py.
Local development is unchanged:  python run.py
"""
import os
import sys

if sys.version_info < (3, 10):
    sys.exit("Bolo Dukaan needs Python 3.10 or newer. Get it from https://www.python.org/downloads/")

for _stream in (sys.stdout, sys.stderr):  # keep Kannada/Hindi text from crashing a non-UTF-8 console
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    except Exception:
        pass

from app import config  # noqa: F401  (reads settings and creates the data folders)
from app.db import init_db
from app.main import app
from app.web import serve


def main() -> None:
    init_db()
    port = int(os.environ.get("PORT") or 8000)
    f = config.features()
    print(f"Bolo Dukaan starting on 0.0.0.0:{port}", flush=True)
    print(f"  Sarvam AI:  {'ON' if config.sarvam_ready() else 'OFF'}", flush=True)
    print(f"  Gemini:     {'ON' if config.gemini_ready() else 'OFF'}", flush=True)
    print(f"  Cashfree:   {'ON' if config.cashfree_ready() else 'OFF'}", flush=True)
    print(f"  Data dir:   {config.DATA_DIR}", flush=True)
    print(f"  Features:   {', '.join(k for k, v in f.items() if v is True) or 'none'}", flush=True)
    serve(app, "0.0.0.0", port)


if __name__ == "__main__":
    main()
