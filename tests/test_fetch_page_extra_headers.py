"""Custom headers for auditing a protected site go only to the audited
origin. A redirect to another port, host or scheme must not carry them."""

from __future__ import annotations

import http.server
import sys
import threading
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
pytest.importorskip("requests")
import fetch_page  # noqa: E402

SECRET = "beta-secret-123"


class _Recorder(http.server.BaseHTTPRequestHandler):
    seen: list = []
    redirect_to: dict = {}

    def do_GET(self):  # noqa: N802
        type(self).seen.append((self.server.server_port, self.path, self.headers.get("X-Audit-Key")))
        target = type(self).redirect_to.get((self.server.server_port, self.path))
        if target:
            self.send_response(302)
            self.send_header("Location", target)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        body = b"<html><body><h1>ok</h1></body></html>"
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


@pytest.fixture()
def servers(monkeypatch):
    _Recorder.seen = []
    _Recorder.redirect_to = {}
    started = []
    for _ in range(2):
        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Recorder)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        started.append(httpd)
    ports = [h.server_port for h in started]
    monkeypatch.setenv("CLAUDE_SEO_LOCAL_TARGETS", ",".join(f"127.0.0.1:{p}" for p in ports))
    yield ports
    for httpd in started:
        httpd.shutdown()
        httpd.server_close()


def test_header_is_sent_to_the_audited_origin_and_same_origin_redirects(servers):
    a, _b = servers
    _Recorder.redirect_to[(a, "/")] = f"http://127.0.0.1:{a}/home"
    result = fetch_page.fetch_page(f"http://127.0.0.1:{a}/", extra_headers={"X-Audit-Key": SECRET})
    assert result["error"] is None and result["status_code"] == 200
    assert _Recorder.seen == [(a, "/", SECRET), (a, "/home", SECRET)]


def test_header_is_dropped_when_a_redirect_leaves_the_origin(servers):
    a, b = servers
    _Recorder.redirect_to[(a, "/")] = f"http://127.0.0.1:{b}/landing"
    _Recorder.redirect_to[(b, "/landing")] = f"http://127.0.0.1:{a}/back"
    result = fetch_page.fetch_page(f"http://127.0.0.1:{a}/", extra_headers={"X-Audit-Key": SECRET})
    assert result["status_code"] == 200
    assert _Recorder.seen[0] == (a, "/", SECRET)
    assert all(key is None for _port, _path, key in _Recorder.seen[1:])


def test_parse_refuses_unsafe_headers():
    assert fetch_page.parse_extra_headers(["X-Audit-Key: abc", "", "Cookie: preview=1"]) == {
        "X-Audit-Key": "abc", "Cookie": "preview=1"}
    for bad in ["NoColon", "Host: evil.example", "Bad Name: x", "Transfer-Encoding: chunked"]:
        with pytest.raises(ValueError):
            fetch_page.parse_extra_headers([bad])
    with pytest.raises(ValueError):
        fetch_page.parse_extra_headers(["X-A: one\rX-B: two"])


def test_env_variable_and_flags_are_combined(monkeypatch):
    monkeypatch.setenv(fetch_page.EXTRA_HEADERS_ENV, "X-Audit-Key: from-env\nAuthorization: Basic dXNlcjpwYXNz")
    headers = fetch_page.load_extra_headers(["X-Extra: flag"])
    assert headers == {"X-Audit-Key": "from-env", "Authorization": "Basic dXNlcjpwYXNz", "X-Extra": "flag"}
