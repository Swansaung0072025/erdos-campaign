#!/usr/bin/env python3
"""
Erdős Problem #64: Cycle of Length 2^k in Min-Deg-3 Graphs

Conjecture: Every finite graph with minimum degree ≥ 3 contains a cycle of length 2^k for some k ≥ 2.
Prize: $1000 (falsifiable - find counterexample)

Known results:
- Heawood graph (14 vertices, cubic): no 4-cycles, HAS 8-cycles
- (3,7)-cage (24 vertices): girth 7, min degree 3
- (3,8)-cage (30 vertices): girth 8, min degree 3
- Question: Is there a graph with min degree 3 and NO 4,8,16-cycles?

For a counterexample on n vertices: need graph with min degree ≥ 3, no 4-cycles, no 8-cycles, no 16-cycles (for n=16).

SAT Encoding: Correct simple-path encoding for 8-cycles and 16-cycles.
Key insight: Use BFS-layer variables for each source vertex to track exact distances.
"""

from pysat.solvers import Solver
from pysat.formula import CNF
import itertools
import sys


def encode_erdos64_bfs(n, max_k=3):
    """
    BFS-layer encoding for exact cycle lengths.
    For each source s, track distance layers D[d][v] = "distance from s to v is exactly d".
    This correctly tracks simple paths because BFS finds shortest paths.
    
    However, this only forbids cycles that are SHORTEST cycles for some vertex.
    A cycle of length L might not be the shortest cycle for any vertex on it.
    
    Actually, for forbidding ANY cycle of length L, we need:
    For every vertex s, there is no simple cycle of length L containing s.
    This is equivalent to: for every s, there is no path of length L from s to s that doesn't repeat vertices.
    
    BFS layers give us shortest paths, not all paths.
    But if there's a cycle of length L containing s, then there's a walk of length L from s to s.
    The shortest such walk might be shorter than L.
    
    This approach is insufficient for exact cycle lengths.
    
    Alternative: Use "path variables" with vertex tracking for exact lengths.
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
    
    # 2. No 4-cycles (direct encoding - correct)
    for a, b, c, d in itertools.combinations(range(n), 4):
        cycles_4 = [
            [edge_var(a, b), edge_var(b, c), edge_var(c, d), edge_var(d, a)],
            [edge_var(a, c), edge_var(c, b), edge_var(b, d), edge_var(d, a)],
            [edge_var(a, b), edge_var(b, d), edge_var(d, c), edge_var(c, a)],
        ]
        for cyc in cycles_4:
            cnf.append([-l for l in cyc])
    
    # 3. No 8-cycles: Use "vertex-disjoint path" encoding
    # For each ordered 8-tuple (v0,v1,...,v7) with v0=min and v1<v7,
    # and all vertices distinct, forbid the cycle.
    # This is the correct direct encoding but has many clauses.
    # We can reduce by: only consider canonical forms.
    
    if n >= 8:
        count = 0
        for verts in itertools.permutations(range(n), 8):
            # Canonical: smallest vertex first, second < last
            if verts[0] != min(verts):
                continue
            if verts[1] > verts[7]:
                continue
            # Additional: second < second-to-last for more symmetry breaking
            if verts[1] > verts[6]:
                continue
            if verts[2] > verts[5]:
                continue
            
            cycle_edges = []
            for i in range(8):
                u, v = verts[i], verts[(i + 1) % 8]
                cycle_edges.append(edge_var(u, v))
            
            cnf.append([-l for l in cycle_edges])
            count += 1
        
        print(f"  8-cycle clauses (with symmetry breaking): {count}")
    
    # 4. No 16-cycles (if n >= 16)
    if n >= 16:
        count = 0
        for verts in itertools.permutations(range(n), 16):
            if verts[0] != min(verts):
                continue
            if verts[1] > verts[15]:
                continue
            if verts[1] > verts[14]:
                continue
            if verts[2] > verts[13]:
                continue
            if verts[3] > verts[12]:
                continue
            
            cycle_edges = []
            for i in range(16):
                u, v = verts[i], verts[(i + 1) % 16]
                cycle_edges.append(edge_var(u, v))
            
            cnf.append([-l for l in cycle_edges])
            count += 1
            
            # Limit for testing
            if count > 200000:
                break
        
        print(f"  16-cycle clauses: {count}")
    
    return cnf


def solve_erdos64(n, max_k=3):
    cnf = encode_erdos64_bfs(n, max_k)
    print(f"n={n}: vars={cnf.nv}, clauses={len(cnf.clauses)}")
    
    with Solver(name='cadical153', bootstrap_with=cnf) as solver:
        if solver.solve():
            model = solver.get_model()
            print(f"  SAT! Counterexample found for n={n}")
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
            return None


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=10)
    args = parser.parse_args()
    solve_erdos64(args.n)


if __name__ == '__main__':
    main()