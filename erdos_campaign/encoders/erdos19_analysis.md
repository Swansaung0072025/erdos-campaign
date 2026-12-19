#!/usr/bin/env python3
"""
Erdős Problem #19 Encoder: Chromatic Number of Edge-Disjoint K_n Union

If G is an edge-disjoint union of n copies of K_n, is chi(G) = n?
Prize: $500 (decidable)

Approach: SAT encoding for small n
- Vertices: n^2 (each K_n has n vertices, n copies, edge-disjoint)
- Wait, that's not right. Let me think...

Actually: G is formed by taking n copies of K_n that are edge-disjoint.
The union has n * n(n-1)/2 = n^2(n-1)/2 edges.
Total vertices could be as few as n (if all K_n share same vertices) or up to n^2.

The question: is chi(G) = n?

For small n, we can encode:
- Vertices: V = n * n = n^2 (each copy has its own n vertices)
- Edges: For each copy i, all edges between its n vertices
- Edge-disjointness: automatic since copies have disjoint vertex sets
- Wait, if vertex sets are disjoint, then G is just n disconnected K_n components
- Then chi(G) = n (each K_n needs n colors, and they're disconnected so colors can be reused)

The problem must mean: edge-disjoint union on the SAME vertex set!
- n copies of K_n on the same n vertices, edge-disjoint
- This means partitioning the edges of K_n into n copies of K_n... but K_n only has n(n-1)/2 edges
- n copies would need n * n(n-1)/2 edges, but K_n only has n(n-1)/2 total edges
- So this only works if n=1

Wait, I'm misunderstanding. Let me re-read.

"If G is an edge-disjoint union of n copies of K_n, then is chi(G) = n?"

Edge-disjoint union means: take n graphs each isomorphic to K_n, their vertex sets may overlap,
but their edge sets are pairwise disjoint.

So G has some vertex set V. We have n subgraphs G_1, ..., G_n, each isomorphic to K_n.
For each i, G_i is a K_n on some n vertices from V.
Edge sets E(G_i) are pairwise disjoint.

What is the minimum number of vertices V needs to have?
Each K_n has n(n-1)/2 edges. Total edges = n * n(n-1)/2 = n^2(n-1)/2.
Maximum edges on |V| vertices = |V|(|V|-1)/2.
So |V|(|V|-1)/2 >= n^2(n-1)/2 => |V| approx n^(3/2).

For n=3: 3 copies of K_3 = 3*3 = 9 edges. |V|=5 gives 10 edges, |V|=4 gives 6 edges.
So |V| >= 5 for n=3.

This is getting complicated. Let me look up the problem.

Actually, this is a known problem. The question is about the chromatic number of graphs
that can be decomposed into n edge-disjoint copies of K_n.

Let me encode for small n:
- n=2: 2 copies of K_2 (just edges). G = 2 disjoint edges. chi(G) = 2. True.
- n=3: 3 copies of K_3 (triangles), edge-disjoint. Can we embed 3 triangles edge-disjointly?
  Need at least 5 vertices (3*3=9 edges, K_5 has 10 edges).
  On 5 vertices, can we place 3 edge-disjoint triangles?
  K_5 has 10 edges. 3 triangles = 9 edges. Leaves 1 edge.
  Chromatic number of K_5 minus 1 edge = 4? No, K_5 minus edge is still chi=5?
  Actually K_5 minus any edge still needs 5 colors? No, K_5 is 5-chromatic.
  Wait, K_5 has chi=5. But we only have 9 edges, not all 10.
  A graph with 9 edges on 5 vertices... could be K_5 minus edge. chi = 5? No, K_5 minus edge is still not 4-colorable? Actually K_5 minus edge is 4-colorable?
  Let me think: K_5 minus one edge. Vertices a,b,c,d,e. Remove edge ab.
  Color a=1, b=1, c=2, d=3, e=4. This works! So chi = 4.
  But we need chi = 3? The conjecture is chi(G) = n = 3.
  So we need a graph with chi=3 that contains 3 edge-disjoint triangles.
  
  On 5 vertices, 3 edge-disjoint triangles... is that possible?
  Each triangle uses 3 edges. 3 triangles = 9 edges. On 5 vertices, K_5 has 10 edges.
  The complement of the 3 triangles is 1 edge.
  So the graph is K_5 minus one edge. chi = 4 != 3. So n=3 would be a counterexample?
  
  Wait, but the problem says "edge-disjoint union of n copies of K_n".
  The vertex set V can be larger! We don't have to use exactly the minimum vertices.
  
  For n=3, we can use 6 vertices: two disjoint K_3's? No, need 3 copies.
  Actually, we can have the 3 triangles on 6 vertices, sharing vertices in some way.
  The question is: for ANY such graph G, is chi(G) = n?
  
  This is a complex combinatorial problem. Let me just encode the search for counterexamples.
"""

# For now, this is a placeholder. The problem needs more careful analysis.
# Let me focus on the more clearly defined problems first.