#!/usr/bin/env python3
"""Build the v2 task tree from the construction artefacts.

Creates tasks/migration and tasks/reconstruction for every instance that has a
Python 3.15 target Dockerfile, generates a BENCHMARK.md card and metadata.json,
and records the manual pre-automation instances as pending-3.15.

Read-only with respect to construction/ and instances/.
"""
from __future__ import annotations

import json
import re
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "tasks"

SPEC = re.compile(
    r"(ModuleNotFoundError|ImportError|SyntaxError|AttributeError|TypeError|ValueError"
    r"|RuntimeError|AssertionError|No module named|Could not build wheels"
    r"|No matching distribution|error: subprocess-exited-with-error|fatal error|error: command"
    r"|requires a different Python|ERROR: Package|ERROR: Failed building wheel"
    r"|metadata-generation-failed|No module named)",
    re.I,
)
BAD = re.compile(
    r"(^\d+\s+passed|\b0 failed\b|passed,|PASSES|^\*\*Python 3\.1[35] installation"
    r"|^\*\*Baseline|^\*\*Repository|^\*\*Language|^\*\*Test framework|^Result:|^---$)",
    re.I,
)
STDLIB = {
    "imp", "distutils", "cgi", "cgitb", "telnetlib", "crypt", "nntplib", "pipes",
    "sndhdr", "spwd", "sunau", "uu", "xdrlib", "asynchat", "asyncore", "smtpd",
    "binhex", "formatter", "parser", "symbol",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


def doc(instance: str) -> Path | None:
    for p in (
        ROOT / "construction/valid_cases" / instance / "NOTES.md",
        ROOT / "construction/success_benchmark" / instance / "BENCHMARK.md",
        ROOT / "instances" / instance / "BENCHMARK.md",
    ):
        if p.exists():
            return p
    return None


def clean(line: str) -> str:
    line = re.sub(r"^#\d+(?:\.\d+)?\s+(?:\d+\.\d+\s+)?", "", line)  # docker build prefix
    return re.sub(r"^[#>*\-\s`]+", "", line)[:180]


def problem(instance: str) -> str:
    p = doc(instance)
    if not p:
        return ""
    lines = [l.strip() for l in read(p).splitlines() if l.strip()]
    for i, line in enumerate(lines):
        if re.search(r"why 3\.1[35].*fail|python 3\.1[35].*fail", line, re.I):
            for candidate in lines[i + 1: i + 20]:
                if SPEC.search(candidate) and not BAD.search(candidate) and len(candidate) > 15:
                    return clean(candidate)
    for line in lines:
        if SPEC.search(line) and not BAD.search(line) and len(line) > 18:
            return clean(line)
    for line in lines[1:]:
        if not line.startswith("#") and len(line) > 50 and not BAD.search(line):
            return line[:180]
    return ""


def baseline(instance: str) -> str:
    for p in (
        ROOT / "construction/success_benchmark" / instance / "BENCHMARK.md",
        ROOT / "instances" / instance / "BENCHMARK.md",
    ):
        m = re.search(r"(?is)baseline.{0,400}?(\d+\s+passed[^\n]{0,60})", read(p))
        if m:
            return m.group(1).strip()
    return ""


def classify(text: str) -> str:
    t = text.lower()
    if "requires a different python" in t or "python_requires" in t:
        return "packaging_metadata"
    if "pkg_resources" in t or "setuptools" in t or "setup.py" in t or "distutils" in t:
        return "setuptools_legacy"
    if "could not build wheels" in t or "error: command" in t or "fatal error" in t or "python.h" in t:
        return "c_extension"
    if "no matching distribution" in t or "no wheel" in t or "not available for this python" in t:
        return "no_wheel"
    m = re.search(r"no module named '([^']+)'", text, re.I)
    if m and m.group(1).split(".")[0] in STDLIB:
        return "stdlib_removed"
    if "attributeerror" in t or "cannot import name" in t or "importerror" in t:
        return "dependency_api"
    if "filenotfounderror" in t or "preparing metadata" in t or "subprocess-exited-with-error" in t:
        return "build_tool"
    return "unclassified"


def card(instance: str, task: str, target: str, index: dict) -> tuple[str, str, list[str]]:
    prob = problem(instance) or "No failure detail recorded; see NOTES.md."
    modes = index.get("failure_modes") or []
    if modes == ["other"]:
        modes = [classify(prob)]
    base = baseline(instance) or (
        "See NOTES.md" if (ROOT / "construction/valid_cases" / instance / "NOTES.md").exists()
        else "not recorded"
    )
    oracle = ("M1 (fail-to-pass); M2 (fail-to-pass + pass-to-pass)" if task == "migration"
              else "R1 strict; R2 permissive; R3 environment-only")
    text = f"""# {instance}

**Task:** {task}
**Repository:** {index.get('repo_url') or index.get('repo')}
**Commit:** `{index.get('commit', '')}`
**Licence:** {index.get('license', '')}
**Baseline:** Python {index.get('from_env', {}).get('python', '')}
**Target:** Python {target}
**Oracle:** {oracle}

## Problem

{prob}

## Baseline

{base}

## Reproduction

```bash
docker build -f Dockerfile.baseline .
docker build -f Dockerfile.target .
```

The baseline must build and pass; the target must fail on the pristine tree. Evaluation applies the
agent patch to a clean checkout, restores the test tree, and builds this benchmark's
`Dockerfile.target`.
"""
    return text, prob, modes


def main() -> None:
    index = json.loads((ROOT / "eval/instances/instances_v2.json").read_text(encoding="utf-8"))["instances"]
    by_id = {i["instance_id"]: i for i in index}
    success = {p.name for p in (ROOT / "construction/success_benchmark").iterdir() if p.is_dir()}
    valid = {p.name for p in (ROOT / "construction/valid_cases").iterdir() if p.is_dir()}
    instances = {p.name for p in (ROOT / "instances").iterdir() if p.is_dir() and p.name != "TEMPLATE"}
    manual = instances - valid - success

    counts: Counter[str] = Counter()
    unclassified: list[str] = []
    for instance in sorted(instances):
        if instance in success:
            task, src = "migration", ROOT / "construction/success_benchmark" / instance
        elif instance in valid:
            task, src = "reconstruction", ROOT / "construction/valid_cases" / instance
        else:
            continue
        dest = TASKS / task / instance
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src / "Dockerfile.test", dest / "Dockerfile.baseline")
        shutil.copy2(src / "Dockerfile.py315", dest / "Dockerfile.target")
        if (src / "NOTES.md").exists():
            shutil.copy2(src / "NOTES.md", dest / "NOTES.md")
        text, prob, modes = card(instance, task, "3.15", by_id[instance])
        (dest / "BENCHMARK.md").write_text(text, encoding="utf-8")
        i = by_id[instance]
        meta = {
            "instance_id": instance,
            "task": task,
            "status": "ready",
            "target_python": "3.15",
            "repo": i.get("repo"),
            "repo_url": i.get("repo_url"),
            "commit": i.get("commit"),
            "license": i.get("license"),
            "from_env": i.get("from_env"),
            "to_env": {"python": "3.15"},
            "tests": i.get("tests"),
            "failure_modes": modes,
            "problem": prob,
            "baseline": baseline(instance),
        }
        (dest / "metadata.json").write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")
        counts[task] += 1
        if modes == ["unclassified"]:
            unclassified.append(instance)

    pending = TASKS / "pending-3.15"
    pending.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Instances pending a Python 3.15 rebuild",
        "",
        "These are the manual, pre-automation instances. They are documented, but their target",
        "Dockerfile is still 3.13 and they are excluded from the v2 counts.",
        "",
    ]
    for instance in sorted(manual):
        dest = pending / instance
        dest.mkdir(parents=True, exist_ok=True)
        for name, new in (("Dockerfile.test", "Dockerfile.baseline"),
                          ("Dockerfile.py313", "Dockerfile.legacy-3.13")):
            if (ROOT / "instances" / instance / name).exists():
                shutil.copy2(ROOT / "instances" / instance / name, dest / new)
        text, prob, modes = card(instance, "migration-or-reconstruction", "3.13", by_id[instance])
        (dest / "BENCHMARK.md").write_text(text, encoding="utf-8")
        (dest / "metadata.json").write_text(
            json.dumps({"instance_id": instance, "status": "pending-3.15",
                        "target_python": "3.13", "problem": prob,
                        "failure_modes": modes}, indent=1) + "\n",
            encoding="utf-8",
        )
        lines.append(f"- `{instance}` - {prob[:120]}")
    (pending / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("written:", dict(counts), "pending:", len(manual))
    print("unclassified:", len(unclassified), unclassified[:5])


if __name__ == "__main__":
    main()
