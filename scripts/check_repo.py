#!/usr/bin/env python3
"""Repository checks: fail loudly when the data or the documentation drifts."""
import csv, hashlib, json, os, re, sys

FAILS = []
def check(name, condition, detail=""):
    if condition:
        print(f"ok   {name}")
    else:
        FAILS.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")

def rows(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(f))

def header(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return next(csv.reader(f))


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def p(*a): return os.path.join(ROOT, *a)

teen = rows(p("Data", "Teen_Mental_Health_Dataset.csv"))
check("1,200 records", len(teen) == 1200, str(len(teen)))
check("13 fields", len(teen[0]) == 13, str(len(teen[0])))
check("no missing cells", all(v != "" for r in teen for v in r.values()))
platforms = {}
for r in teen:
    platforms[r["platform_usage"]] = platforms.get(r["platform_usage"], 0) + 1
check("platform counts 411/398/391", platforms == {"Instagram": 411, "TikTok": 398, "Both": 391}, str(platforms))
mean = sum(float(r["daily_social_media_hours"]) for r in teen) / len(teen)
check("average daily use 4.54h", round(mean, 2) == 4.54, str(round(mean, 2)))
for doc in ("docs/DATA_SOURCE.md", "docs/DATA_QUALITY_CHECKS.md", "docs/RUNBOOK.md", "docs/ARCHITECTURE.svg"):
    check(f"doc {doc}", os.path.exists(p(doc)))
sys.exit(1 if FAILS else 0)
