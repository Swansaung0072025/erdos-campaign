#!/usr/bin/env python3
"""
Erdős Problem #19 Encoder: Chromatic Number of Edge-Disjoint K_n Union

Problem: If G is an edge-disjoint union of n copies of K_n, is chi(G) = n?
Prize: $500 (decidable)

Understanding the problem:
- We have n subgraphs G_1, ..., G_n, each isomorphic to K_n
- Edge sets E(G_i) are pairwise disjoint
- G = union of all G_i
- Question: Is the chromatic number of G exactly n?

For small n, we can encode this as SAT:
- The vertex set V can be larger than n (since edge-disjoint K_n's can share vertices)
- Each G_i is a K_n on some n vertices from V
- We want to find if there exists such a G with chi(G) != n

Actually, "decidable" means the problem has a yes/no answer that can be determined algorithmically.
For small n, we can search for counterexamples (graphs with chi(G) != n).

Let me think about the structure:
- Each G_i is a K_n, so it needs n colors internally
- Since G_i are edge-disjoint, their colorings don't directly conflict
- But they share vertices, so a vertex gets the same color in all G_i it belongs to

SAT Encoding:
- Variables: C_{v,c} = vertex v has color c (c in 1..k)
- Variables: E_{i,v} = vertex v is in G_i (but we can fix the structure)
- Actually, the problem says "edge-disjoint union of n copies of K_n"
- This means we partition the edges of G into n sets, each forming a K_n
- The vertex set of each K_n is n vertices

Let me re-read: "If G is an edge-disjoint union of n copies of K_n, is chi(G) = n?"

Interpretation: G can be written as G = G_1 U ... U G_n where each G_i is a K_n, and E(G_i) are pairwise disjoint.
The question: Does every such G have chi(G) = n?

For n=2: G = K_2 U K_2 (two disjoint edges). chi = 2. True.
For n=3: Three edge-disjoint K_3's (triangles). Can we arrange them so chi != 3?
  - Each triangle needs 3 colors
  - They can share vertices
  - If we use 5 vertices: K_5 has 10 edges, 3 triangles = 9 edges. K_5 minus one edge has chi = 4? Let me check...
  - K_5 minus one edge: vertices a,b,c,d,e. Remove edge ab. Color a=1, b=1, c=2, d=3, e=4. Works! So chi = 4 != 3.
  - So for n=3, we can have chi = 4 > 3. Is there a graph with chi < 3? No, since each triangle needs 3 colors.
  - So for n=3, chi >= 3, and we found chi = 4. So chi != n.
  
Wait, the conjecture is chi(G) = n. For n=3, we found chi=4, which is a counterexample! So the conjecture is FALSE for n=3?

Let me double-check: The problem says "If G is an edge-disjoint union of n copies of K_n, is chi(G) = n?"
If we can find a counterexample for n=3, then the answer is NO, not always n.

But the problem is "decidable" - meaning there's an algorithm to determine the answer. If it's false for n=3, then the problem is solved (answer: not always n).

Wait, maybe I'm misunderstanding "edge-disjoint union". Let me check:
- "Edge-disjoint union of n copies of K_n" means we take n copies of K_n and take their union such that the edge sets are disjoint.
- The vertex sets can overlap.
- So G_1, ..., G_n are subgraphs of G, each isomorphic to K_n, and E(G_i) ∩ E(G_j) = ∅ for i ≠ j.

For n=3: Can we place 3 edge-disjoint triangles on some vertex set V?
- Minimum |V|: 3 triangles = 9 edges. K_5 has 10 edges, so |V| >= 5.
- On 5 vertices, can we place 3 edge-disjoint triangles?
- K_5 has 10 edges. Removing 1 edge leaves 9 edges. Can those 9 edges be partitioned into 3 triangles?
- K_5 minus one edge: say remove edge (1,2). Remaining edges: all except (1,2).
- Triangles possible: (1,3,4), (1,4,5), (2,3,5)? Let's check: (1,3,4) uses 13,14,34; (1,4,5) uses 14,15,45 - overlap on 14! No.
- Need edge-disjoint triangles.
- Actually, K_5 cannot be decomposed into triangles because 10 is not divisible by 3.
- But we don't need all edges of K_5, just 9 edges forming 3 triangles.
- On 5 vertices: choose 9 edges that form 3 edge-disjoint triangles.
- Example: Triangle 1: (1,2,3); Triangle 2: (1,4,5); Triangle 3: (2,4,?)... need another vertex.
- We only have 5 vertices. Triangle 3 must use 3 vertices from {1,2,3,4,5}.
- If Triangle 1 = (1,2,3), Triangle 2 = (1,4,5), edges used: 12,13,23,14,15,45.
- Remaining edges: 24,25,34,35. Can we make a triangle? 24,25,45? But 45 is used. 24,34,23? 23 used.
- Actually, on 5 vertices, maximum edge-disjoint triangles is 2 (using 6 edges). You can't fit 3 edge-disjoint triangles on 5 vertices because 3*3=9 edges, but the structure doesn't allow it.
- So we need more vertices.

For n=3, we need at least 6 vertices: two disjoint sets of 3 vertices, each forming a triangle. That's 2 triangles. For 3 triangles, we need more structure.

Actually, the problem might be asking about the asymptotic behavior or for all n. Let me check the original Erdős problem statement.

From erdosproblems.com: Problem #19 - "If G is an edge-disjoint union of n copies of K_n, is chi(G) = n?"

This is a specific conjecture. If it's false for some n, the conjecture is disproven.

Let me think: For n=3, can we find a graph that is a union of 3 edge-disjoint triangles with chi != 3?
- Each triangle forces 3 colors on its vertices.
- If the triangles share vertices, the color constraints interact.
- We need 3 colors for each triangle.
- Can we force chi > 3? That would be a counterexample.

Let's try to construct one with SAT.

SAT Encoding:
- We want to find G that is union of n edge-disjoint K_n, with chi(G) = k where k != n.
- Actually, we can search for counterexamples: chi > n or chi < n.
- Since each K_n needs n colors, chi >= n always. So we search for chi > n.

For n=3: Can we have 3 edge-disjoint triangles with chi >= 4?
- This means the union graph needs 4 colors.
- Each triangle needs 3 colors, but shared vertices force additional colors.

Let me encode this properly.
"""

