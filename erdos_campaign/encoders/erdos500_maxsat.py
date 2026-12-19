#!/usr/bin/env python3
"""
Erdős Problem #500 Encoder: 3-Uniform Turán Density ex_3(n, K_4^3)
Using RC2 MaxSAT solver for maximum edges.

Prize: $500
"""

from pysat.formula import CNF, WCNF
from pysat.examples.rc2 import RC2
import itertools
import argparse


def encode_turan3_k4_wcnf(n):
    """
    Encode as WCNF for MaxSAT:
    - Hard clauses: No K_4^3
    - Soft clauses: Each edge variable with weight 1 (maximize edges)
    """
    wcnf = WCNF()
    
    # Edge variable mapping
    triples = list(itertools.combinations(range(n), 3))
    triple_to_var = {triple: idx + 1 for idx, triple in enumerate(triples)}
    
    def edge_var(i, j, k):
        if i > j: i, j = j, i
        if j > k: j, k = k, j
        if i > j: i, j = j, i
        return triple_to_var[(i, j, k)]
    
    # Hard clauses: No K_4^3
    for a, b, c, d in itertools.combinations(range(n), 4):
        e1 = edge_var(a, b, c)
        e2 = edge_var(a, b, d)
        e3 = edge_var(a, c, d)
        e4 = edge_var(b, c, d)
        wcnf.append([-e1, -e2, -e3, -e4])  # Hard clause
    
    # Soft clauses: maximize edges (weight 1 each)
    for var in triple_to_var.values():
        wcnf.append([var], weight=1)
    
    return wcnf, triple_to_var


def solve_turan3_k4_maxsat(n, solver="cadical153"):
    """Find maximum edges using RC2 MaxSAT."""
    wcnf, triple_to_var = encode_turan3_k4_wcnf(n)
    var_to_triple = {v: k for k, v in triple_to_var.items()}
    
    print(f"n={n}: vars={wcnf.nv}, hard clauses={len(wcnf.hard)}, soft clauses={len(wcnf.soft)}")
    
    with RC2(wcnf, solver=solver) as rc2:
        model = rc2.compute()
        if model:
            edges = [var_to_triple[v] for v in model if v > 0 and v in var_to_triple]
            print(f"n={n}: Maximum edges = {len(edges)}")
            print(f"  Edges: {edges}")
            return len(edges), edges
        else:
            print(f"n={n}: UNSAT (no solution)")
            return 0, []


def main():
    parser = argparse.ArgumentParser(description='Erdos #500: 3-uniform Turán ex_3(n, K_4^3) via MaxSAT')
    parser.add_argument('--n', type=int, default=6, help='Number of vertices')
    parser.add_argument('--solver', type=str, default='cadical153', help='SAT solver backend')
    args = parser.parse_args()
    
    solve_turan3_k4_maxsat(args.n, args.solver)


if __name__ == '__main__':
    main()