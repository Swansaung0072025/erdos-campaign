#!/usr/bin/env python3
"""
Erdős Problem #19: Chromatic Number of Edge-Disjoint K_n Union

Verification encoder for small n.
Checks if there exists a graph G that is an edge-disjoint union of n copies of K_n
with χ(G) > n.

For small n, we can enumerate all ways to place n edge-disjoint K_n's.
"""

from pysat.solvers import Solver
from pysat.formula import CNF
import itertools
import sys


def graph_has_chi_gt_n(V, edges, n):
    """Check if graph has χ > n (no valid n-coloring). Returns True if χ > n."""
    cnf = CNF()
    
    def color_var(v, c):
        return v * n + c + 1
    
    # Each vertex has exactly one color
    for v in range(V):
        cnf.append([color_var(v, c) for c in range(n)])
        for c1 in range(n):
            for c2 in range(c1+1, n):
                cnf.append([-color_var(v, c1), -color_var(v, c2)])
    
    # Adjacent vertices have different colors
    for u, v in edges:
        for c in range(n):
            cnf.append([-color_var(u, c), -color_var(v, c)])
    
    with Solver(name='cadical153', bootstrap_with=cnf) as solver:
        return not solver.solve()  # True if UNSAT (no valid coloring -> χ > n)


def find_erdos19_counterexample(n, max_V=10):
    """
    Search for counterexample for given n.
    Returns (V, edges) if found, else None.
    """
    print(f"Searching for n={n} counterexample...")
    
    total_edges = n * n * (n - 1) // 2
    all_vertices = list(range(max_V))
    
    # For each V, try all ways to place n edge-disjoint K_n's
    for V in range(n, max_V + 1):
        print(f"  Trying V={V}...")
        
        # We need to choose n subsets of size n from V vertices
        # Each subset forms a K_n
        # The edge sets must be disjoint
        
        # This is a huge search space. Let's be smarter.
        # For n=3, we can try all combinations of 3 triangles.
        
        if n == 3:
            # Try all ways to place 3 edge-disjoint triangles
            all_triangles = list(itertools.combinations(range(V), 3))
            
            for t1, t2, t3 in itertools.combinations(all_triangles, 3):
                # Check edge-disjointness
                edges1 = list(itertools.combinations(t1, 2))
                edges2 = list(itertools.combinations(t2, 2))
                edges3 = list(itertools.combinations(t3, 2))
                
                all_edges = set(edges1 + edges2 + edges3)
                if len(all_edges) != 9:
                    continue  # Not edge-disjoint
                
                # Check chromatic number
                if graph_has_chi_gt_n(V, all_edges, 3):
                    print(f"  FOUND counterexample! V={V}")
                    print(f"  Triangles: {t1}, {t2}, {t3}")
                    print(f"  Edges: {all_edges}")
                    return V, all_edges
            
            print(f"  No counterexample for V={V}")
    
    return None


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=3)
    parser.add_argument('--max-v', type=int, default=8)
    args = parser.parse_args()
    
    result = find_erdos19_counterexample(args.n, args.max_v)
    if result:
        print(f"COUNTEREXAMPLE FOUND: {result}")
    else:
        print(f"No counterexample found for n={args.n}")


if __name__ == '__main__':
    main()