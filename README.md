# khalaf-alshammari-performance-testing
Automated performance testing project using k6, Git version control, and GitHub Actions for CI integration

## Login performance testing
Khalaf Alshammari | Day 4 · Deliverable 2 · Slide 232

From the repository root with Python 3.9+ and Grafana k6 on PATH, run:

    python run.py

On Windows use py run.py. On Linux use python3 run.py if needed.
The runner generates 50 synthetic accounts, starts a disposable local simulator, runs k6 and stops the server. No bank or production system is contacted. Exit code zero means all thresholds passed.

- performance/k6/scripts contains the test plan.
- performance/k6/data generates ignored users.json on each run.
- config/local.json defines port, concurrency and iteration count.
- .github/workflows contains CI definitions when the CI branch is integrated.

The default 15 virtual users share 50 iterations with 300–600 ms think time. Each login must return 200 and the correct authenticated identity. Targets are p95 below 2,500 ms, less than 1% HTTP failures and over 20 requests per second. This short fixture run checks the pipeline only. Local timing depends on hardware.

Inspect history with git log --oneline --all --graph. Never commit local data, reports or secrets.
