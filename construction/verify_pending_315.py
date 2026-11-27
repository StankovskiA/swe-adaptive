#!/usr/bin/env python3
"""Verify the pending manual instances at Python 3.15.

For each instance: clone the repository at the recorded commit, build and run the
baseline, then build a 3.15 target (legacy 3.13 Dockerfile with the base image
replaced). Records one verdict per instance in construction/verify_pending_results.json.

Requires a running Docker daemon and network access.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PENDING = ROOT / "tasks" / "pending-3.15"
WORK = ROOT / "construction" / "verify_pending_work"
LOGS = ROOT / "construction" / "verify_pending_logs"
RESULTS = ROOT / "construction" / "verify_pending_results.json"

INSTANCES = [
    ("blue-oil_blueoil", "https://github.com/blue-oil/blueoil", "0c9160b524b17482d59ae48a0c11384f1d26dccc"),
    ("dstl_YAWNING-TITAN", "https://github.com/dstl/YAWNING-TITAN", "db25f45309dd37f61c157283fa459151a2afa465"),
    ("iterative_mlem", "https://github.com/iterative/mlem", "9aa89423f6f0f38dba50c3dc04fc7674738f1260"),
    ("multimeric_PandasSchema", "https://github.com/multimeric/PandasSchema", "a38895ccd5b4e6d5c0279ca20389387128cdca4d"),
    ("python-consul_python-consul", "https://github.com/python-consul/python-consul", "a91daae20c72625e764c10b5a98010df6b442238"),
    ("snok_drf-openapi-tester", "https://github.com/snok/drf-openapi-tester", "8cc933c54620142ef3fadae003d7adba5645fc1e"),
    ("socialpoint-labs_sqlbucket", "https://github.com/socialpoint-labs/sqlbucket", "72aa1d8eb627d8822e629aeed531367b5ae41ca0"),
]


def run(cmd, cwd=None, timeout=2400):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
        return p.returncode, (p.stdout or "") + (p.stderr or ""), time.time() - t0
    except subprocess.TimeoutExpired:
        return 124, f"TIMEOUT after {timeout}s", time.time() - t0


def main() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    results = {}
    if RESULTS.exists():
        results = json.loads(RESULTS.read_text(encoding="utf-8"))

    for name, url, sha in INSTANCES:
        log_path = LOGS / f"{name}.log"
        log = open(log_path, "w", encoding="utf-8")
        def say(msg: str) -> None:
            log.write(msg + "\n"); log.flush()

        say(f"== {name} {url} {sha}")
        repo = WORK / name
        if not repo.exists():
            code, out, secs = run(["git", "clone", "--quiet", url, str(repo)], timeout=1800)
            say(f"clone rc={code} {secs:.0f}s")
            if code != 0:
                results[name] = {"status": "clone_failed", "rc": code, "log": str(log_path)}
                RESULTS.write_text(json.dumps(results, indent=1) + "\n", encoding="utf-8")
                log.close(); continue
        code, out, secs = run(["git", "checkout", "--quiet", sha], cwd=repo, timeout=300)
        say(f"checkout rc={code}")
        if code != 0:
            results[name] = {"status": "checkout_failed", "rc": code, "log": str(log_path)}
            RESULTS.write_text(json.dumps(results, indent=1) + "\n", encoding="utf-8")
            log.close(); continue
        (repo / ".dockerignore").write_text(".git\n", encoding="utf-8")

        task = PENDING / name
        code, out, secs = run(["docker", "build", "-q", "-f", str(task / "Dockerfile.baseline"),
                               "-t", f"v2verify/{name}:base", "."], cwd=repo)
        say(f"baseline build rc={code} {secs:.0f}s")
        baseline_build = code == 0
        baseline_run = None
        if baseline_build:
            code, out, secs = run(["docker", "run", "--rm", f"v2verify/{name}:base"])
            say(f"baseline run rc={code} {secs:.0f}s")
            baseline_run = code == 0

        legacy = (task / "Dockerfile.legacy-3.13").read_text(encoding="utf-8")
        target_text = legacy.replace("python:3.13", "python:3.15")
        target = repo / "Dockerfile.verify315"
        target.write_text(target_text, encoding="utf-8")
        code, out, secs = run(["docker", "build", "-q", "-f", str(target),
                               "-t", f"v2verify/{name}:target", "."], cwd=repo)
        say(f"target 3.15 build rc={code} {secs:.0f}s")
        target_fails = code != 0

        if not target_fails:
            verdict = "passes_315"
        elif baseline_run:
            verdict = "migration"
        else:
            verdict = "baseline_fails"
        results[name] = {"status": verdict, "baseline_build": baseline_build,
                         "baseline_run": baseline_run, "target_build_failed": target_fails,
                         "log": str(log_path)}
        RESULTS.write_text(json.dumps(results, indent=1) + "\n", encoding="utf-8")
        say(f"VERDICT {verdict}")
        log.close()
        print(name, verdict, flush=True)

    print("done", json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
