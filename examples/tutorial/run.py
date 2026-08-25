"""Runner entry point for swe-verify's process fixture.

Not part of the Flaskr tutorial app itself — just infra glue so a plain
`python run.py` (the shape a debug-adapter-launched process fixture needs)
can bring the real app up on the port swe-verify allocates, against a
freshly-initialized database each run.
"""
import os

from flaskr import create_app

app = create_app()

with app.app_context():
    from flaskr.db import init_db
    init_db()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="127.0.0.1", port=port)
