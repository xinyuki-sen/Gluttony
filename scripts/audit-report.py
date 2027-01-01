#!/usr/bin/env python3
"""Quarterly audit report for Gluttony skills.

Displays status, line count, days since last git change, cluster, and eval coverage
against the 15-skill active cap.
"""

from __future__ import annotations

import importlib.util
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_repo_checks():
    path = Path(__file__).with_name("repo-checks.py")
    spec = importlib.util.spec_from_file_location("repo_checks", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def days_since_last_change(skill_id: str) -> str:
    """Return days since last git commit touching skills/<skill_id>, or 'n/a'."""
    try:
        res = subprocess.run(
            ["git", "log", "-1", "--format=%ct", "--", f"skills/{skill_id}"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        ts_str = res.stdout.strip()
        if res.returncode != 0 or not ts_str:
            return "n/a"
        days = max(0, int((time.time() - int(ts_str)) / 86400))
        return f"{days}d"
    except OSError:
        return "n/a"


def main() -> int:
    rc = _load_repo_checks()
    records = rc.load_skill_records()
    active_count = sum(1 for r in records if r["status"] != "deprecated")

    print(f"Gluttony Quarterly Skill Audit - Active: {active_count} / {rc.ACTIVE_SKILL_CAP} cap")
    print("-" * 86)
    print(f"{'Skill':<26} {'Status':<11} {'Lines':>5}  {'Age':>5}  {'Cluster':<22} {'Eval'}")
    print("-" * 86)

    for r in records:
        sid = r["id"]
        status = r["status"]
        if r["is_vendored"]:
            eval_state = "exempt"
        elif r["has_eval"]:
            eval_state = "ok"
        elif sid in rc.GRANDFATHERED_NO_EVAL:
            eval_state = "warn (grandfathered)"
        else:
            eval_state = "MISSING"

        cluster = r["cluster"] or "UNASSIGNED"
        age = days_since_last_change(sid)
        print(
            f"{sid:<26} {status:<11} {r['lines']:>5}  {age:>5}  {cluster:<22} {eval_state}"
        )

    print("-" * 86)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
