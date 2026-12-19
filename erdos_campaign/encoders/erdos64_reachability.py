#!/usr/bin/env python3
"""
Erdős Problem #64 Encoder: Cycle of Length 2^k in Min-Deg-3 Graphs (Reachability Encoding)

Does every finite graph with minimum degree >= 3 contain a cycle of length 2^k for some k >= 2?
Prize: $1000 (falsifiable -- find counterexample)

FIXED ENCODING: Use reachability/path variables instead of direct cycle enumeration.
This avoids the clause explosion (1.6M 8-cycle clauses for n=12).

Key idea:
- P^L_{i,j} = there exists a path of length L from i to j
- Cycle of length L exists iff P^L_{i,i} for some i
- Encode path existence recursively: P^1 = adjacency, P^L = P^{L-1} ∘ P^1
- For L=4,8,16: cycle exists iff some P^L_{i,i} is true
- Forbid: for each i, NOT P^L_{i,i}
"""

from pysat.solvers import Solver
from pysat.formula import CNF
from pysat.card import CardEnc
import itertools
import sys
import argparse


def encode_erdos64_reachability(n, max_k=3):
    """
    Encode using reachability variables:
    - E[i,j] = edge between i and j (undirected)
    - R[L][i][j] = path of length L from i to j
    - Forbid cycles of length 2^k: for each i, NOT R[2^k][i][i]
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
        # Use combination encoding: at least 3 = no (n-3) neighbors all non-edges
        from itertools import combinations
        for subset in combinations(neighbors, len(neighbors) - 3):
            cnf.append([l for l in subset])
    
    # 2. No 4-cycles (direct encoding - only 1485 clauses for n=12, manageable)
    for a, b, c, d in itertools.combinations(range(n), 4):
        cycles_4 = [
            [edge_var(a, b), edge_var(b, c), edge_var(c, d), edge_var(d, a)],
            [edge_var(a, c), edge_var(c, b), edge_var(b, d), edge_var(d, a)],
            [edge_var(a, b), edge_var(b, d), edge_var(d, c), edge_var(c, a)],
        ]
        for cyc in cycles_4:
            cnf.append([-l for l in cyc])
    
    # 3. Reachability encoding for longer cycles (8, 16, ...)
    # R[L][i][j] = path of length L from i to j
    # We only need L = 2^k for k=3..max_k (i.e., 8, 16, ...)
    
    # Base: R[1][i][j] = E[i,j] (adjacency)
    # We'll build R[L] incrementally: R[L][i][j] = OR_k (R[L-1][i][k] AND E[k,j])
    
    # For each L = 2, 4, 8, 16, ... up to max needed
    # Actually we only need to forbid L=8,16,... but need intermediate L for composition
    
    # Let's build reachability up to max_cycle = 2^max_k
    max_cycle = 2 ** max_k
    
    # Reachability variables: R[L][i][j] for L=1..max_cycle
    # Variable numbering: after edge variables (n*(n-1)/2)
    edge_count = n * (n - 1) // 2
    r_vars = {}  # (L, i, j) -> var
    
    def r_var(L, i, j):
        key = (L, i, j)
        if key not in r_vars:
            r_vars[key] = edge_count + len(r_vars) + 1
        return r_vars[key]
    
    # Initialize L=1: R[1][i][j] <-> E[i,j]
    for i in range(n):
        for j in range(n):
            if i != j:
                var = r_var(1, i, j)
                evar = edge_var(i, j)
                # R[1][i][j] <-> E[i,j] (two clauses: R -> E, E -> R)
                cnf.append([-var, evar])
                cnf.append([-evar, var])
    
    # Build R[L] for L = 2..max_cycle
    for L in range(2, max_cycle + 1):
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                var = r_var(L, i, j)
                # R[L][i][j] <-> OR_k (R[L-1][i][k] AND E[k][j])
                # Encode: R[L][i][j] -> OR_k (R[L-1][i][k] AND E[k][j])
                # And: (R[L-1][i][k] AND E[k][j]) -> R[L][i][j] for each k
                
                # Forward: for each k, (R[L-1][i][k] AND E[k][j]) -> R[L][i][j]
                for k in range(n):
                    if k != i and k != j:
                        cnf.append([-r_var(L-1, i, k), -edge_var(k, j), var])
                
                # Backward: R[L][i][j] -> OR_k (R[L-1][i][k] AND E[k][j])
                # This is harder. We can use: R[L][i][j] -> (R[L-1][i][k1] AND E[k1][j]) OR ... OR (R[L-1][i][km] AND E[km][j])
                # Tseitin: introduce auxiliary variables for each conjunction
                # Or use standard sequential encoding for disjunction of conjunctions
                # Simpler: R[L][i][j] is true iff there exists k with R[L-1][i][k] and E[k][j]
                # We can enforce: R[L][i][j] -> OR_k (R[L-1][i][k])
                # And for each k: (R[L][i][j] AND R[L-1][i][k]) -> E[k][j]
                # But this is approximate.
                
                # Better: Use standard reachability encoding with Tseitin
                for k in range(n):
                    if k != i and k != j:
                        # Auxiliary: A_{L,i,j,k} = R[L-1][i][k] AND E[k][j]
                        aux = edge_count + len(r_vars) + 1
                        r_vars[(L, i, j, k)] = aux
                        # aux -> R[L-1][i][k]
                        cnf.append([-aux, r_var(L-1, i, k)])
                        # aux -> E[k][j]
                        cnf.append([-aux, edge_var(k, j)])
                        # R[L-1][i][k] AND E[k][j] -> aux
                        cnf.append([-r_var(L-1, i, k), -edge_var(k, j), aux])
                        # aux -> R[L][i][j]
                        cnf.append([-aux, var])
    
    # 4. Forbid cycles of length 2^k for k=2..max_k
    # Forbid 4-cycles: already done directly
    # Forbid 8, 16, ... cycles: for each i, NOT R[L][i][i] where L = 2^k
    for k in range(3, max_k + 1):  # k=3->8, k=4->16, etc.
        L = 2 ** k
        for i in range(n):
            # NOT R[L][i][i]
            cnf.append([-r_var(L, i, i)])
    
    return cnf


def encode_erdos64_simple(n, max_k=3):
    """
    SIMPLER REACHABILITY: Only forbid specific cycle lengths using transitive closure.
    Use a different approach: introduce path variables for exact lengths 4, 8, 16.
    """
    cnf = CNF()
    
    def edge_var(i, j):
        if i > j:
            i, j = j, i
        return i * n + j + 1
    
    edge_count = n * (n - 1) // 2
    
    # 1. Minimum degree >= 3
    for v in range(n):
        neighbors = [edge_var(v, u) for u in range(n) if u != v]
        from itertools import combinations
        for subset in combinations(neighbors, len(neighbors) - 3):
            cnf.append([l for l in subset])
    
    # 2. No 4-cycles (direct)
    for a, b, c, d in itertools.combinations(range(n), 4):
        cycles_4 = [
            [edge_var(a, b), edge_var(b, c), edge_var(c, d), edge_var(d, a)],
            [edge_var(a, c), edge_var(c, b), edge_var(b, d), edge_var(d, a)],
            [edge_var(a, b), edge_var(b, d), edge_var(d, c), edge_var(c, a)],
        ]
        for cyc in cycles_4:
            cnf.append([-l for l in cyc])
    
    # 3. Path variables for exact lengths 8, 16 (avoid 4 since we have direct)
    # P[L][i][j] = simple path of length L from i to j (no repeated vertices)
    # This is complex. Let's use a different approach.
    
    # Alternative: Use BFS-like layered encoding
    # For each vertex s, encode BFS layers up to depth L
    # If we can reach s again at exact distance L, we have a cycle
    
    pass


def encode_erdos64_bfs_layers(n, max_k=3):
    """
    BFS-layer encoding for cycle detection:
    For each source s, introduce variables D[d][v] = distance from s to v is d.
    Cycle of length L exists iff D[L][s] is reachable from some neighbor of s.
    
    This is still complex. Let's try yet another approach.
    """
    pass


def solve_erdos64(n, max_k=3, emit_drat=False):
    """Try the reachability encoding."""
    cnf = encode_erdos64_reachability(n, max_k)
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
            print(f"  Edge count: {len(edges)}")
            # Verify min degree
            deg = [0] * n
            for u, v in edges:
                deg[u] += 1
                deg[v] += 1
            print(f"  Degrees: {deg}")
            print(f"  Min degree: {min(deg)}")
            return model
        else:
            print(f"  UNSAT: No counterexample for n={n}")
            return None


def main():
    parser = argparse.ArgumentParser(description='Erdos #64 SAT Solver (Reachability Encoding)')
    parser.add_argument('--n', type=int, default=10, help='Number of vertices')
    parser.add_argument('--max-k', type=int, default=3, help='Max k for 2^k cycles')
    parser.add_argument('--drat', action='store_true', help='Emit DRAT proof')
    args = parser.parse_args()
    
    solve_erdos64(args.n, args.max_k, args.drat)


if __name__ == '__main__':
    main()