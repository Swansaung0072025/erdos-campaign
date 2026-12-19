#!/usr/bin/env python3
"""
Erdős Problem #85: Ramsey on Sets - Union-Free Families

Problem: Let f(n) be the smallest integer such that any family of f(n) subsets 
of an n-element set contains three sets A, B, C with A ∪ B = C.
Prize: $100

This is about union-free families. A family F of subsets of [n] is union-free
if there are no distinct A, B, C in F with A ∪ B = C.

Maximum size of a union-free family of subsets of [n]:
- Known bounds: 2^{n/2} ≤ max size ≤ 2^n / n
- For n=3: max = 4? (all subsets except those forming unions)
- For n=4: ?

SAT Encoding: Find maximum size of union-free family.
"""
from pysat.solvers import Solver
from pysat.formula import CNF
import itertools
import argparse


def check_union_free(n, m):
    """
    Check if there exists a union-free family of m subsets of [n].
    Uses brute-force for small n,m.
    """
    all_subsets = []
    for mask in range(1 << n):
        subset = frozenset(i for i in range(n) if mask & (1 << i))
        all_subsets.append(subset)
    
    for combo in itertools.combinations(all_subsets, m):
        union_free = True
        for A, B, C in itertools.combinations(combo, 3):
            if A | B == C:
                union_free = False
                break
        if union_free:
            return True, combo
    
    return False, None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=4)
    parser.add_argument('--m', type=int, default=5)
    args = parser.parse_args()
    
    found, family = check_union_free(args.n, args.m)
    if found:
        print(f"Found union-free family of {args.m} subsets of [{args.n}]:")
        for s in family:
            print(f"  {set(s)}")
    else:
        print(f"No union-free family of {args.m} subsets of [{args.n}] exists")


if __name__ == '__main__':
    main()