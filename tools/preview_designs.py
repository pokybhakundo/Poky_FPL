"""Read-only design preview. Run: python3 tools/preview_designs.py"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
# Local snapshots fill gaps in docs/data without copying or editing those files.
SNAPSHOTS = {
    "manager_insights.json",
    "bracket_state_classic.json",
    "bracket_state_h2h.json",
}


class PreviewHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        translated = super().translate_path(path)
        requested = urlsplit(path).path
        if requested.startswith("/data/"):
            name = requested.removeprefix("/data/")
            fallback = ROOT / "state" / name
            if name in SNAPSHOTS and not Path(translated).exists() and fallback.is_file():
                return str(fallback)
        return translated


if __name__ == "__main__":
    handler = partial(PreviewHandler, directory=str(DOCS))
    server = ThreadingHTTPServer(("127.0.0.1", 8765), handler)
    print("Design Lab: http://127.0.0.1:8765/design-lab.html", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
