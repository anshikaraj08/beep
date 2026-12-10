"""GET /jobs?city=Pune&q=analyst -> fresher jobs as JSON, newest first.

Standard library only. Run from the project root: python -m backend.app
"""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from jobfeed.feed import load, search

JOBS = load(Path(__file__).resolve().parent.parent / "data" / "jobs.json")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        path = url.path.rstrip("/")
        if path == "":
            return self._send(200, {
                "endpoint": "GET /jobs",
                "params": {"city": "filter by city, e.g. Pune", "q": "text in the job title, e.g. analyst"},
                "example": "/jobs?city=Pune&q=analyst",
            })
        if path != "/jobs":
            return self._send(404, {"error": "not found", "try": "/jobs?city=Pune&q=analyst"})
        params = parse_qs(url.query)
        self._send(200, search(
            JOBS,
            city=params.get("city", [None])[0],
            role_contains=params.get("q", [None])[0],
        ))

    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Serving on http://127.0.0.1:{port}/jobs")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
