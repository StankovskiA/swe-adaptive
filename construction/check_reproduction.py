#!/usr/bin/env python3
"""Check that every task in tasks/ is reproducible.

Static mode checks metadata, Dockerfiles and repository reachability.
Build mode clones each task at its commit, builds the baseline, runs it, and
builds the 3.15 target expecting a failure.

    python construction/check_reproduction.py --mode static
    python construction/check_reproduction.py --mode build --limit 10
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "tasks"
REPORT = ROOT / "construction" / "reproduction_report.json"


def task_dirs():
    for name in ("migration", "reconstruction"):
        for d in sorted((TASKS / name).iterdir()):
            if d.is_dir():
                yield name, d


def static_check(task: str, d: Path) -> dict:
    issues = []
    meta = {}
    try:
        meta = json.loads((d / "metadata.json").read_text(encoding="utf-8"))
    except Exception as exc:
        issues.append(f"metadata unreadable: {exc}")
    for f in ("Dockerfile.baseline", "Dockerfile.target", "BENCHMARK.md", "metadata.json"):
        if not (d / f).exists():
            issues.append(f"missing {f}")
    if meta.get("task") != task:
        issues.append("task mismatch")
    if not re.fullmatch(r"[0-9a-f]{40}", str(meta.get("commit", ""))):
        issues.append("bad commit")
    if not meta.get("repo_url"):
        issues.append("missing repo_url")
    base = tgt = ""
    if (d / "Dockerfile.baseline").exists():
        base = (d / "Dockerfile.baseline").read_text(encoding="utf-8", errors="replace")
    if (d / "Dockerfile.target").exists():
        tgt = (d / "Dockerfile.target").read_text(encoding="utf-8", errors="replace")
    if "python:3.15" not in tgt:
        issues.append("target not 3.15")
    if not re.search(r"(RUN\s+pytest|CMD\s+.*pytest|RUN\s+python\s+-m\s+pytest|CMD\s+\[\"pytest)", tgt, re.I):
        issues.append("target has no pytest step")
    return {"task": task, "instance": d.name, "issues": issues,
            "repo_url": meta.get("repo_url"), "commit": meta.get("commit")}


def reachable(url: str, timeout: int = 60) -> bool:
    if not url:
        return False
    try:
        p = subprocess.run(["git", "ls-remote", "--heads", url], capture_output=True,
                           text=True, timeout=timeout)
        return p.returncode == 0
    except Exception:
        return False


def build_check(task: str, d: Path, limit: int) -> dict:
    meta = json.loads((d / "metadata.json").read_text(encoding="utf-8"))
    tmp = Path(tempfile.mkdtemp(prefix="swe-repro-"))
    repo = tmp / "repo"
    log = []
    try:
        code = subprocess.run(["git", "-c", "core.longpaths=true", "clone", "--quiet",
                               meta["repo_url"], str(repo)], capture_output=True, text=True, timeout=1800)
        log.append(f"clone rc={code.returncode}")
        if code.returncode != 0:
            return {"task": task, "instance": d.name, "status": "clone_failed", "log": log}
        code = subprocess.run(["git", "-c", "core.longpaths=true", "checkout", "--quiet", meta["commit"]],
                              cwd=repo, capture_output=True, text=True, timeout=300)
        log.append(f"checkout rc={code.returncode}")
        if code.returncode != 0:
            return {"task": task, "instance": d.name, "status": "checkout_failed", "log": log}
        b = subprocess.run(["docker", "build", "-q", "-f", str(d / "Dockerfile.baseline"),
                            "-t", f"swe-repro/{d.name}:base", "."], cwd=repo,
                           capture_output=True, text=True, timeout=3600)
        log.append(f"baseline build rc={b.returncode}")
        if b.returncode != 0:
            return {"task": task, "instance": d.name, "status": "baseline_build_failed", "log": log}
        r = subprocess.run(["docker", "run", "--rm", f"swe-repro/{d.name}:base"],
                           capture_output=True, text=True, timeout=3600)
        log.append(f"baseline run rc={r.returncode}")
        if r.returncode != 0:
            return {"task": task, "instance": d.name, "status": "baseline_run_failed", "log": log}
        t = subprocess.run(["docker", "build", "-q", "-f", str(d / "Dockerfile.target"),
                            "-t", f"swe-repro/{d.name}:target", "."], cwd=repo,
                           capture_output=True, text=True, timeout=3600)
        log.append(f"target build rc={t.returncode}")
        status = "ok" if t.returncode != 0 else "target_passes"
        return {"task": task, "instance": d.name, "status": status, "log": log}
    finally:
        for tag in (f"swe-repro/{d.name}:base", f"swe-repro/{d.name}:target"):
            subprocess.run(["docker", "image", "rm", "-f", tag], capture_output=True)
        shutil.rmtree(tmp, ignore_errors=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["static", "build"], default="static")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    results = []
    items = list(task_dirs())
    if args.mode == "static":
        for task, d in items:
            row = static_check(task, d)
            row["reachable"] = reachable(row.get("repo_url") or "")
            results.append(row)
        bad = [r for r in results if r["issues"] or not r["reachable"]]
        print(f"static: {len(results)} tasks, {len(bad)} with issues")
        for r in bad[:20]:
            print(" ", r["instance"], r["issues"], "reachable" if r["reachable"] else "UNREACHABLE")
    else:
        selected = items[: args.limit] if args.limit else items
        for i, (task, d) in enumerate(selected, 1):
            row = build_check(task, d, args.limit)
            results.append(row)
            print(f"[{i}/{len(selected)}] {d.name} {row['status']}", flush=True)
    REPORT.write_text(json.dumps(results, indent=1) + "\n", encoding="utf-8")
    print("report:", REPORT)


if __name__ == "__main__":
    main()
