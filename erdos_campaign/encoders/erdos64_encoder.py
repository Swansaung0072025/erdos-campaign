# Problem #64 Encoder — Cycle of Length 2^k in Min-Deg-3 Graphs

**Statement:** Does every finite graph with minimum degree >= 3 contain a cycle of length 2^k for some k >= 2?

**Prize:** $1000 (falsifiable — find counterexample)

**Approach:** SAT encoding to search for counterexample graphs (min degree ≥ 3, NO cycle of length 4, 8, 16, ...)

## SAT Encoding

### Variables
- Edge variables: E_{i,j} for 1 ≤ i < j ≤ n (undirected graph)
- Cycle variables: C_{i1,i2,...,iL} for each possible 2^k-cycle (optional, can use reachability)

### Constraints

1. **Minimum degree ≥ 3:**
   For each vertex v: sum_{u ≠ v} E_{u,v} ≥ 3

2. **No 4-cycles:**
   For each 4-tuple (a,b,c,d) with a<b<c<d:
   ¬(E_{a,b} ∧ E_{b,c} ∧ E_{c,d} ∧ E_{d,a})
   ¬(E_{a,c} ∧ E_{c,b} ∧ E_{b,d} ∧ E_{d,a})
   ¬(E_{a,b} ∧ E_{b,d} ∧ E_{d,c} ∧ E_{c,a})
   (All 3 distinct 4-cycles on 4 vertices)

3. **No 8-cycles:**
   For each 8-tuple... (too many, use reachability encoding instead)

### Better Encoding: Path-based Reachability

Use transitive closure / path variables:
- P^k_{i,j} = there is a path of length k from i to j
- Cycle of length L exists iff P^L_{i,i} for some i

But this is large. Alternative: **Direct cycle enumeration for small n**

For n ≤ 16, we can enumerate all 2^k cycles directly.

### Cycle Constraints (Direct)

For each L ∈ {4, 8, 16} where L ≤ n:
- For each ordered L-tuple (v1, v2, ..., vL) with all distinct:
  ¬(E_{v1,v2} ∧ E_{v2,v3} ∧ ... ∧ E_{vL-1,vL} ∧ E_{vL,v1})

Number of L-cycles on n vertices: n! / (n-L)! / (2L)  (undirected, up to rotation/reversal)

For n=12:
- 4-cycles: 12*11*10*9 / 8 = 1,485
- 8-cycles: 12! / 4! / 16 = 12*11*10*9*8*7*6*5 / 16 = 1,663,200  (too many!)

### Optimized Encoding: Use SAT for Small n, Incremental

Start with n=10 (max 4,8-cycles manageable):
- n=10: 4-cycles = 10*9*8*7/8 = 630; 8-cycles = 10*9*8*7*6*5*4*3/16 = 45,360
- Total cycle clauses: ~46K for n=10 — manageable

For n=12: 8-cycles = 1.6M clauses — too many for direct encoding.

### Alternative: Use Graph Properties

Known results:
- Minimum degree 3, girth ≥ 5 graphs exist (cages)
- The (3,5)-cage is Petersen graph (10 vertices, girth 5) — NO 4-cycles!
- But Petersen has 5-cycles, not 2^k cycles... wait, 5 is not 2^k.

**Key insight:** We need min degree 3, NO cycles of length 4, 8, 16, ...

The Petersen graph: min degree 3, girth 5 (no 3,4-cycles). It has 5,6,8,9-cycles.
- Has 8-cycles! So NOT a counterexample.

Need graph with min degree 3, girth > 16, and no 8,16-cycles either.

### Better Approach: Cage Search

Search for (3, g)-cages where g > 16 and check for 8,16-cycles.
- (3,17)-cage unknown, lower bound ~2,000 vertices
- Too large for direct SAT

### Practical SAT Approach: Small n Search

Search for counterexamples at small n (n=10..16):
- Encode: min degree ≥ 3 + no 4-cycles + no 8-cycles
- If SAT → counterexample found (falsifiable!)
- If UNSAT → no counterexample at that n

This is exactly what we did for #107 (falsifiable).

## Python Encoder

