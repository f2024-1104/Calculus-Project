# Small web server for the project.
# Run:  python server.py    then open  http://localhost:8000
import json
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

import part_a
import part_b

FOLDER = os.path.dirname(os.path.abspath(__file__))


# Part A answers for batch size n and step h
def part_a_answer(n, h):
    curve = []
    for k in range(1, 101):
        curve.append([k, part_a.T(k)])
    return {
        "n": n,
        "T": part_a.T(n),
        "exact": part_a.dT(n),
        "forward": part_a.forward(n, h),
        "central": part_a.central(n, h),
        "curve": curve,
    }


# Gradient descent answer
def descent_answer(start, lr):
    n, steps, path = part_a.gradient_descent(start, lr)
    return {"n": n, "steps": steps, "path": path[:60]}


# Part B answers with n rectangles from hour 0 to hour `end`
def part_b_answer(n, end):
    h = end / n
    bars = []
    for i in range(n):
        bars.append([i * h, part_b.r(i * h)])
    curve = []
    for i in range(int(end * 10) + 1):
        curve.append([i / 10, part_b.r(i / 10)])
    return {
        "left": part_b.left_sum(part_b.r, 0, end, n) * 3600,
        "right": part_b.right_sum(part_b.r, 0, end, n) * 3600,
        "exact": part_b.exact_integral(0, end) * 3600,
        "cost": part_b.exact_cost,
        "bars": bars,
        "curve": curve,
    }


# Fake requests: how many requests came in each minute of one day
def fake_answer():
    log = part_b.fake_requests()
    return {"per_minute": log, "total": sum(log), "exact": part_b.exact_integral(0, 24) * 3600}


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        url = urlparse(self.path)           # e.g.  /api/part_a?n=20&h=0.1
        q = parse_qs(url.query)             # e.g.  {"n": ["20"], "h": ["0.1"]}

        if url.path == "/":
            file = open(os.path.join(FOLDER, "index.html"), encoding="utf-8")
            self.reply(file.read(), "text/html")
            file.close()
        elif url.path == "/api/part_a":
            n = float(q["n"][0])
            h = float(q["h"][0])
            self.reply(json.dumps(part_a_answer(n, h)))
        elif url.path == "/api/descent":
            start = float(q["start"][0])
            lr = float(q["lr"][0])
            self.reply(json.dumps(descent_answer(start, lr)))
        elif url.path == "/api/part_b":
            n = int(q["n"][0])
            end = float(q["end"][0])
            self.reply(json.dumps(part_b_answer(n, end)))
        elif url.path == "/api/fake_requests":
            self.reply(json.dumps(fake_answer()))

    def reply(self, text, kind="application/json"):
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(text.encode())

    def log_message(self, *args):           # don't print every request in the terminal
        pass


print("Open http://localhost:8000 in your browser.  Press Ctrl+C to stop.")
server = HTTPServer(("127.0.0.1", 8000), Handler)
server.serve_forever()
