# Makes all the graphs for the report.  Run:  python make_graphs.py
import math
import random
import time
import matplotlib.pyplot as plt

from part_a import T, dT, forward, central, gradient_descent
from part_b import r, p, left_sum, right_sum, exact_integral, fake_requests

# 1) Response time curve (left) and error vs h (right)
ns = [k / 2 for k in range(2, 201)]
fig, (curve, errors) = plt.subplots(1, 2, figsize=(10, 3.4))
curve.plot(ns, [T(n) for n in ns], label="T(n) = 200/n + 0.5n + 10")
curve.plot(20, 30, "ro", label="best: n = 20, T = 30 ms")
curve.set_ylim(0, 120)
curve.set_xlabel("batch size n")
curve.set_ylabel("response time (ms)")
curve.set_title("Response time vs batch size")
curve.legend(fontsize=8)
curve.grid(alpha=0.3)

hs, f_err, c_err = [], [], []
for k in range(13):
    h = 10**(-k)
    hs.append(h)
    f_err.append(abs(forward(10, h) - dT(10)))
    c_err.append(abs(central(10, h) - dT(10)))
errors.loglog(hs, f_err, "o-", label="forward")
errors.loglog(hs, c_err, "s-", label="central")
errors.invert_xaxis()
errors.set_xlabel("step size h (smaller to the right)")
errors.set_ylabel("error")
errors.set_title("Slope error at n = 10")
errors.legend(fontsize=8)
errors.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("graph1_best_n_and_error.png", dpi=150)
plt.close()

# 3) Gradient descent paths: one picture for each start
fig, plots = plt.subplots(1, 2, figsize=(10, 3.2))
for i in range(2):
    start = [5, 60][i]
    for lr in [1, 20, 45]:
        n, steps, path = gradient_descent(start, lr)
        plots[i].plot(path[:60], label="lr = " + str(lr))
    plots[i].axhline(20, color="black", linestyle="--", label="n* = 20")
    plots[i].set_ylim(0, 360)
    plots[i].set_xlabel("step")
    plots[i].set_ylabel("batch size n")
    plots[i].set_title("Gradient descent from n = " + str(start))
    plots[i].legend(fontsize=8)
    plots[i].grid(alpha=0.3)
plt.tight_layout()
plt.savefig("graph3_gradient_descent.png", dpi=150)
plt.close()

# 4) Riemann sums: error, gap and runtime vs number of rectangles (morning 0-6 h)
exact = exact_integral(0, 6)
counts = [6, 60, 600, 6000, 60000]
errors, gaps, times = [], [], []
for n in counts:
    start = time.time()
    L = left_sum(r, 0, 6, n)
    R = right_sum(r, 0, 6, n)
    times.append((time.time() - start) * 1000)
    errors.append(exact - L)
    gaps.append(R - L)
fig, (left_plot, right_plot) = plt.subplots(1, 2, figsize=(10, 3.2))
left_plot.loglog(counts, errors, "o-", label="error of left sum")
left_plot.loglog(counts, gaps, "s--", label="gap (right - left)")
left_plot.set_xlabel("number of rectangles n")
left_plot.set_ylabel("(requests/s) x hours")
left_plot.set_title("Accuracy vs n")
left_plot.legend(fontsize=8)
left_plot.grid(alpha=0.3)
right_plot.loglog(counts, times, "o-", color="red")
right_plot.set_xlabel("number of rectangles n")
right_plot.set_ylabel("time (ms)")
right_plot.set_title("Runtime vs n")
right_plot.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("graph4_riemann.png", dpi=150)
plt.close()

# 5) Traffic and price over the day
ts = [i / 10 for i in range(241)]
fig, traffic = plt.subplots()
traffic.fill_between(ts, [r(t) for t in ts], alpha=0.3, label="area = total requests")
traffic.plot(ts, [r(t) for t in ts], label="r(t) requests per second")
traffic.set_xlabel("hours")
traffic.set_ylabel("requests per second")
price = traffic.twinx()
price.plot(ts, [p(t) for t in ts], "r--", label="p(t) price")
price.set_ylabel("dollars per million requests", color="red")
traffic.set_title("Traffic r(t) and price p(t)")
fig.legend(loc="lower center", ncol=3)
fig.subplots_adjust(bottom=0.22)
plt.savefig("graph5_traffic_price.png", dpi=150)
plt.close()

# 6) Fake request log from the server
random.seed(1)
log = fake_requests()
plt.plot([m / 60 for m in range(1440)], log, linewidth=0.7, label="fake log (requests per minute)")
plt.plot(ts, [r(t) * 60 for t in ts], "k", label="model r(t) x 60")
plt.xlabel("hours")
plt.ylabel("requests per minute")
plt.title("Fake server log vs model")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("graph6_fake_log.png", dpi=150)
plt.close()

# 7) The given model vs the real values we measured with real_numbers.py on our laptop
a_real, b_real, c_real = 578.86, 4.999, 2.8
plt.figure(figsize=(10, 3.2))
plt.plot(ns, [T(n) for n in ns], label="given model: 200/n + 0.5n + 10")
plt.plot(ns, [a_real / n + b_real * n + c_real for n in ns], label="real: 578.86/n + 5.0n + 2.8")
plt.plot(20, 30, "bo")
plt.plot(10.76, a_real / 10.76 + b_real * 10.76 + c_real, "o", color="orange")
plt.ylim(0, 400)
plt.xlabel("batch size n")
plt.ylabel("response time (ms)")
plt.title("Given model vs our real measurements")
plt.legend(fontsize=8)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("graph7_real_vs_sir.png", dpi=150)
plt.close()

print("Saved graph1 ... graph7")
