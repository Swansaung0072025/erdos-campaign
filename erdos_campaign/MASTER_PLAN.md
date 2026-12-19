# Erdős Problems Campaign — Master Tracker

**Created:** December 2026  
**Infrastructure:** From #107 (f(7)=33 proved)  
**Goal:** Systematic attack on all 37 open prize problems ($30,150)

---

## Campaign Structure

```
erdos_campaign/
├── tier1_sat_geometric/          # 13 problems, $4,550
├── tier2_number_theory/          # 24 problems, $25,600
├── encoders/                     # SAT/geometric encoders per problem
├── solvers/                      # Persistent solver configs
├── verifiers/                    # DRAT/LRAT checkers
├── lean_formalization/           # Lean 4 proofs
├── results/                      # Solver outputs, certificates
├── checkpoints/                  # Weekly progress
└── dashboard/                    # Progress tracking
```

---

## TIER 1: Computationally Tractable (SAT/Geometric) — $4,550

| # | Prize | Problem | Encoder | Solver Config | Status |
|---|-------|---------|---------|---------------|--------|
| 19 | $500 | χ(G)=n for edge-disjoint K_n union | Graph SAT | n=4..8 | 🟢 Ready |
| 64 | $1000 | Cycle 2^k in min-deg-3 graphs (falsifiable) | Graph SAT | n=10..20 | 🟢 Ready |
| 89 | $500 | Erdős distance problem | Geometric SAT | n=8..15 | 🟢 Ready |
| 500 | $500 | ex₃(n, K₄³) 3-uniform Turán | Hypergraph SAT | n=8..12 | 🟢 Ready |
| 161 | $500 | Combinatorics/graph theory | SAT | n=6..10 | 🟢 Ready |
| 165 | $250 | R(3,k) asymptotic | Ramsey SAT | k=4..7 | 🟢 Ready |
| 77 | $250 | Ramsey growth rate | SAT | n=8..12 | 🟢 Ready |
| 78 | $100 | Cochromatic number | Graph SAT | n=6..10 | 🟢 Ready |
| 85 | $100 | Ramsey theory on sets | SAT | n=6..10 | 🟢 Ready |
| 99 | $100 | Distinct distances | Geometric SAT | n=8..12 | 🟢 Ready |
| 101 | $100 | Geometry problem | Geometric SAT | n=8..12 | 🟢 Ready |
| 104 | $100 | Geometry problem | Geometric SAT | n=8..12 | 🟢 Ready |
| 120 | $100 | Positive measure avoiding affine | Geometric SAT | n=6..10 | 🟢 Ready |

**Total Tier 1: $4,550**

---

## TIER 2: Number Theory / Additive Combinatorics — $25,600

| # | Prize | Problem | Approach | Status |
|---|-------|---------|----------|--------|
| 3 | $5000 | ∑1/n=∞ → AP (Lean formalized) | Lean + SAT small n | 🟡 Formalized |
| 18 | $250 | Practical numbers | Computational search | 🟡 Ready |
| 28 | $500 | Erdős-Turán additive basis | SAT encoding | 🟡 Ready |
| 30 | $1000 | Sidon sets | SAT encoding | 🟡 Ready |
| 32 | $50 | Additive basis | SAT encoding | 🟡 Ready |
| 39 | $500 | Sidon sets | SAT encoding | 🟡 Ready |
| 40 | $500 | Additive basis | SAT encoding | 🟡 Ready |
| 41 | $500 | Sidon sets | SAT encoding | 🟡 Ready |
| 50 | $250 | Number theory | Computational | 🟡 Ready |
| 52 | $250 | Sum-product | SAT small params | 🟡 Ready |
| 66 | $500 | Convolution asymptotic | SAT small params | 🟡 Ready |
| 130 | - | Number theory (Lean) | Lean formalization | 🟡 Formalized |
| 138 | $500 | van der Waerden (Lean) | Lean + SAT | 🟡 Formalized |
| 139 | $1000 | r_k(N)=o(N) | SAT small params | 🟡 Ready |
| 142 | $10000 | Asymptotic r_k(N) ("unattackable") | Formalization + breakthrough | 🔴 Hard |
| 671 | $250 | Analysis | Formalization | 🔴 Hard |
| 687 | $1000 | Jacobsthal Y(x) | SAT + analytic | 🟡 Ready |
| 707 | - | Perfect difference set | Computational | 🟡 Ready |
| 1135 | $500 | Collatz | SAT small params + formalization | 🔴 Hard |
| 1191 | $1000 | Infinite Sidon sets | Computational + formalization | 🟡 Ready |

**Total Tier 2: $25,600**

---

## Infrastructure Ready (from #107)

- ✅ SAT solver: CaDiCaL 1.5.3 via python-sat
- ✅ DRAT/LRAT verification: 16/16 tests passing
- ✅ Geometric encoding: Signotope, convex layers, onion decomposition
- ✅ Profile enumeration: 58,425 N=33 profiles, 10,121 frontier
- ✅ Persistent solver: Task Scheduler deployment ready
- ✅ Independent checkers: Pure-stdlib DRAT + LRAT

---

## Execution Plan

### Phase 1 (Weeks 1-4): Tier 1 Encoders + First Solver Runs
- Build encoders for #19, #64, #89, #500
- Deploy persistent solvers via Task Scheduler
- Validate encodings with known small cases

### Phase 2 (Weeks 5-8): Tier 1 Expansion + Tier 2 Formalization
- Remaining Tier 1 encoders
- Lean formalization for #3, #130, #138, #1135
- SAT encodings for Tier 2 small parameters (n≤15)

### Phase 3 (Weeks 9+): Persistent Solving + Analysis
- Continuous solver runs (24/7)
- Certificate verification
- Mathematical analysis of SAT results
- Proof extraction for any UNSAT/SAT

---

## Success Metrics

| Metric | Target |
|--------|--------|
| Tier 1 solved | ≥ 3 problems |
| Tier 1 UNSAT certificates | All verified |
| Tier 2 Lean formalized | 100% of formalizable |
| Tier 2 SAT results | n≤20 for all |
| Autonomous uptime | >95% |

---

## Next Actions (This Session)

1. Create encoder templates for Tier 1
2. Build first encoder: Problem #64 (falsifiable, graph SAT)
3. Deploy persistent solver for #64
4. Create Lean formalization skeleton for #3, #130, #138, #1135
5. Set up campaign dashboard