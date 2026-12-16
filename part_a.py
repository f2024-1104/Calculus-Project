# Student A - Derivatives
# T(n) = 200/n + 0.5n + 10   (response time in ms, n = batch size)
import math

a, b, c = 200, 0.5, 10


def T(n):                       # response time
    return a/n + b*n + c


def dT(n):                      # exact derivative
    return -a/n**2 + b


def d2T(n):                     # exact second derivative
    return 2*a/n**3


def best_n():                   # T'(n) = 0  ->  n = sqrt(a/b)
    return math.sqrt(a/b)


def forward(n, h):              # [T(n+h) - T(n)] / h
    return (T(n+h) - T(n)) / h


def central(n, h):              # [T(n+h) - T(n-h)] / 2h
    return (T(n+h) - T(n-h)) / (2*h)


def gradient_descent(start, lr):
    n = start
    path = [n]
    for step in range(1000):
        new_n = n - lr * dT(n)
        path.append(new_n)
        if abs(new_n - n) < 1e-6:
            return new_n, step + 1, path
        n = new_n
    return n, "did not converge", path


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    # 1) Analytic answer
    print("n* =", best_n())
    print("T(n*) =", T(best_n()), "ms")
    print("T''(n*) =", d2T(best_n()), "> 0 so it is a minimum")

    # 2) Numerical derivative at n = 10
    hs, f_err, c_err = [], [], []
    for k in range(13):
        h = 10**(-k)
        hs.append(h)
        f_err.append(abs(forward(10, h) - dT(10)))
        c_err.append(abs(central(10, h) - dT(10)))
        print("h =", h, " forward error =", f_err[-1], " central error =", c_err[-1])

    plt.loglog(hs, f_err, "o-", label="forward")
    plt.loglog(hs, c_err, "s-", label="central")
    plt.xlabel("h")
    plt.ylabel("error")
    plt.title("Error vs h")
    plt.legend()
    plt.savefig("error_vs_h.png")
    plt.close()

    # 3) Gradient descent
    for start in [5, 60]:
        for lr in [1, 20, 45]:
            result, steps, path = gradient_descent(start, lr)
            print("start =", start, " lr =", lr, " ->  n =", round(result, 4), " steps:", steps)
