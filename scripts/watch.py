"""Serve one PROBE ledger on a private loopback URL."""
import base64
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import secrets
from hashlib import sha256
from html import escape
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parents[1] / "templates"
STAGES = ("Profile", "Rank", "Optimize", "Benchmark", "Evaluate")


# The five symbols from assets/probe.svg.
ICONS = (
    '<svg viewBox="90 26 44 44" aria-hidden="true"><path d="M99 62h27M102 55V45m10 10V33m10 22V40"/></svg>',
    '<svg viewBox="282 26 44 44" aria-hidden="true"> <path d="M290 38h28m-28 10h20m-20 10h12"/></svg>',
    '<svg viewBox="474 26 44 44" aria-hidden="true"> <path d="M486 39l-10 9 10 9m20-18 10 9-10 9m-6-23-8 28"/></svg>',
    '<svg viewBox="666 26 44 44" aria-hidden="true"> <circle cx="688" cy="50" r="14"/> <path d="M684 30h8m-4 0v6m10 4 4-4m-14 14 6-7"/></svg>',
    '<svg viewBox="858 26 44 44" aria-hidden="true"> <circle cx="880" cy="48" r="16"/> <path d="M872 48l6 6 10-12"/></svg>',
)


def dashboard(repo, updated, version):
    def build(notes, rows):
        active = [r.id for r in rows if r.status == "Active"]
        current = notes.get("Stage", "")
        if current not in STAGES + ("Paused", "Complete"):
            current = "Stage unrecorded"
        buttons, articles = [], []
        for stage, icon in zip(STAGES, ICONS):
            marker = ' aria-current="step"' if stage == current else ""
            buttons.append(f'<li{marker}><button type="button" class="stage" id="s-{stage}" '
                           f'aria-controls="review" aria-expanded="false">{icon}'
                           f'<span><b>{stage[0]}</b>{stage[1:]}</span></button></li>')
            note = escape(notes.get(stage) or "No summary recorded for this stage.")
            articles.append(f'<article hidden data-stage="s-{stage}"><h2>{stage}</h2><p>{note}</p></article>')
        subtitle = notes.get("Campaign", "")
        activity = escape(notes.get("Activity", ""))
        status = escape(" · ".join([current] + active))
        html = (f'<div class="watch-info"><span>{escape(subtitle)}</span>'
                f'<time id="stamp" data-version="{version}">Last updated {updated}</time></div>'
                '<p role="status" id="warning"></p>'
                f'<ol class="phase" aria-label="PROBE workflow">{"".join(buttons)}</ol>'
                f'<p class="summary" role="status"><strong>{status}</strong> {activity}</p>'
                '<section id="review" hidden aria-label="Stage review">'
                f'<button id="close-review">Close</button>{"".join(articles)}</section>')
        js = (TEMPLATES / "watch.js").read_text(encoding="utf-8")
        digest = base64.b64encode(sha256(js.encode()).digest()).decode()
        follow = ('<label class="follow"><input id="follow" type="checkbox" role="switch" checked>'
                  'Follow active test</label>')
        return repo, dict(mode="watch", policy=f"connect-src 'self'; script-src 'sha256-{digest}'",
                          workflow=html, watch_css=(TEMPLATES / "watch.css").read_text(encoding="utf-8"),
                          script=f'<script>{js}</script>', follow=follow)
    return build


def serve(log, render):
    route = "/" + secrets.token_urlsafe(24)

    class Viewer(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass  # Keep the private URL out of request logs.

        def do_GET(self):
            if self.path != route or self.headers.get("Host") != address:
                self.send_error(404)
                return
            try:
                if log.is_symlink() or not log.is_file():
                    raise ValueError("Watch a regular Markdown file.")
                stat = log.stat()
                version = f'"{stat.st_mtime_ns}-{stat.st_size}-{stat.st_ino}"'
                if self.headers.get("If-None-Match") == version:
                    self.send_response(304)
                    self.end_headers()
                    return
                updated = datetime.fromtimestamp(stat.st_mtime).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
                page = render(log.read_text(encoding="utf-8"), viewer=dashboard(
                    log.parent.name, updated, version.strip('"'))).encode()
            except (ValueError, OSError) as error:
                self.send_error(503, "Waiting for a readable ledger", str(error))
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("ETag", version)
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)

    with ThreadingHTTPServer(("127.0.0.1", 0), Viewer) as server:
        address = "%s:%d" % server.server_address
        print(f"http://{address}{route}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
