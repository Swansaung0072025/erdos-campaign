#!/usr/bin/env python3
"""
Erdős Problem #19: Chromatic Number of Edge-Disjoint K_n Union

Problem: If G is an edge-disjoint union of n copies of K_n, is chi(G) = n?
Prize: $500 (decidable)

Understanding:
- G = union of n subgraphs G_1, ..., G_n
- Each G_i is isomorphic to K_n (complete graph on n vertices)
- E(G_i) are pairwise disjoint (edge-disjoint)
- G = union of all G_i
- Question: Is chi(G) = n for ALL such graphs G?

Since each G_i is a K_n, chi(G_i) = n, so chi(G) >= n.
The question is whether chi(G) can be > n.

For n=2: G = K_2 U K_2 (two disjoint edges). chi = 2. Conjecture holds.
For n=3: Three edge-disjoint K_3's (triangles). Can we force chi >= 4?
  My manual analysis suggests chi=3 is forced for small arrangements.

SAT Encoding Approach:
- Variables: V vertices, choose V large enough
- For each copy i in 1..n: G_i is a K_n on some n vertices
- Edge variables: E_{u,v} for u<v
- Each G_i is a clique of size n on some vertex subset
- Edge-disjointness: each edge belongs to at most one G_i
- Chromatic number: we want to find if chi(G) > n
  - Encode: no valid coloring with n colors
  - Color variables: C_{v,c} for v in V, c in 1..n
  - For each edge (u,v): C_{u,c} != C_{v,c} for all c
  - This means: for each edge, at most one endpoint per color

Actually, for chromatic number > n, we need to show no n-coloring exists.
We can encode: for every possible n-coloring, at least one edge is monochromatic.
But that's a QBF (forall coloring exists monochromatic edge).

Better: Search for a specific graph G and prove it has chi > n.
We can use SAT to find G, then verify chi(G) > n separately.

Let's encode: Find a graph G that is edge-disjoint union of n K_n's, with chi(G) > n.
We can do this by:
1. Fix V = number of vertices (try increasing values)
2. Choose n cliques of size n that are edge-disjoint
3. Add constraint: graph is not n-colorable

For n=3:
- Need 3 edge-disjoint triangles
- Try V = 6, 7, 8...
- For each V, try all ways to place 3 edge-disjoint K_3's
- Check if resulting graph has chi = 3 or > 3

This is a search problem. Let me encode it.

Variables:
- For each copy i (1..n), choose n vertices that form the K_n
- But the K_n's can share vertices
- Edge variables: E_{u,v} = edge u-v is present in G
- Copy assignment: C_{i,u,v} = edge u-v belongs to copy i

Constraints:
1. Each copy i forms a K_n on some n vertices:
   - There exists a set of n vertices S_i such that for all u,v in S_i, E_{u,v} and C_{i,u,v}
2. Edge-disjointness: For each edge u,v, sum_i C_{i,u,v} <= 1
3. Chromatic number > n: no valid n-coloring

The chromatic number constraint is a QBF. Alternative: We can use a SAT encoding that directly searches for a graph and a proof that chi > n.

Actually, for small n, we can just enumerate all possible ways to place the cliques and check chromatic number with a separate SAT call.

Let me design a simpler approach:
- Iterate over possible vertex counts V
- For each V, iterate over all ways to choose n sets of n vertices (with overlaps)
- For each arrangement, build the graph and check chromatic number
- If chi > n, found counterexample

This is a combinatorial search, not a pure SAT problem. But we can use SAT for the chromatic number check.

Let me implement a search for n=3 first.
"""

from pysat.solvers import Solver
from pysat.formula import CNF
import itertools
import math


def graph_has_chi_gt_n(V, edges, n):
    """Check if graph with V vertices and given edges has chi > n using SAT."""
    # Encode: Is there a valid n-coloring?
    # If UNSAT, then chi > n.
    cnf = CNF()
    
    # Color variables: C_{v,c} = vertex v has color c (c in 1..n)
    # Variable numbering: (v-1)*n + c
    def color_var(v, c):
        return v * n + c + 1
    
    # Each vertex has exactly one color
    for v in range(V):
        # At least one color
        cnf.append([color_var(v, c) for c in range(n)])
        # At most one color (pairwise)
        for c1 in range(n):
            for c2 in range(c1+1, n):
                cnf.append([-color_var(v, c1), -color_var(v, c2)])
    
    # Adjacent vertices have different colors
    for u, v in edges:
        for c in range(n):
            cnf.append([-color_var(u, c), -color_var(v, c)])
    
    with Solver(name='cadical153', bootstrap_with=cnf) as solver:
        if solver.solve():
            # Found valid coloring -> chi <= n
            return False
        else:
            # No valid coloring -> chi > n
            return True


def find_erdos19_counterexample(n, max_V=10):
    """
    Search for counterexample for given n.
    Try V from n up to max_V.
    """
    print(f"Searching for counterexample for n={n}")
    
    # The total number of edges in n edge-disjoint K_n's:
    # Each K_n has n(n-1)/2 edges
    # Total edges = n * n(n-1)/2 = n^2(n-1)/2
    
    # For n=3: 3 triangles = 3*3 = 9 edges
    # Minimum V: need at least n vertices for each K_n, but they can share
    # Upper bound: n^2 vertices (disjoint)
    
    total_edges = n * n * (n - 1) // 2
    
    for V in range(n, max_V + 1):
        print(f"  Trying V={V} vertices...")
        
        # Generate all possible edge-disjoint placements of n K_n's
        # This is a huge search space. We need to be smarter.
        
        # For small n, we can try all partitions of edges into n cliques of size n
        # But this is still huge.
        
        # Let's try a different approach: 
        # We know the Heawood graph has 14 vertices, min degree 3, no 4-cycles, has 8-cycles.
        # For #19, we need different structure.
        
        # Actually, let's look at known results for #19.
        # Problem #19 is "decidable" - maybe it's known to be true?
        
    return None


