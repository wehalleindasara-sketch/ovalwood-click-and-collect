"""Measure my live app: average, p95 and errors for each page.

Run:  python tools\\measure_live.py https://wehalleindasara.pythonanywhere.com
It places 30 test orders with a made-up email at Park Road.
"""
import csv
import math
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta

TIMES = 30  # requests for each page


def ask(url, form=None):
    """Send one request. Give back the status code and the time in milliseconds."""
    body = urllib.parse.urlencode(form).encode() if form else None
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(url, body, timeout=60) as reply:
            reply.read()
            status = reply.status
    except urllib.error.HTTPError as problem:
        status = problem.code
    except OSError:
        status = 0  # no answer
    return status, (time.perf_counter() - start) * 1000


def p95(values):
    """95 of 100 requests were at least this fast."""
    return sorted(values)[math.ceil(0.95 * len(values)) - 1]


def main():
    if len(sys.argv) < 2:
        sys.exit("Give the address of the live app.")
    site = sys.argv[1].rstrip("/")
    order = {"shop": "park", "email": "test@example.org", "time": "12:00", "milk": "1",
             "date": (date.today() + timedelta(days=30)).isoformat()}
    pages = [("/", None), ("/order", order), ("/ready/1", None), ("/pack/park", None)]
    started = datetime.now()
    rows = []
    for _ in range(TIMES):
        for page, form in pages:
            status, took = ask(site + page, form)
            rows.append([datetime.now().isoformat(sep=" ", timespec="seconds"), page, status, round(took)])
            time.sleep(0.2)
    name = f"live_measurements_{started:%Y-%m-%d_%H%M}.csv"
    with open(name, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows([["time", "page", "status", "milliseconds"], *rows])

    print(f"Measured {started:%d %B %Y, %H:%M} to {datetime.now():%H:%M}, {len(rows)} requests, one at a time\n")
    print("| Page | Requests | Average (ms) | p95 (ms) | Errors |\n|---|---:|---:|---:|---:|")
    for page, _ in pages:
        taken = [row[3] for row in rows if row[1] == page]
        errors = sum(1 for row in rows if row[1] == page and not 200 <= row[2] < 400)
        print(f"| `{page}` | {len(taken)} | {sum(taken) / len(taken):.0f} | {p95(taken)} | {errors} |")
    print(f"\nEvery request is saved in {name}")


main()
