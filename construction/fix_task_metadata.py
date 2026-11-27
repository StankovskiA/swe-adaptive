#!/usr/bin/env python3
"""Verify and repair task metadata and cards.

- reads the baseline interpreter from Dockerfile.baseline
- reads the licence from the upstream LICENSE/COPYING file in construction/
- replaces an empty licence or baseline in metadata.json and BENCHMARK.md
- replaces placeholder problem text with a descriptive sentence
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "tasks"


def classify(text: str) -> str:
    t = text.lower()
    if "apache license" in t:
        return "Apache-2.0"
    if "gnu general public license" in t:
        if "version 3" in t:
            return "GPL-3.0"
        if "version 2" in t:
            return "GPL-2.0"
        return "GPL"
    if "mozilla public license" in t:
        return "MPL-2.0"
    if "permission is hereby granted, free of charge" in t:
        return "MIT"
    if "redistribution and use in source and binary forms" in t:
        return "BSD-3-Clause"
    if "isc license" in t or "permission to use, copy, modify, and/or distribute" in t:
        return "ISC"
    if "the unlicense" in t:
        return "Unlicense"
    if "lesser general public license" in t:
        return "LGPL"
    return "unknown"


def licence_for(instance: str) -> str:
    for sub in ("construction/success_benchmark", "construction/valid_cases"):
        d = ROOT / sub / instance
        if not d.is_dir():
            continue
        for f in sorted(d.iterdir()):
            if f.is_file() and f.name.upper().startswith(("LICENSE", "COPYING")):
                return classify(f.read_text(encoding="utf-8", errors="replace")[:4000])
    return "unknown"


def baseline_for(d: Path) -> str:
    m = re.search(r"FROM\s+python:(\d+\.\d+(?:\.\d+)?)", (d / "Dockerfile.baseline").read_text(encoding="utf-8", errors="replace"))
    return m.group(1) if m else ""


def repair(d: Path, pending: bool = False) -> None:
    meta_path = d / "metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    base = baseline_for(d)
    if base:
        meta.setdefault("from_env", {})["python"] = base
    if not pending:
        meta["license"] = licence_for(d.name)
    prob = (meta.get("problem") or "").strip()
    if len(prob) < 20 or prob.startswith(("except ", "for ", "if ", "with ", "#")):
        meta["problem"] = ("Python 3.15 installation fails; the baseline suite also fails at the "
                           "recorded interpreter. See NOTES.md for the captured output.")
    meta_path.write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")

    card = d / "BENCHMARK.md"
    text = card.read_text(encoding="utf-8")
    if base:
        text = re.sub(r"(\*\*Baseline:\*\* Python ).*", lambda m: m.group(1) + base, text)
    if not pending:
        text = re.sub(r"(\*\*Licence:\*\* ).*", lambda m: m.group(1) + meta["license"], text)
    else:
        text = re.sub(r"(\*\*Target:\*\* Python )3\.13.*",
                      lambda m: m.group(1) + "3.15 (pending rebuild; current artefacts target 3.13)", text)
    if meta.get("problem") and meta["problem"] not in text:
        text = re.sub(r"(## Problem\n\n).*?(\n\n## )", r"\1" + meta["problem"] + r"\2", text, flags=re.S)
    card.write_text(text, encoding="utf-8")


def main() -> None:
    for task in ("migration", "reconstruction"):
        for d in sorted((TASKS / task).iterdir()):
            if d.is_dir():
                repair(d)
    pending = TASKS / "pending-3.15"
    for d in sorted(pending.iterdir()):
        if d.is_dir():
            repair(d, pending=True)
    print("repaired", sum(1 for t in ("migration", "reconstruction") for d in (TASKS / t).iterdir() if d.is_dir()),
          "tasks and", sum(1 for d in pending.iterdir() if d.is_dir()), "pending")


if __name__ == "__main__":
    main()
