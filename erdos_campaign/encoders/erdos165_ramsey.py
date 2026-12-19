#!/usr/bin/env python3
"""
Erdős Problem #165: R(3,k) Asymptotic

Ramsey number R(3,k): Minimum n such that any graph on n vertices
contains either a triangle (K_3) or an independent set of size k.

Prize: $250

SAT Encoding: For given n, k, check if R(3,k) > n
(i.e., exists graph on n vertices with NO triangle AND NO independent set of size k)

Variables:
- E_{i,j} = edge between i and j (i < j)

Constraints:
- No triangle: for all i<j<k, NOT(E_{i,j} AND E_{j,k} AND E_{i,k})
- No independent set of size k: for every k-subset S, at least one edge exists in S
"""

from pysat.solvers import Solver
from pysat.formula import CNF
from pysat.card import CardEnc
import itertools
import argparse


def encode_ramsey_3k(n, k):
    """
    Encode: Graph on n vertices with NO triangle AND NO independent set of size k.
    If SAT, then R(3,k) > n (counterexample exists).
    If UNSAT, then R(3,k) <= n.
    """
    cnf = CNF()
    
    def edge_var(i, j):
        if i > j:
            i, j = j, i
        # Map (i,j) with i<j to unique variable 1..n*(n-1)/2
        # Lexicographic: (0,1)=1, (0,2)=2, ..., (0,n-1)=n-1, (1,2)=n, ...
        return i * (n - 1) - i * (i - 1) // 2 + j
    
    # 1. No triangle (K_3)
    for i, j, k_ in itertools.combinations(range(n), 3):
        e1 = edge_var(i, j)
        e2 = edge_var(j, k_)
        e3 = edge_var(i, k_)
        cnf.append([-e1, -e2, -e3])  # Not all three edges present
    
    # 2. No independent set of size k
    # For every k-subset of vertices, at least one edge must be present
    for subset in itertools.combinations(range(n), k):
        edges_in_subset = []
        for i, j in itertools.combinations(subset, 2):
            edges_in_subset.append(edge_var(i, j))
        # At least one edge: OR of all edges in subset
        cnf.append(edges_in_subset)
    
    return cnf


def check_ramsey_3k(n, k, solver="cadical153"):
    """Check if R(3,k) > n (exists graph with no triangle, no k-independent-set)."""
    cnf = encode_ramsey_3k(n, k)
    print(f"R(3,{k}) > {n}? vars={cnf.nv}, clauses={len(cnf.clauses)}")
    
    # Build edge variable map
    edges = []
    for i in range(n):
        for j in range(i+1, n):
            edges.append((i, j))
    
    with Solver(name=solver, bootstrap_with=cnf) as solver:
        if solver.solve():
            model = solver.get_model()
            print(f"  SAT! R(3,{k}) > {n} (counterexample exists)")
            # Extract graph
            edges_present = []
            for idx, (i, j) in enumerate(edges):
                var = idx + 1  # 1-indexed
                if model[var - 1] > 0:
                    edges_present.append((i, j))
            print(f"  Edges: {edges_present}")
            return True, edges_present
        else:
            print(f"  UNSAT: R(3,{k}) <= {n}")
            return False, None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=6)
    parser.add_argument('--k', type=int, default=4)
    args = parser.parse_args()
    
    check_ramsey_3k(args.n, args.k)


if __name__ == '__main__':
    main()