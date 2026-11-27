#!/usr/bin/env python3
"""Supervisor for the SWE-Adaptive reproduction audit.

Starts the reconstruction audit, checks every 15 minutes, and restarts it if it
dies. Restarts are resumable: completed `ok` tasks are skipped by the checker.

Stop with:  New-Item construction/STOP_SUPERVISOR
Logs:       construction/supervisor.log
            construction/reconstruction_run.log
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "construction" / "supervisor.log"
CHILD_LOG = ROOT / "construction" / "reconstruction_run.log"
STOP = ROOT / "construction" / "STOP_SUPERVISOR"
REPORT = ROOT / "construction" / "reproduction_report_reconstruction.json"
INTERVAL = 900          # 15 minutes
MAX_RESTARTS = 3        # per hour
MIN_FREE_GB = 5.0
HARD_FREE_GB = 2.5


def log(msg: str) -> None:
    line = f"{datetime.now(timezone.utc).isoformat(timespec='seconds')} {msg}"
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def free_gb() -> float:
    return shutil.disk_usage(ROOT).free / 1e9


def report_counts() -> str:
    try:
        rows = json.loads(REPORT.read_text(encoding="utf-8"))
    except Exception:
        return "report=unreadable"
    ok = sum(1 for r in rows if r.get("status") == "ok")
    bad = sum(1 for r in rows if r.get("status") != "ok")
    return f"ok={ok} other={bad} total={len(rows)}"


def prune() -> None:
    log("pruning docker builder/image cache")
    subprocess.run(["docker", "builder", "prune", "-f"], capture_output=True)
    subprocess.run(["docker", "image", "prune", "-f"], capture_output=True)


def start_child():
    cmd = [sys.executable, "construction/check_reproduction.py", "--mode", "build",
           "--task", "reconstruction", "--report", str(REPORT), "--workers", "2"]
    out = CHILD_LOG.open("a", encoding="utf-8")
    out.write(f"\n=== restart {datetime.now(timezone.utc).isoformat()} ===\n")
    out.flush()
    return subprocess.Popen(cmd, cwd=ROOT, stdout=out, stderr=subprocess.STDOUT)


def main() -> None:
    log(f"supervisor start interval={INTERVAL}s workers=2")
    if STOP.exists():
        STOP.unlink()
    restarts: list[float] = []
    while True:
        if STOP.exists():
            log("stop file found; exiting")
            return
        if free_gb() < MIN_FREE_GB:
            prune()
        if free_gb() < HARD_FREE_GB:
            log(f"CRITICAL free={free_gb():.1f}GB; exiting")
            return
        try:
            child = start_child()
        except Exception as exc:  # noqa: BLE001
            log(f"failed to start child: {exc}")
            time.sleep(INTERVAL)
            continue
        log(f"child started pid={child.pid} free={free_gb():.1f}GB")
        while child.poll() is None:
            time.sleep(60)
            if STOP.exists():
                child.terminate()
                log("stop file found; terminated child")
                return
            if free_gb() < MIN_FREE_GB:
                log(f"low disk free={free_gb():.1f}GB while child runs")
                prune()
        rc = child.returncode
        log(f"child exited rc={rc} {report_counts()} free={free_gb():.1f}GB")
        if rc == 0:
            log("audit completed; exiting")
            return
        now = time.time()
        restarts = [t for t in restarts if now - t < 3600]
        restarts.append(now)
        if len(restarts) > MAX_RESTARTS:
            log(f"too many restarts ({len(restarts)} in an hour); exiting")
            return
        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()
