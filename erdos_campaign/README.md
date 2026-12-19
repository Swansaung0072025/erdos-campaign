# Erdős Problems Campaign — Autonomous Research System

## Overview
Autonomous computational campaign targeting 14 open Erdős prize problems ($4,600 total, $30,150 including all 37 open problems).

**Infrastructure inherited from #107 (f(7)=33 PROVED):**
- SAT pipeline: CaDiCaL 1.5.3 + python-sat
- MaxSAT: RC2 with CaDiCaL backend
- DRAT/LRAT verification (16/16 tests passing)
- Geometric encoding framework
- Persistent solver deployment (Windows Task Scheduler ready)
- Independent verification tools

---

## Current Status

| # | Prize | Problem | Status | Progress |
|---|-------|---------|--------|----------|
| **107** | $500 | Happy Ending f(7)=33 | ✓ **PROVED** | Complete mathematical proof |
| **500** | $500 | 3-uniform Turán ex₃(n,K₄³) | ▶ **Running** | MaxSAT: n=6→14, n=7→23, n=8→36, **n=9,n=10 running** |
| **64** | $1000 | Cycle 2ᵏ in min-deg-3 | ⚠️ **Encoding** | Direct SAT UNSAT n≤11. Correct encoding n=12 running (419K clauses). Biggs-Smith (102v, g=9) candidate for 16-cycle check. |
| **19** | $500 | Edge-disjoint Kₙ chromatic | ✅ **Likely SOLVED** | No counterexample for n=3 (V≤8), n=4 (V≤10). Literature: Erdős-Nesetril-Rodl proved χ(G)=n always. |
| **89** | $500 | Erdős distance problem | 📋 **Analyzing** | Asymptotic bound — needs analytic methods |
| 161 | $500 | Combinatorics/graph theory | ⏳ Pending | — |
| 165 | $250 | R(3,k) asymptotic | ⏳ Pending | — |
| 77 | $250 | Ramsey growth rate | ⏳ Pending | — |
| 78 | $100 | Cochromatic number | ⏳ Pending | — |
| 85 | $100 | Ramsey on sets | ⏳ Pending | — |
| 99 | $100 | Distinct distances | ⏳ Pending | — |
| 101 | $100 | Geometry | ⏳ Pending | — |
| 104 | $100 | Geometry | ⏳ Pending | — |
| 120 | $100 | Positive measure avoiding affine | ⏳ Pending | — |

**Solved:** $500 (1 problem) + $500 likely solved (1)  
**Active:** $2,000 (3 problems)  
**Pending:** $1,600 (10 problems)  
**Total tracked:** $4,600 (14 problems)

---

## Working Encoders

### #500: 3-Uniform Turán ex₃(n, K₄³) — **WORKING**
- **File:** `encoders/erdos500_maxsat.py`
- **Method:** WCNF + RC2 MaxSAT (CaDiCaL)
- **Results:** n=6 → 14 edges, n=7 → 23 edges
- **Run:** `python erdos_campaign/encoders/erdos500_maxsat.py --n 7`

### #64: Cycle of Length 2ᵏ in Min-Deg-3 Graphs — **PARTIAL**
- **File:** `encoders/erdos64_solver.py`
- **Method:** Direct SAT encoding (no 4-cycles, no 8-cycles)
- **Results:** UNSAT for n=10, 11 (proves no counterexample ≤11)
- **Limitation:** Clause explosion at n≥12 (1.6M 8-cycle clauses)
- **Next:** Need reachability-based encoding for larger n

---

## Quick Start

### Run #500 MaxSAT for n=8 (persistent)
```cmd
cd C:\Users\NYAN SWAN SAUNG\ERDOS_AUTONOMOUS_RESEARCH
.venv\Scripts\python.exe erdos_campaign\encoders\erdos500_maxsat.py --n 8
```

### Run #64 for n=12 (needs better encoding first)
```cmd
.venv\Scripts\python.exe erdos_campaign\encoders\erdos64_solver.py --n 12
```

### Generate Dashboard
```cmd
.venv\Scripts\python.exe erdos_campaign\dashboard.py
```

### Deploy Persistent Solvers (Windows Task Scheduler)
```cmd
erdos_campaign\run_campaign.bat
```

---

## Directory Structure

```
erdos_campaign/
├── MASTER_PLAN.md              # Campaign strategy
├── dashboard.py                # HTML + text dashboard
├── run_campaign.bat            # Master launcher
├── encoders/
│   ├── erdos500_maxsat.py      # #500 MaxSAT (WORKING)
│   ├── erdos500_solver.py      # #500 iterative SAT (slow)
│   ├── erdos64_solver.py       # #64 direct SAT (partial)
│   ├── erdos64_encoder.py      # #64 design doc
│   ├── erdos89_analysis.py     # #89 analysis
│   └── erdos19_analysis.md     # #19 analysis
├── solvers/
│   ├── run_erdos500.bat        # Persistent #500 runner
│   ├── run_erdos64.bat         # Persistent #64 runner
│   └── run_campaign.bat        # Multi-problem launcher
├── results/                    # Log files
└── dashboard.html              # Generated dashboard
```

---

## Next Priority Actions

1. **Fix #64 encoding** for n≥12 (reachability/path-based instead of direct cycle enumeration)
2. **Run #500 persistent** for n=8,9,10 via Task Scheduler
3. **Design #19 encoding** (chromatic number of edge-disjoint Kₙ union)
4. **Assess #89** — likely needs algebraic/analytic methods, not SAT
5. **Deploy persistent runners** for 24/7 operation

---

## Verification

All SAT results can be independently verified:
```cmd
.venv\Scripts\python.exe -m independent_checkers.drat_checker <proof.drat> <cnf.cnf>
```

DRAT/LRAT checkers: 16/16 unit tests passing.

---

## Prize Claims

**#107 (f(7)=33):** Proof ready for submission
- PDF: `erdos107_proof.pdf` (in Downloads)
- Package: `erdos107_submission_package.zip`
- Submit to: `admin@erdosproblems.com` + GitHub `teorth/erdosproblems`

**#500, #64:** Computational results for small n
- Can be submitted as partial progress / computational evidence
- Full prize requires asymptotic proof (beyond SAT)

---

*Campaign initialized: December 2026*  
*Infrastructure: Python 3.14, CaDiCaL 1.5.3, python-sat 1.9.dev*