#!/usr/bin/env python3
"""
Erdős Problem #77: Ramsey Growth Rate

Problem: Determine the growth rate of Ramsey numbers R(k, k).
Prize: $250

Specifically: What is the asymptotic behavior of R(k, k)?
Known: R(k, k) = 2^{Θ(k)} (Erdős-Szekeres upper bound, Erdős lower bound)
Prize: For determining the exact constant in the exponent, or proving R(k,k) ≤ c^k for some c < 4.

Actually, let me check the exact problem statement.

From Erdős problems database:
#77: "Let R(k) be the Ramsey number R(k,k). Determine the growth rate of R(k)."
Prize: $250

This is about the asymptotic growth of the diagonal Ramsey number R(k,k).
Current bounds:
- Lower bound: R(k,k) ≥ (1+o(1)) (k / e√2) 2^{k/2} (Erdős 1947, improved by Spencer)
- Upper bound: R(k,k) ≤ 4^k (Erdős-Szekeres 1935), improved to (4+o(1))^k, then (4-ε)^k

The prize is for determining the exact asymptotic growth, i.e., finding c such that R(k,k) = c^{k+o(k)}.

This is a theoretical/analytic problem, not directly SAT-solvable.
However, we can use SAT to compute exact R(k,k) for small k and look for patterns.

Known exact values:
R(1,1)=1, R(2,2)=2, R(3,3)=6, R(4,4)=18
R(5,5) is between 43 and 48 (current best bounds)

SAT can be used to find lower bounds by searching for K_k-free graphs on n vertices with no independent set of size k.

Let me create a SAT encoder for R(k,k).
"""

from pysat.solvers import Solver
from pysat.formula import CNF
import itertools
import argparse


def encode_ramsey_kk(n, k):
    """
    Encode: Graph on n vertices with NO K_k AND NO independent set of size k.
    If SAT, then R(k,k) > n.
    If UNSAT, then R(k,k) <= n.
    """
    cnf = CNF()
    
    def edge_var(i, j):
        if i > j:
            i, j = j, i
        return i * (n - 1) - i * (i - 1) // 2 + j
    
    # 1. No K_k (clique of size k)
    for subset in itertools.combinations(range(n), k):
        # At least one missing edge: OR over all edges in subset of NOT edge
        clause = []
        for i, j in itertools.combinations(subset, 2):
            clause.append(-edge_var(i, j))
        cnf.append(clause)
    
    # 2. No independent set of size k
    for subset in itertools.combinations(range(n), k):
        # At least one edge present
        clause = []
        for i, j in itertools.combinations(subset, 2):
            clause.append(edge_var(i, j))
        cnf.append(clause)
    
    return cnf


def check_ramsey_kk(n, k):
    """Check if R(k,k) > n."""
    cnf = encode_ramsey_kk(n, k)
    print(f"R({k},{k}) > {n}? vars={cnf.nv}, clauses={len(cnf.clauses)}")
    
    with Solver(name='cadical153', bootstrap_with=cnf) as solver:
        if solver.solve():
            model = solver.get_model()
            print(f"  SAT! R({k},{k}) > {n}")
            edges = []
            for i in range(n):
                for j in range(i+1, n):
                    var = i * (n - 1) - i * (i - 1) // 2 + j
                    if model[var - 1] > 0:
                        edges.append((i, j))
            return True, edges
        else:
            print(f"  UNSAT: R({k},{k}) <= {n}")
            return False, None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=6)
    parser.add_argument('--k', type=int, default=3)
    args = parser.parse_args()
    
    check_ramsey_kk(args.n, args.k)


if __name__ == '__main__':
    main()