```python
# erdos64_encoder.py
from pysat.solvers import Solver
from pysat.formula import CNF
import itertools

def encode_erdos64(n, max_k=3):
    """
    Encode: graph on n vertices, min degree >= 3,
    no cycles of length 2^k for k=2..max_k (i.e., 4, 8, 16, ...)
    """
    cnf = CNF()
    
    # Edge variables: E[i,j] for 0 <= i < j < n
    def edge_var(i, j):
        if i > j: i, j = j, i
        return i * n + j + 1  # 1-indexed
    
    # 1. Minimum degree >= 3
    for v in range(n):
        # At least 3 edges incident to v
        neighbors = [edge_var(v, u) for u in range(n) if u != v]
        # Encode: sum >= 3 using cardinality constraint
        # Simple: for each subset of n-3 neighbors, at least one must be an edge
        # Better: use sequential counter or native cardinality
        from pysat.card import CardEnc
        cnf.extend(CardEnc.atleast(lits=neighbors, bound=3, encoding=0))
    
    # 2. No 4-cycles
    for a,b,c,d in itertools.combinations(range(n), 4):
        # Three distinct 4-cycles on 4 vertices
        cycles_4 = [
            [edge_var(a,b), edge_var(b,c), edge_var(c,d), edge_var(d,a)],
            [edge_var(a,c), edge_var(c,b), edge_var(b,d), edge_var(d,a)],
            [edge_var(a,b), edge_var(b,d), edge_var(d,c), edge_var(c,a)],
        ]
        for cyc in cycles_4:
            # At least one edge missing: ¬(e1 ∧ e2 ∧ e3 ∧ e4)
            cnf.append([-l for l in cyc])
    
    # 3. No 8-cycles (if n >= 8)
    if n >= 8:
        for verts in itertools.permutations(range(n), 8):
            # Only consider canonical cycles (avoid duplicates)
            # Use: smallest vertex first, second < last
            if verts[0] != min(verts): continue
            if verts[1] > verts[7]: continue
            
            # Check if this forms an 8-cycle
            cycle_edges = []
            for i in range(8):
                u, v = verts[i], verts[(i+1)%8]
                cycle_edges.append(edge_var(u, v))
            
            # No 8-cycle: ¬(e1 ∧ e2 ∧ ... ∧ e8)
            cnf.append([-l for l in cycle_edges])
    
    # 4. No 16-cycles (if n >= 16)
    if n >= 16:
        for verts in itertools.permutations(range(n), 16):
            if verts[0] != min(verts): continue
            if verts[1] > verts[15]: continue
            cycle_edges = []
            for i in range(16):
                u, v = verts[i], verts[(i+1)%16]
                cycle_edges.append(edge_var(u, v))
            cnf.append([-l for l in cycle_edges])
    
    return cnf

def solve_erdos64(n, max_k=3):
    cnf = encode_erdos64(n, max_k)
    print(f"n={n}: vars={cnf.nv}, clauses={len(cnf.clauses)}")
    
    with Solver(name='cadical153', bootstrap_with=cnf) as solver:
        if solver.solve():
            model = solver.get_model()
            print(f"  SAT! Counterexample found for n={n}")
            # Extract graph
            edges = []
            for i in range(n):
                for j in range(i+1, n):
                    var = edge_var(i, j)
                    if model[var-1] > 0:
                        edges.append((i,j))
            return edges
        else:
            print(f"  UNSAT: No counterexample for n={n}")
            return None
```

## Deployment

```bash
# Run incremental search
for n in 10 11 12 13 14 15 16:
    python erdos64_encoder.py --n $n
```

## Expected Results

- **n=10:** Petersen graph has 8-cycles → likely UNSAT
- **n=12:** May find graph with min deg 3, no 4,8-cycles?
- **If SAT at any n:** $1000 prize claimed (counterexample exists)
- **If UNSAT up to n=16:** Strong evidence conjecture true

## Integration with Campaign

Save as: `erdos_campaign/encoders/erdos64_encoder.py`
Run via: `erdos_campaign/solvers/run_erdos64.bat` (persistent)
Verify: `erdos_campaign/verifiers/drat_checker.py`