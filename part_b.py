# Student B - Integration
# r(t) = 100 + 80 sin(pi t / 12) requests per second, t in hours (0 to 24)
import math
import random


def r(t):                       # request rate
    return 100 + 80*math.sin(math.pi*t/12)


def p(t):                       # our price: dollars per million requests
    return 2 + 0.05*t


def exact_integral(start, end):     # antiderivative of r: 100t - (960/pi) cos(pi t/12)
    F = lambda t: 100*t - (960/math.pi)*math.cos(math.pi*t/12)
    return F(end) - F(start)


def left_sum(f, start, end, n):
    h = (end - start) / n
    total = 0
    for i in range(n):
        total += f(start + i*h)
    return total * h


def right_sum(f, start, end, n):
    h = (end - start) / n
    total = 0
    for i in range(1, n+1):
        total += f(start + i*h)
    return total * h


def cost_rate(t):
    return p(t) * r(t)


exact_cost = (4800 + 1440 - 1152/math.pi) * 3600 / 1e6     # integration by parts


def fake_requests():
    # fake server log: how many requests came in each minute of the day
    log = []
    for minute in range(1440):
        t = minute / 60
        count = round(r(t) * 60 + random.gauss(0, 60))
        log.append(count)
    return log


if __name__ == "__main__":
    import time

    # 1) Total requests in one day (multiply by 3600 because t is in hours)
    print("Exact total requests:", exact_integral(0, 24) * 3600)
    for n in [24, 96, 1440]:
        print("n =", n, " left =", left_sum(r, 0, 24, n)*3600, " right =", right_sum(r, 0, 24, n)*3600)
    print("Average rate =", exact_integral(0, 24) / 24, "requests per second")

    # 2) Morning 0-6 h: error, gap and runtime as n grows
    exact_morning = exact_integral(0, 6)
    for n in [6, 60, 600, 6000, 60000]:
        t0 = time.time()
        L = left_sum(r, 0, 6, n)
        R = right_sum(r, 0, 6, n)
        ms = (time.time() - t0) * 1000
        print("n =", n, " error =", round(exact_morning - L, 6), " gap R-L =", round(R - L, 6), " time =", round(ms, 2), "ms")

    # 3) Daily cost = integral of p(t) * r(t)
    print("Exact cost: $", round(exact_cost, 4))
    for n in [24, 1440]:
        L = left_sum(cost_rate, 0, 24, n) * 3600 / 1e6
        R = right_sum(cost_rate, 0, 24, n) * 3600 / 1e6
        print("n =", n, " left = $", round(L, 4), " right = $", round(R, 4))

    # 4) Fake server log: add up the requests of every minute
    random.seed(1)
    log = fake_requests()
    print("Total from fake log:", sum(log), "  exact:", round(exact_integral(0, 24) * 3600))
