#!/usr/bin/env python3
"""
Erdős Problem #78: Cochromatic Number

Problem: Determine bounds on the cochromatic number of graphs.
The cochromatic number z(G) is the minimum number of sets in a partition
of V(G) into cliques and independent sets.

Prize: $100

SAT Encoding: For a given graph, find the minimum k such that
V can be partitioned into k sets, each being a clique or independent set.
"""

from pysat.solvers import Solver
from pysat.formula import CNF
from pysat.card import CardEnc
import itertools
import argparse


def encode_cochromatic(G_adj, k):
    """
    Encode: Can graph G be partitioned into k sets, each a clique or independent set?
    
    Variables:
    - P_{v,c} = vertex v in partition c (c in 0..k-1)
    - T_c = type of partition c (0 = clique, 1 = independent set)
    
    Constraints:
    - Each vertex in exactly one partition
    - For each partition c:
      * If T_c = 0 (clique): for all u!=v in c, edge(u,v) must exist
      * If T_c = 1 (independent): for all u!=v in c, edge(u,v) must NOT exist
    """
    cnf = CNF()
    V = len(G_adj)
    
    # Partition assignment variables: P_{v,c} = vertex v in class c
    def p_var(v, c):
        return v * k + c + 1
    
    # Type variables: T_c = 0 (clique) or 1 (independent)
    # Use auxiliary variables for each class type
    type_base = V * k
    def type_var(c):
        return type_base + c + 1
    
    # 1. Each vertex in exactly one partition
    for v in range(V):
        # At least one
        cnf.append([p_var(v, c) for c in range(k)])
        # At most one
        for c1 in range(k):
            for c2 in range(c1+1, k):
                cnf.append([-p_var(v, c1), -p_var(v, c2)])
    
    # 2. Partition type constraints
    for c in range(k):
        t_var = type_var(c)
        
        # For all pairs u,v in same partition c:
        for u in range(V):
            for v in range(u+1, V):
                # If both u and v in c:
                # If T_c = 0 (clique): edge(u,v) must be 1
                # If T_c = 1 (independent): edge(u,v) must be 0
                
                if G_adj[u][v]:  # edge exists
                    # If both in c and T_c=1 (independent): CONFLICT
                    # Not (P_u,c AND P_v,c AND T_c=1)
                    # Encode: Not(P_u,c AND P_v,c AND T_c)
                    # We need to encode T_c=1 as t_var=True
                    cnf.append([-p_var(u, c), -p_var(v, c), -t_var])
                else:  # no edge
                    # If both in c and T_c=0 (clique): CONFLICT
                    # Not (P_u,c AND P_v,c AND T_c=0)
                    # Not(P_u,c AND P_v,c AND NOT t_var)
                    cnf.append([-p_var(u, c), -p_var(v, c), t_var])
    
    return cnf


def min_cochromatic(G_adj, max_k=None):
    """Find minimum cochromatic number using iterative SAT."""
    V = len(G_adj)
    if max_k is None:
        max_k = V
    
    for k in range(1, max_k + 1):
        cnf = encode_cochromatic(G_adj, k)
        with Solver(name='cadical153', bootstrap_with=cnf) as solver:
            if solver.solve():
                model = solver.get_model()
                # Extract partition
                partition = [[] for _ in range(k)]
                for v in range(len(G_adj)):
                    for c in range(k):
                        var = v * k + c + 1
                        if model[var - 1] > 0:
                            partition[c].append(v)
                            break
                return k, partition
    
    return None, None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--graph', type=str, help='Graph file (adjacency matrix)')
    parser.add_argument('--max-k', type=int, default=5)
    args = parser.parse_args()
    
    # For testing, use a simple graph
    # C5 (5-cycle): cochromatic number = 3
    G = [[0,1,0,0,1],
         [1,0,1,0,0],
         [0,1,0,1,0],
         [0,0,1,0,1],
         [1,0,0,1,0]]
    
    print("Testing C5...")
    k, part = min_cochromatic(G, args.max_k)
    print(f"Cochromatic number: {k}")
    print(f"Partition: {part}")


if __name__ == '__main__':
    main()