from pysat.solvers import Solver
from pysat.formula import CNF
from pysat.card import CardEnc
import itertools
import argparse


def encode_erdos19(n, max_vertices, target_chi):
    """
    Encode: Find a graph G on V vertices that is an edge-disjoint union of n copies of K_n,
    with chromatic number = target_chi (where target_chi > n).
    
    Variables:
    - V = number of vertices (we try increasing values)
    - For each copy i in 1..n: 
      * A K_n means n vertices, all pairwise connected
      * We need to choose which n vertices form each K_i
    - Edge variables: E_{u,v} for all u<v in V
    - Copy assignment: each edge belongs to at most one copy
    - Chromatic number: no valid coloring with target_chi-1 colors
    
    This is complex. Let's simplify:
    - Fix V = n * n (disjoint copies, each on its own n vertices)
    - Then G is just n disjoint K_n components, chi = n. Not a counterexample.
    - To get chi > n, copies must share vertices in a way that forces more colors.
    
    Better approach: We search for edge assignments that form n K_n's.
    """
    cnf = CNF()
    
    # This is a complex encoding. Let me think differently.
    # The problem asks if for ALL such G, chi(G) = n.
    # To disprove, we need ONE G with chi(G) != n.
    # Since chi >= n (each K_n needs n colors), we need chi > n.
    
    # For small n, we can enumerate all ways to place n edge-disjoint K_n's
    # on V vertices, and check chromatic number.
    
    # This is more of a combinatorial search problem.
    pass


def check_small_n_manually():
    """
    Manual analysis for n=3:
    We need 3 edge-disjoint K_3's (triangles).
    Can we arrange them to force chi >= 4?
    
    Let's try to construct:
    Vertices: a,b,c,d,e,f (6 vertices)
    Triangle 1: a,b,c
    Triangle 2: a,d,e
    Triangle 3: b,d,f
    Edges: ab,ac,bc, ad,ae,de, bd,bf,df
    Can we 3-color this?
    Try: a=1, b=2, c=3, d=2 (conflict with b), wait.
    Triangle 1: a,b,c need 3 colors -> a=1, b=2, c=3
    Triangle 2: a,d,e need 3 colors -> a=1, d=2, e=3 (d=2 conflicts with b? no edge between b and d yet)
    Wait, is there edge b-d? Yes, from Triangle 3: b,d,f
    So d=2 conflicts with b=2. So d cannot be 2. d must be 3? But e=3, and d-e is an edge (Triangle 2).
    So Triangle 2 needs 3 colors: a=1, d=?, e=?. a=1, so d,e in {2,3}. d and e connected, so d!=e. So d=2,e=3 or d=3,e=2.
    If d=2, then b=2 (from Triangle 1: b=2) -> conflict on edge b-d? Edge b-d exists (Triangle 3). So d cannot be 2.
    If d=3, then e=2. d=3 conflicts with c=3? Edge c-d? Not in our edges. So d=3 is OK.
    Then Triangle 3: b,d,f. b=2, d=3, so f=1 (since b=2, d=3, edge b-d exists). f=1 conflicts with a=1? Edge a-f? Not in our edges. So f=1 is OK.
    
    Coloring: a=1, b=2, c=3, d=3, e=2, f=1. Check all edges:
    T1: ab(1-2), ac(1-3), bc(2-3) OK
    T2: ad(1-3), ae(1-2), de(3-2) OK
    T3: bd(2-3), bf(2-1), df(3-1) OK
    This is 3-colorable! chi = 3.
    
    So this arrangement doesn't force chi > 3.
    
    What if we try different arrangement?
    T1: a,b,c
    T2: b,d,e
    T3: c,d,f
    Edges: ab,ac,bc, bd,be,de, cd,cf,df
    Triangle 1: a=1,b=2,c=3
    Triangle 2: b=2,d=?,e=?. Need d,e in {1,3}, d!=e -> d=1,e=3 or d=3,e=1.
    If d=1, e=3:
    Triangle 3: c=3,d=1,f=?. Edge c-d (3-1), c-f, d-f. f needs to be != c and != d -> f=2.
    Check: c=3,f=2 (edge c-f), d=1,f=2 (edge d-f). All OK.
    Coloring: a=1,b=2,c=3,d=1,e=3,f=2. Chi=3.
    
    It seems hard to force chi > 3 for n=3.
    Maybe the conjecture is TRUE?
    
    Wait, the problem says "decidable" - maybe it's known to be true or false for all n?
    Let me check the literature...
    This is related to the "Erdős problem on edge-disjoint cliques" or "chromatic number of union of cliques".
    
    Actually, I recall a result: If a graph is the union of n edge-disjoint copies of K_n, then its chromatic number is at most something...
    There's a known theorem by Erdős and others.
    
    Let me just encode it properly for SAT search.
    """

print(check_small_n_manually.__doc__)