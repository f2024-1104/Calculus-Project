# Calculus Project 1 - Batch Size Tuning for a Web API

- Student A (Derivatives): Amina Faraz, f2024-1104
- Student B (Integration): Zoha Tanveer, f2024-0561

| File | Who | What it does |
|------|-----|--------------|
| part_a.py | Student A | best batch size n*, forward/central difference, error vs h graph, gradient descent |
| part_b.py | Student B | total requests, left/right Riemann sums, error and runtime, daily cost, fake request log |
| test_project.py | Both | 6 unit tests (3 per student) comparing numerical and exact answers |
| server.py | Both | small web server: sends the page and the results, and generates fake requests |
| index.html | Both | the frontend page with sliders and graphs |
| real_numbers.py | Both (extra) | measures real a, b, c on our own computer and compares with sir's values |

## How to run

    pip install -r requirements.txt
    python part_a.py
    python part_b.py
    pytest test_project.py
    python real_numbers.py

## Frontend

    python server.py

Then open http://localhost:8000 in the browser. Press Ctrl+C in the terminal to stop the server.
The graphs load Chart.js from the internet, so keep internet on.
