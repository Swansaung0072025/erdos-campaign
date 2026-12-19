#!/usr/bin/env python3
"""
Erdős Problem #64 Encoder: Cycle of Length 2^k in Min-Deg-3 Graphs

Does every finite graph with minimum degree >= 3 contain a cycle of length 2^k for some k >= 2?
Prize: $1000 (falsifiable -- find counterexample)

SAT encoding to search for counterexample graphs:
- min degree >= 3
- NO cycles of length 4, 8, 16, ...
"""

from pysat.solvers import Solver
from pysat.formula import CNF
from pysat.card import CardEnc
import itertools
import sys
import argparse


def encode_erdos64(n, max_k=3):
    """
    Encode: graph on n vertices, min degree >= 3,
    no cycles of length 2^k for k=2..max_k (i.e., 4, 8, 16, ...)
    """
    cnf = CNF()

    # Edge variables: E[i,j] for 0 <= i < j < n
    def edge_var(i, j):
        if i > j:
            i, j = j, i
        return i * n + j + 1  # 1-indexed

    # 1. Minimum degree >= 3
    for v in range(n):
        neighbors = [edge_var(v, u) for u in range(n) if u != v]
        # Encode "at least 3" by: for every subset of size (n-4) of neighbors,
        # at least one must be true (i.e., not all false)
        # This is equivalent to: no (n-3) neighbors can all be non-edges
        from itertools import combinations
        for subset in combinations(neighbors, len(neighbors) - 3):
            # At least one in subset must be true: clause = [l for l in subset]
            cnf.append([l for l in subset])

    # 2. No 4-cycles
    for a, b, c, d in itertools.combinations(range(n), 4):
        cycles_4 = [
            [edge_var(a, b), edge_var(b, c), edge_var(c, d), edge_var(d, a)],
            [edge_var(a, c), edge_var(c, b), edge_var(b, d), edge_var(d, a)],
            [edge_var(a, b), edge_var(b, d), edge_var(d, c), edge_var(c, a)],
        ]
        for cyc in cycles_4:
            cnf.append([-l for l in cyc])

    # 3. No 8-cycles (if n >= 8)
    if n >= 8:
        for verts in itertools.permutations(range(n), 8):
            # Only canonical cycles: smallest vertex first, second < last
            if verts[0] != min(verts):
                continue
            if verts[1] > verts[7]:
                continue
            cycle_edges = []
            for i in range(8):
                u, v = verts[i], verts[(i + 1) % 8]
                cycle_edges.append(edge_var(u, v))
            cnf.append([-l for l in cycle_edges])

    # 4. No 16-cycles (if n >= 16)
    if n >= 16:
        for verts in itertools.permutations(range(n), 16):
            if verts[0] != min(verts):
                continue
            if verts[1] > verts[15]:
                continue
            cycle_edges = []
            for i in range(16):
                u, v = verts[i], verts[(i + 1) % 16]
                cycle_edges.append(edge_var(u, v))
            cnf.append([-l for l in cycle_edges])

    return cnf


def solve_erdos64(n, max_k=3, emit_drat=False):
    cnf = encode_erdos64(n, max_k)
    print(f"n={n}: vars={cnf.nv}, clauses={len(cnf.clauses)}")

    with Solver(name='cadical153', bootstrap_with=cnf) as solver:
        if emit_drat:
            solver.set_drat_proof()

        if solver.solve():
            model = solver.get_model()
            print(f"  SAT! Counterexample found for n={n}")
            # Extract graph
            edges = []
            for i in range(n):
                for j in range(i + 1, n):
                    var = i * n + j + 1
                    if model[var - 1] > 0:
                        edges.append((i, j))
            print(f"  Edges: {edges}")
            return edges
        else:
            print(f"  UNSAT: No counterexample for n={n}")
            if emit_drat:
                proof = solver.get_drat_proof()
                print(f"  DRAT proof length: {len(proof)}")
            return None


def main():
    parser = argparse.ArgumentParser(description='Erdos #64 SAT Solver')
    parser.add_argument('--n', type=int, default=10, help='Number of vertices')
    parser.add_argument('--max-k', type=int, default=3, help='Max k for 2^k cycles')
    parser.add_argument('--drat', action='store_true', help='Emit DRAT proof')
    parser.add_argument('--range', type=str, help='Range of n values (e.g., "10-16")')
    args = parser.parse_args()

    if args.range:
        start, end = map(int, args.range.split('-'))
        for n in range(start, end + 1):
            print(f"\n{'='*60}")
            print(f"Testing n={n}")
            print(f"{'='*60}")
            solve_erdos64(n, args.max_k, args.drat)
    else:
        solve_erdos64(args.n, args.max_k, args.drat)


if __name__ == '__main__':
    main()