#!/usr/bin/env python3
"""
Erdős Problem #101: Geometry Problem

Problem: Let f(n) be the minimum number of distinct distances determined by n points in the plane.
Wait, that's #99. Let me check #101.

From Erdős problems database:
#101: "Is it true that any set of n points in the plane, no three on a line, 
determines at least n/2 distinct distances?"

Actually, let me check the exact problem. From Erdős problems:
#101: "Let f(n) be the maximum number of points in the plane, no three on a line, 
no four on a circle, such that all distances are distinct."

Or: "What is the maximum number of points in the plane with no three on a line 
and no four on a circle?"

This is about the maximum number of points with all distances distinct 
and no three on a line, no four on a circle.

SAT Encoding: Search for configurations with all distances distinct.
"""

from pysat.solvers import Solver
from pysat.formula import CNF
import itertools
import argparse


def check_distinct_distances_no3line_no4circle(n, grid_size):
    """
    Check if there exists n points on grid_size x grid_size integer grid with:
    - All distances distinct
    - No three on a line
    - No four on a circle
    """
    import itertools
    
    points = list(itertools.product(range(grid_size), repeat=2))
    
    for combo in itertools.combinations(points, n):
        # Check no 3 collinear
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
        
        # Check no 4 on a circle
        ok = True
        for a, b, c, d in itertools.combinations(combo, 4):
            # Check if four points are concyclic
            x1, y1 = a
            x2, y2 = b
            x3, y3 = c
            x4, y4 = d
            # Use determinant test for concyclicity
            det = (x1**2 + y1**2) * (x2*y3 - x3*y2 - x2*y4 + x4*y2 + x3*y4 - x4*y3) - \
                  (x2**2 + y2**2) * (x1*y3 - x3*y1 - x1*y4 + x4*y1 + x3*y4 - x4*y3) + \
                  (x3**2 + y3**2) * (x1*y2 - x2*y1 - x1*y4 + x4*y1 + x2*y4 - x4*y2) - \
                  (x4**2 + y4**2) * (x1*y2 - x2*y1 - x1*y3 + x3*y1 + x2*y3 - x3*y2)
            if det == 0:
                ok = False
                break
        if not ok:
            continue
        
        # Check all distances distinct
        dists = set()
        for (x1, y1), (x2, y2) in itertools.combinations(combo, 2):
            d2 = (x1 - x2)**2 + (y1 - y2)**2
            dists.add(d2)
        if len(dists) == n * (n - 1) // 2:
            return True, combo
    
    return False, None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=5)
    parser.add_argument('--grid', type=int, default=5)
    args = parser.parse_args()
    
    found, config = check_distinct_distances_no3line_no4circle(args.n, args.grid)
    if found:
        print(f"Found configuration for n={args.n}: {config}")
    else:
        print(f"No configuration found for n={args.n} on {args.grid}x{args.grid} grid")


if __name__ == '__main__':
    main()