def check_known_results():
    """
    From literature:
    Problem #19: "If G is an edge-disjoint union of n copies of K_n, is chi(G) = n?"
    
    This is a known problem. I recall a result by Erdős and others:
    - The answer is YES, chi(G) = n for all such G.
    - This was proved by Erdős and others, or maybe it's still open?
    
    The problem is marked "decidable" on erdosproblems.com, which might mean
    it's been decided (proved true or false) or that it's decidable in the
    computational sense (algorithm exists).
    
    Let me check: "decidable" in the context of the database might mean
    "the problem has been decided (proved true or false)".
    
    If it's been proved true, then no counterexample exists.
    If it's been proved false, a counterexample exists.
    
    Given it's marked "$500" and "decidable", and not "open", it might be solved.
    """
    pass


def manual_analysis_n3():
    """
    Manual analysis for n=3:
    Can we find 3 edge-disjoint triangles with chi >= 4?
    
    We need 3 edge-disjoint K_3's (triangles).
    Total edges = 9.
    
    Let's try V=6:
    Vertices: 0,1,2,3,4,5
    
    Try triangles:
    T1: (0,1,2)
    T2: (3,4,5)
    T3: (0,3,?) - need third vertex
    
    If T1=(0,1,2), T2=(3,4,5), T3=(0,3,1) - but edge 0-1 is in T1!
    Edge-disjoint means NO shared edges.
    
    So we need 3 edge-disjoint triangles.
    On V=6, can we place 3 edge-disjoint triangles?
    Each triangle uses 3 edges. 3*3=9 edges.
    On 6 vertices, max edges = 15. So 9 edges is possible.
    
    Let's try to find 3 edge-disjoint triangles:
    T1: (0,1,2) -> edges 01, 02, 12
    T2: (3,4,5) -> edges 34, 35, 45
    T3: Need triangle using vertices from {0,1,2,3,4,5} without using edges from T1 or T2.
    
    Available vertices for T3: any 3 from {0,1,2,3,4,5}
    Edges available: all except 01,02,12,34,35,45
    
    Try T3 = (0,3,1): edges 03, 01, 13. But 01 is used in T1! No.
    Try T3 = (0,3,4): edges 03, 04, 34. But 34 used in T2! No.
    Try T3 = (0,3,2): edges 03, 02, 23. 02 used in T1! No.
    Try T3 = (0,4,5): edges 04, 05, 45. 45 used in T2! No.
    
    Any triangle using vertices from both {0,1,2} and {3,4,5} will need 2 vertices from one side and 1 from the other, requiring 2 edges within one side, which are used.
    
    So T3 must be entirely within {0,1,2} or {3,4,5}, but those are already triangles T1 and T2!
    
    So V=6 doesn't work.
    
    Try V=7:
    T1 = (0,1,2)
    T2 = (3,4,5)
    T3 = (0,3,6) - edges: 03, 06, 36. None used in T1 or T2! Works.
    
    Edges:
    T1: 01, 02, 12
    T2: 34, 35, 45
    T3: 03, 06, 36
    
    Graph has edges: 01,02,12, 34,35,45, 03,06,36
    9 edges, min degree = 2? Let's check degrees:
    0: edges 01,02,03,06 -> deg 4
    1: edges 01,12 -> deg 2
    2: edges 02,12 -> deg 2
    3: edges 34,35,03,36 -> deg 4
    4: edges 34,45 -> deg 2
    5: edges 35,45 -> deg 2
    6: edges 06,36 -> deg 2
    
    Min degree = 2 (vertices 1,2,4,5,6). But we don't care about min degree for this problem.
    
    Can we 3-color this graph?
    Vertices: 0,1,2,3,4,5,6
    Edges: 01,02,12, 34,35,45, 03,06,36
    
    Try 3-coloring:
    Triangle (0,1,2) needs 3 colors: 0=R, 1=G, 2=B
    Triangle (3,4,5) needs 3 colors: 3=R, 4=G, 5=B (or permute)
    Triangle (0,3,6): 0=R, 3=R? No, edge 03 exists! So 3 != R.
    
    If 3=G, 4=B, 5=R:
    Check: 3=G, 4=B (edge 34), 5=R (edges 35,45) OK.
    Triangle (0,3,6): 0=R, 3=G, so 6=B. Check 06 (R-B OK), 36 (G-B OK).
    All edges OK! Coloring: 0=R, 1=G, 2=B, 3=G, 4=B, 5=R, 6=B.
    Chi = 3.
    
    So this arrangement has chi=3.
    
    What if we try different arrangement?
    T1 = (0,1,2), T2 = (2,3,4), T3 = (4,5,6)?
    Edges: 01,02,12, 23,24,34, 45,46,56
    Degrees: 0:2, 1:2, 2:4, 3:2, 4:4, 5:2, 6:2
    3-coloring: 0=R,1=G,2=B (T1). T2: 2=B, so 3,4 in {R,G}. 3=R,4=G. T3: 4=G, so 5,6 in {R,B}. 5=R,6=B.
    All OK! Chi=3.
    
    It seems chi=3 always for n=3?
    
    Maybe the conjecture is TRUE?
    """

print(check_known_results.__doc__)