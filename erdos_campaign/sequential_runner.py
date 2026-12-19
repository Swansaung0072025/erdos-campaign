#!/usr/bin/env python3
"""
SEQUENTIAL Erdős Campaign Runner

Deep-work mode: runs ONE job at a time, giving it the full CPU.
After each job completes (or hits its time budget), the next job starts.

Jobs are ordered by (prize value, tractability) so the highest-value
tractable results land first.
"""

import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

CAMPAIGN = Path(__file__).parent.parent
PYTHON = CAMPAIGN / ".venv" / "Scripts" / "python.exe"
ENCODERS = CAMPAIGN / "erdos_campaign" / "encoders"
RESULTS = CAMPAIGN / "erdos_campaign" / "results"
RESULTS.mkdir(parents=True, exist_ok=True)

# (label, script, args, time_budget_seconds)
JOBS = [
    # Highest value first, each is a restart of a previously-dead job
    ("500_n09_turan",   "erdos500_maxsat.py",   ["--n", "9"],           4 * 3600),
    ("165_R36_n18",     "erdos165_ramsey.py",   ["--n", "18", "--k", "6"], 4 * 3600),
    ("77_R44_n18",      "erdos77_ramsey.py",    ["--n", "18", "--k", "4"], 4 * 3600),
    ("64_cycle_n14",    "erdos64_correct.py",   ["--n", "14"],          3 * 3600),
    ("500_n10_turan",   "erdos500_maxsat.py",   ["--n", "10"],          4 * 3600),
    ("64_cycle_n16",    "erdos64_correct.py",   ["--n", "16"],          3 * 3600),
    ("101_geom_n8",     "erdos101_geometry.py", ["--n", "8", "--grid", "8"], 2 * 3600),
    ("64_cycle_n18",    "erdos64_correct.py",   ["--n", "18"],          3 * 3600),
    ("500_n11_turan",   "erdos500_maxsat.py",   ["--n", "11"],          4 * 3600),
    ("500_n12_turan",   "erdos500_maxsat.py",   ["--n", "12"],          4 * 3600),
    ("85_union_n5",     "erdos85_sets.py",      ["--n", "5", "--m", "12"], 1 * 3600),
    ("99_dist_n7",      "erdos99_distances.py", ["--n", "7", "--grid", "5"], 1 * 3600),
    ("101_geom_n9",     "erdos101_geometry.py", ["--n", "9", "--grid", "9"], 3 * 3600),
    ("64_cycle_n20",    "erdos64_correct.py",   ["--n", "20"],          4 * 3600),
    ("500_n13_turan",   "erdos500_maxsat.py",   ["--n", "13"],          5 * 3600),
]


def log(msg):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(RESULTS / "sequential.log", "a") as f:
        f.write(line + "\n")


def run_job(label, script, args, budget):
    """Run one job to completion or until its time budget expires."""
    script_path = ENCODERS / script
    if not script_path.exists():
        log(f"SKIP {label}: {script} not found")
        return None

    cmd = [str(PYTHON), str(script_path)] + args
    log(f"START {label}: {' '.join(cmd)}  (budget {budget}s)")

    logfile = RESULTS / f"{label}.log"
    started = time.time()
    try:
        with open(logfile, "w") as out:
            proc = subprocess.Popen(
                cmd, stdout=out, stderr=subprocess.STDOUT,
                cwd=str(CAMPAIGN), text=True
            )
            try:
                rc = proc.wait(timeout=budget)
                elapsed = int(time.time() - started)
                status = "COMPLETED" if rc == 0 else f"FAILED(rc={rc})"
                log(f"{status} {label} in {elapsed}s -> {logfile.name}")
                return rc
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                elapsed = int(time.time() - started)
                log(f"TIMEOUT {label} after {elapsed}s -> {logfile.name} (partial output kept)")
                return None
    except Exception as e:
        log(f"ERROR {label}: {e}")
        return None


def update_dashboard():
    try:
        subprocess.run(
            [str(PYTHON), str(CAMPAIGN / "erdos_campaign" / "dashboard.py")],
            cwd=str(CAMPAIGN), timeout=120,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
    except Exception:
        pass


def main():
    log("=" * 70)
    log("SEQUENTIAL CAMPAIGN START (deep work: one job at a time, full CPU)")
    log(f"Total jobs queued: {len(JOBS)}")
    log("=" * 70)

    completed = []
    for i, (label, script, args, budget) in enumerate(JOBS, 1):
        log(f"--- Job {i}/{len(JOBS)} ---")
        rc = run_job(label, script, args, budget)
        completed.append((label, rc))
        update_dashboard()

        # Show summary of what we've got
        done = sum(1 for _, r in completed if r == 0)
        log(f"Progress: {done}/{len(completed)} jobs completed successfully")

    log("=" * 70)
    log("SEQUENTIAL CAMPAIGN FINISHED")
    for label, rc in completed:
        log(f"  {label}: {'OK' if rc == 0 else 'INCOMPLETE'}")
    update_dashboard()


if __name__ == "__main__":
    main()