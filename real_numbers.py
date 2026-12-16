# Extra: measure REAL a, b, c on my own computer and compare with sir's (200, 0.5, 10)
import math, time, random, sqlite3, threading, urllib.request
from http.server import HTTPServer, BaseHTTPRequestHandler

def ms(start):
    return (time.time() - start) * 1000

# a = cost paid once per batch: internet round trip + saving the batch to a database
try:
    start = time.time()
    urllib.request.urlopen("https://www.google.com/generate_204", timeout=5)
    internet = ms(start)
except Exception:
    internet = 0
    print("No internet, so the internet part of a is 0")

db = sqlite3.connect("test.db")
db.execute("CREATE TABLE IF NOT EXISTS req (body TEXT)")
start = time.time()
for i in range(20):
    db.execute("INSERT INTO req VALUES ('hello')")
    db.commit()                      # one save = one batch
save = ms(start) / 20
a = internet + save

# b = waiting time per request: requests arrive 100 per second, wait for batch of 10 to fill
n = 10
waits = []
for batch in range(5):
    arrivals = []
    for i in range(n):
        time.sleep(random.expovariate(100))   # wait for next request to arrive
        arrivals.append(time.time())
    full = time.time()
    for t in arrivals:
        waits.append((full - t) * 1000)
b = (sum(waits) / len(waits)) / n

# c = delay every request pays: one real web request to a small server on my laptop
class Hello(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *args):
        pass

server = HTTPServer(("127.0.0.1", 8000), Hello)
threading.Thread(target=server.serve_forever, daemon=True).start()
start = time.time()
for i in range(50):
    urllib.request.urlopen("http://127.0.0.1:8000")
c = ms(start) / 50
server.shutdown()

print("Real  a =", round(a, 2), "ms   b =", round(b, 3), "ms   c =", round(c, 2), "ms")
print("Real  best n =", round(math.sqrt(a / b), 2))
print("Sir's a = 200 ms   b = 0.5 ms   c = 10 ms   best n = 20")
