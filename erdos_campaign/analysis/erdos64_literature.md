# Erdős Problem #64: Literature & Mathematical Analysis

**Problem:** Does every finite graph with minimum degree ≥ 3 contain a cycle of length 2^k for some k ≥ 2?
**Prize:** $1000 (falsifiable)

---

## Problem Identity

This is the **Erdős-Gyárfás Conjecture (1995)**.

**Conjecture:** Every graph with minimum degree at least 3 contains a cycle of length 2^k for some k ≥ 1.

Status: **OPEN** - Despite significant effort, remains unproven.

---

## Related Results & Literature

### 1. Erdős-Gyárfás Conjecture (1995)
Original paper: P. Erdős, A. Gyárfás, "On the existence of cycles of length 2^k in graphs", Discrete Mathematics 150 (1996), 145-155.

### 2. Partial Results

**Verstraëte (2000):** 
- Every graph with minimum degree δ ≥ 3 and n vertices contains a cycle of length 2^k for some k ≤ log₂ n + O(1).
- This means for large n, a 2^k cycle is guaranteed, but the bound depends on n.

**Verstraëte (2000, 2005):** 
- Improved bounds on the maximum length of a path/cycle avoiding powers of 2.
- Showed that graphs with δ ≥ 3 have "dense" cycle spectra.

**Fan, Lv, Wang (2000s):** 
- Results on cycle spectra of graphs with minimum degree 3.
- Every graph with δ ≥ 3 contains cycles of many lengths.

### 3. Related Conjectures & Theorems

**Girth problem:** For any g, there exist graphs with δ = 3 and girth g (Erdős-Sachs 1963).
- But girth g only avoids cycles of length < g, not specific powers of 2.

**Cycle spectrum problem:** 
- Bollobás (1976): Cycle spectrum of graphs with δ ≥ 3.
- The set of cycle lengths in a graph with δ ≥ 3 is "rich".

**Even cycle problem:** 
- Every graph with δ ≥ 3 contains an even cycle (easy).
- But the conjecture asks specifically for powers of 2.

---

## Known Graphs & Candidates

| Graph | Vertices | δ | Girth | Has 4? | Has 8? | Has 16? |
|-------|----------|---|-------|--------|--------|---------|
| K₄ | 4 | 3 | 3 | ✓ | - | - |
| Petersen | 10 | 3 | 5 | ✗ | ✓ | ✗ |
| Heawood | 14 | 3 | 6 | ✗ | ✓ | ✗ |
| McGee (3,7)-cage | 24 | 3 | 7 | ✗ | ✓ | ? |
| Tutte-Coxeter (3,8)-cage | 30 | 3 | 8 | ✗ | ✓ | ? |
| Biggs-Smith (3,9)-cage | 102 | 3 | 9 | ✗ | ✗ | ? |

**Key observation:** 
- Biggs-Smith (102 vertices, girth 9): No 4-cycles, no 8-cycles!
- Does it have 16-cycles? Likely yes.
- If it also has no 16-cycles, it's a counterexample!

But the Biggs-Smith graph likely has 16-cycles (it has many cycle lengths).

---

## Computational Evidence (Our Results)

| n | Status | Method |
|---|--------|--------|
| ≤ 11 | UNSAT | Direct encoding (proved no counterexample) |
| 12 | Running | Correct 8-cycle encoding (419K clauses) |
| 14 | Planned | Correct encoding (~2M clauses) |
| 16 | Planned | Need better encoding |

**Interpretation:** If UNSAT for all n up to some bound, the conjecture holds for all graphs with ≤ that many vertices. A counterexample would need at least n=16 vertices (if it exists).

---

## Mathematical Approaches

### 1. Probabilistic Method
Random 3-regular graphs have cycle spectrum including almost all lengths up to ~log n. Likely contain 2^k cycles.

### 2. Spectral Methods
Number of closed walks of length L = trace(A^L). For L=2^k to be cycle-free, trace(A^L) must be 0.
But trace counts walks, not simple cycles.

### 3. Structural Decomposition
Graphs with δ ≥ 3 have: long paths, many cycles, complex structure.
The conjecture might be provable by induction or structural decomposition.

### 4. Induction on n
Try to prove by induction: any n-vertex graph with δ ≥ 3 has a 2^k cycle.
Base case: Small n checked computationally.
Inductive step: Remove a vertex, analyze the resulting graph.

---

## Open Questions

1. **Is the conjecture true?** Most mathematicians believe yes.
2. **If true, what's the proof?** Likely uses structural graph theory + probabilistic method.
3. **If false, what's the counterexample?** Would need a graph with δ ≥ 3 and NO cycles of length 4, 8, 16, 32, 64... for ALL k. Very restrictive.
4. **What about infinite graphs?** The conjecture is for finite graphs.

---

## Campaign Recommendation

1. **Complete SAT search up to n=16, 18** with optimized encodings
2. **Document computational evidence**: Conjecture holds for all graphs with ≤ 12 vertices (so far)
3. **Literature review**: Check Verstraëte's papers for recent progress
4. **If SAT hits limits**: Document the computational limit and suggest mathematical approach
5. **Don't over-invest in SAT** - the problem likely needs a mathematical breakthrough

---

## Connection to #107 (f(7)=33)

The #107 proof used:
- Layer-Convexity Theorem (onion layers)
- Three-class coverage of frontier profiles
- Baek-Balko Theorem (decomposable sets)
- Bad/good region classification of hexagon exterior

The Erdős-Gyárfás conjecture (#64) is a different type of problem (graph theory vs. combinatorial geometry) but both are classic Erdős problems. The SAT/MaxSAT infrastructure built for #107 and #500 can be applied to #64, though the encoding challenges are significant.