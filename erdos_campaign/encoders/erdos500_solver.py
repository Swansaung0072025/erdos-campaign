#!/usr/bin/env python3
"""
Erdős Problem #500 Encoder: 3-Uniform Turán Density ex_3(n, K_4^3)

What is the maximum number of edges in a 3-uniform hypergraph on n vertices
with no K_4^3 (complete 3-uniform hypergraph on 4 vertices)?

Prize: $500

This is a classic SAT/ILP problem: maximum independent set in the K_4^3-intersection graph.
Equivalently: maximum 3-uniform hypergraph avoiding 4 vertices with all 4 choose 3 = 4 edges.

For small n, we can encode as SAT:
- Variables: E_{i,j,k} for each 3-subset of [n] (1 if edge present)
- Constraints: For each 4-set {a,b,c,d}, at most 3 of the 4 possible edges can be present
  (i.e., NOT all 4 edges present: E_{abc} + E_{abd} + E_{acd} + E_{bcd} <= 3)
- Objective: Maximize sum E_{ijk} (use MaxSAT or iterative SAT)

This is a classic MaxSAT / iterative SAT problem.
"""

from pysat.solvers import Solver
from pysat.formula import CNF
from pysat.card import CardEnc
from pysat.examples.rc2 import RC2
import itertools
import argparse


def encode_turan3_k4(n):
    """
    Encode: 3-uniform hypergraph on n vertices with NO K_4^3.
    
    Variables: E_{i,j,k} for 0 <= i < j < k < n
    Mapping: (i,j,k) -> var_id = idx + 1
    
    Constraints:
    - For each 4-set {a,b,c,d}: at most 3 of the 4 triples are edges
      i.e., NOT (E_abc AND E_abd AND E_acd AND E_bcd)
      Clause: -E_abc OR -E_abd OR -E_acd OR -E_bcd
    """
    cnf = CNF()
    
    # Edge variable mapping
    triples = list(itertools.combinations(range(n), 3))
    triple_to_var = {triple: idx + 1 for idx, triple in enumerate(triples)}
    
    def edge_var(i, j, k):
        if i > j: i, j = j, i
        if j > k: j, k = k, j
        if i > j: i, j = j, i
        return triple_to_var[(i, j, k)]
    
    # No K_4^3: for each 4-set, at most 3 edges
    for a, b, c, d in itertools.combinations(range(n), 4):
        e1 = edge_var(a, b, c)
        e2 = edge_var(a, b, d)
        e3 = edge_var(a, c, d)
        e4 = edge_var(b, c, d)
        # At most 3: NOT (e1 AND e2 AND e3 AND e4)
        cnf.append([-e1, -e2, -e3, -e4])
    
    return cnf, triple_to_var


def solve_turan3_k4_maxsat(n):
    """Find maximum edges using MaxSAT (RC2)."""
    cnf, triple_to_var = encode_turan3_k4(n)
    var_to_triple = {v: k for k, v in triple_to_var.items()}
    
    print(f"n={n}: vars={cnf.nv}, clauses={len(cnf.clauses)}")
    
    # Use RC2 for MaxSAT: soft clauses = each edge variable (weight 1)
    # But RC2 needs CNF with soft/hard distinction
    # Alternative: iterative SAT with cardinality constraints
    
    # Simple iterative approach: try k edges, decrease until SAT
    max_possible = len(triple_to_var)
    all_edges = list(triple_to_var.values())
    low, high = 0, max_possible
    best = 0
    best_model = None
    
    while low <= high:
        mid = (low + high) // 2
        print(f"  Trying k={mid} edges...")
        
        cnf, _ = encode_turan3_k4(n)
        # Add constraint: at least mid edges (using combination encoding)
        from itertools import combinations
        for subset in combinations(all_edges, len(all_edges) - mid + 1):
            cnf.append([l for l in subset])
        
        with Solver(name='cadical153', bootstrap_with=cnf) as solver:
            if solver.solve():
                best = mid
                best_model = solver.get_model()
                low = mid + 1
                print(f"    SAT: {mid} edges possible")
            else:
                high = mid - 1
                print(f"    UNSAT: {mid} edges impossible")
    
    print(f"n={n}: Maximum edges = {best}")
    if best_model:
        edges = [var_to_triple[v] for v in best_model if v > 0 and v in var_to_triple]
        print(f"  Edges: {edges}")
    return best, best_model


def main():
    parser = argparse.ArgumentParser(description='Erdos #500: 3-uniform Turán ex_3(n, K_4^3)')
    parser.add_argument('--n', type=int, default=8, help='Number of vertices')
    args = parser.parse_args()
    
    solve_turan3_k4_maxsat(args.n)


if __name__ == '__main__':
    main()