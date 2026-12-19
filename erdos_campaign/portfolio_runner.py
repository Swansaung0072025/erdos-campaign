#!/usr/bin/env python3
"""
PARALLEL PORTFOLIO Erdős Campaign Runner

Deep-work + max-CPU mode:
  * ONE problem instance at a time (deep work, no multitasking)
  * Within that instance, launch K=12 parallel solver workers using DIFFERENT
    SAT backends (CaDiCaL variants, Glucose, Lingeling, MapleChrono, Ergo,
    Kissat, MergeSat, Minisat, CryptoMinisat, Gluecard).
  * First worker to finish wins; the rest are killed immediately.
  * This is the standard SAT-competition portfolio technique and gives real
    2-5x speedup on hard UNSAT instances.

GPU note: no production SAT/MaxSAT solver runs on GPU (CDCL is branch-heavy,
pointer-chasing, inherently sequential). CPU portfolio is the maximum
available throughput on this hardware.
"""

import subprocess
import sys
import time
import os
from datetime import datetime
from pathlib import Path

CAMPAIGN = Path(__file__).parent.parent
PYTHON = CAMPAIGN / ".venv" / "Scripts" / "python.exe"
ENCODERS = CAMPAIGN / "erdos_campaign" / "encoders"
RESULTS = CAMPAIGN / "erdos_campaign" / "results"
RESULTS.mkdir(parents=True, exist_ok=True)

# 12 distinct SAT backends for the portfolio (from pysat SolverNames)
PORTFOLIO = [
    "cadical153", "cadical195", "cadical300", "cadical103",
    "glucose42", "glucose4", "lingeling", "maplechrono",
    "ergo", "kissat404", "mergesat3", "cryptosat",
]

# (label, script, extra_args, budget_seconds)
JOBS = [
    ("500_n09_turan",  "erdos500_maxsat.py",   ["--n", "9"],           4 * 3600),
    ("165_R36_n18",    "erdos165_ramsey.py",   ["--n", "18", "--k", "6"], 4 * 3600),
    ("77_R44_n18",     "erdos77_ramsey.py",    ["--n", "18", "--k", "4"], 4 * 3600),
    ("64_cycle_n14",   "erdos64_correct.py",   ["--n", "14"],          3 * 3600),
    ("500_n10_turan",  "erdos500_maxsat.py",   ["--n", "10"],          4 * 3600),
    ("64_cycle_n16",   "erdos64_correct.py",   ["--n", "16"],          3 * 3600),
    ("101_geom_n8",    "erdos101_geometry.py", ["--n", "8", "--grid", "8"], 2 * 3600),
    ("64_cycle_n18",   "erdos64_correct.py",   ["--n", "18"],          3 * 3600),
    ("500_n11_turan",  "erdos500_maxsat.py",   ["--n", "11"],          4 * 3600),
    ("500_n12_turan",  "erdos500_maxsat.py",   ["--n", "12"],          4 * 3600),
    ("500_n13_turan",  "erdos500_maxsat.py",   ["--n", "13"],          5 * 3600),
    ("64_cycle_n20",   "erdos64_correct.py",   ["--n", "20"],          4 * 3600),
    ("64_cycle_n24",   "erdos64_correct.py",   ["--n", "24"],          5 * 3600),
    ("500_n14_turan",  "erdos500_maxsat.py",   ["--n", "14"],          5 * 3600),
    ("64_cycle_n28",   "erdos64_correct.py",   ["--n", "28"],          6 * 3600),
    ("64_cycle_n33",   "erdos64_correct.py",   ["--n", "33"],          8 * 3600),
]


def log(msg):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    try:
        with open(RESULTS / "portfolio.log", "a") as f:
            f.write(line + "\n")
    except Exception:
        pass


def run_portfolio(label, script, args, budget):
    """Run K solvers in parallel on ONE instance. First to finish wins."""
    script_path = ENCODERS / script
    if not script_path.exists():
        log(f"SKIP {label}: {script} missing")
        return None

    log(f"START {label} :: portfolio of {len(PORTFOLIO)} solvers :: "
        f"budget {budget}s :: args {' '.join(args)}")

    procs = []
    logs = []
    for i, solver in enumerate(PORTFOLIO):
        wlog = open(RESULTS / f"{label}.{solver}.log", "w")
        logs.append(wlog)
        cmd = [str(PYTHON), str(script_path)] + args + ["--solver", solver]
        p = subprocess.Popen(
            cmd, stdout=wlog, stderr=subprocess.STDOUT,
            cwd=str(CAMPAIGN), text=True
        )
        procs.append((p, solver, wlog))

    started = time.time()
    winner = None
    try:
        while procs:
            elapsed = int(time.time() - started)
            if elapsed > budget:
                log(f"TIMEOUT {label} after {elapsed}s (killing portfolio)")
                break
            # poll for any finished
            still = []
            for p, solver, wlog in procs:
                rc = p.poll()
                if rc is None:
                    still.append((p, solver, wlog))
                else:
                    # finished -- first one wins
                    if winner is None:
                        winner = (solver, rc, elapsed)
                        log(f"WINNER {label}: {solver} finished rc={rc} in {elapsed}s")
                        # kill the rest
                        for q, qs, qlog in still:
                            q.kill()
                            try:
                                q.wait(timeout=10)
                            except Exception:
                                pass
                            qlog.close()
                        still = []
                    else:
                        wlog.close()
            procs = still
            if procs:
                time.sleep(2)
    finally:
        for p, solver, wlog in procs:
            try:
                p.kill()
                p.wait(timeout=10)
            except Exception:
                pass
            try:
                wlog.close()
            except Exception:
                pass

    if winner:
        log(f"DONE {label}: {winner[0]} rc={winner[1]} in {winner[2]}s")
        return winner
    log(f"INCOMPLETE {label}: no solver finished within budget")
    return None


def update_dashboard():
    try:
        subprocess.run(
            [str(PYTHON), str(CAMPAIGN / "erdos_campaign" / "dashboard.py")],
            cwd=str(CAMPAIGN), timeout=180,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
    except Exception:
        pass


def main():
    log("=" * 74)
    log("PARALLEL PORTFOLIO CAMPAIGN START (one instance at a time, 12 solvers each)")
    log(f"Logical cores: {os.cpu_count()}  |  Portfolio size: {len(PORTFOLIO)}")
    log(f"Jobs queued: {len(JOBS)}")
    log("=" * 74)

    results = []
    for i, (label, script, args, budget) in enumerate(JOBS, 1):
        log(f"--- Instance {i}/{len(JOBS)} ---")
        w = run_portfolio(label, script, args, budget)
        results.append((label, w))
        update_dashboard()

    log("=" * 74)
    log("PORTFOLIO CAMPAIGN FINISHED")
    for label, w in results:
        if w:
            log(f"  {label}: {w[0]} rc={w[1]} in {w[2]}s")
        else:
            log(f"  {label}: INCOMPLETE")
    update_dashboard()


if __name__ == "__main__":
    main()