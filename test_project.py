# Unit tests: numerical answers vs exact answers.  Run:  pytest test_project.py
from part_a import T, dT, central, gradient_descent
from part_b import r, left_sum, right_sum, exact_integral

# Student A tests
def test_minimum():
    assert dT(20) == 0 and T(20) == 30

def test_central_difference():
    assert abs(central(10, 0.001) - dT(10)) < 1e-6

def test_gradient_descent():
    n, steps, path = gradient_descent(60, 20)
    assert abs(n - 20) < 0.001

# Student B tests
def test_full_day():
    assert abs(left_sum(r, 0, 24, 96) - exact_integral(0, 24)) < 1e-6

def test_morning_bracket():
    exact = exact_integral(0, 6)
    assert left_sum(r, 0, 6, 100) < exact < right_sum(r, 0, 6, 100)

def test_right_sum_converges():
    exact = exact_integral(0, 6)
    assert abs(right_sum(r, 0, 6, 10000) - exact) < 0.05
