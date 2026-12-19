#!/usr/bin/env python3
"""
Erdős Problem #99: Distinct Distances

Problem: Let f(n) be the minimum number of distinct distances determined by n points in the plane.
Prize: $100

Erdős conjecture: f(n) = n / sqrt(log n) (up to constant factors)
Guth-Katz (2015): f(n) = Omega(n / log n)
Current best lower bound: Omega(n / log n)

This is an asymptotic problem. SAT can be used to find exact minimum distinct distances for small n.

SAT Encoding: For given n points in general position on integer grid, count distinct distances.
We want to minimize the number of distinct distances.
"""
from pysat.solvers import Solver
from pysat.formula import CNF
from pysat.card import CardEnc
import itertools
import math
import argparse


def encode_distinct_distances(n_points, grid_size, max_distinct):
    """
    Encode: n points on grid_size x grid_size integer grid with at most max_distinct distinct distances.
    
    Variables:
    - X_{p,x} = point p has x-coordinate x
    - Y_{p,y} = point p has y-coordinate y
    - D_{i,j,d} = distance between point i and j is d
    
    This is complex. Let's use a simpler approach:
    - Precompute all possible distances on the grid
    - For each pair of points, assign a distance value
    - Enforce that the number of distinct distances <= max_distinct
    """
    pass


def brute_force_distinct(n, grid_size):
    """Brute force search for small n."""
    from itertools import combinations, product
    
    points = list(product(range(grid_size), repeat=2))
    
    best = n * (n - 1) // 2
    best_config = None
    
    for combo in combinations(points, n):
        # Check general position (no 3 collinear)
        ok = True
        for a, b, c in itertools.combinations(combo, 3):
            x1, y1 = a
            x2, y2 = b
            x3, y3 = c
            if (x2 - x1) * (y3 - y1) == (x3 - x1) * (y2 - y1):
                ok = False
                break
        if not ok:
            continue
        
        # Count distinct distances
        dists = set()
        for (x1, y1), (x2, y2) in itertools.combinations(combo, 2):
            d2 = (x1 - x2)**2 + (y1 - y2)**2
            dists.add(d2)
        
        if len(dists) < best:
            best = len(dists)
            best_config = combo
            print(f"New best: {best} distances: {combo}")
    
    return best, best_config


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=5)
    parser.add_argument('--grid', type=int, default=4)
    args = parser.parse_args()
    
    brute_force_distinct(args.n, args.grid)


if __name__ == '__main__':
    main()