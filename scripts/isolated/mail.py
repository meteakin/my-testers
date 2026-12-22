"""Stands in for the e-mail provider: accepts Resend API calls on 127.0.0.1:4010 and
appends each message to a text file. Nothing is ever sent.
Usage: python3 scripts/isolated/mail.py <inbox.txt>"""
import html, json, os, re, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

INBOX, LOCK, COUNT = sys.argv[1], threading.Lock(), [0]


def as_text(markup):
    markup = re.sub(r"(?is)<(style|head|script).*?</\1>", " ", markup or "")
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", markup))).strip()


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("content-length", 0))) or b"{}")
        except ValueError:
            data = {}
        with LOCK:
            for m in data if isinstance(data, list) else [data]:
                COUNT[0] += 1
                to = m.get("to")
                with open(INBOX, "a", encoding="utf-8") as f:
                    f.write(f"--- mail {COUNT[0]} at {time.strftime('%H:%M:%S')}\nTo: {', '.join(to) if isinstance(to, list) else to}\n"
                            f"Subject: {m.get('subject')}\n{(m.get('text') or as_text(m.get('html')))[:3000]}\n\n")
            body = json.dumps({"id": f"test-{COUNT[0]}"}).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


os.makedirs(os.path.dirname(INBOX) or ".", exist_ok=True)
open(INBOX, "a").close()
ThreadingHTTPServer(("127.0.0.1", 4010), Handler).serve_forever()
