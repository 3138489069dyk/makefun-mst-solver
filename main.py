"""Minimum Spanning Tree Blitz - fastest solver.

Reads one graph from stdin and prints the exact total weight of its
minimum spanning tree, or -1 when the graph is not connected.

Input format (one graph):
    n m
    u v w        (m lines, 0-based endpoints, integer weight)

Output: a single integer.

Method: Kruskal's algorithm.
  * Parsing and sorting are pushed into C wherever possible:
    ``bytes.split`` + ``map(int, ...)`` tokenise in C, and sorting
    runs in C. Edges are packed into single ints (weight, u, v bit
    fields) when the vertex count and weight range fit in 63 bits,
    because sorting ints is far faster than sorting tuples; otherwise
    it falls back to sorting (weight, u, v) tuples.
  * The union-find loop is the only Python-level hot loop, written
    with inlined path-halving finds and union by size so it does no
    function calls per edge.
  * Early exits: a single vertex needs weight 0; fewer than n-1 edges
    can never connect the graph.

No third-party imports, no file/network access, no compiled code:
the whole solver is this one pure-Python file, so it runs as-is
under the grader's python3.13 with nothing to install.
"""

import sys


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    ints = list(map(int, data))
    del data
    n = ints[0]
    m = ints[1]

    if n <= 1:
        sys.stdout.write("0")
        return
    if m < n - 1:
        sys.stdout.write("-1")
        return

    # Input lines are "u v w".
    ws = ints[4::3]
    us = ints[2::3]
    vs = ints[3::3]
    del ints

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    # Pack (weight, u, v) into one int when it fits in 63 bits:
    # sorting ints beats sorting tuples by ~2x on dense graphs.
    ubits = max(1, (n - 1).bit_length())
    wmin = min(ws)
    wrange = max(ws) - wmin
    if 2 * ubits + max(1, wrange.bit_length()) <= 63:
        shift = 2 * ubits
        vmask = (1 << ubits) - 1
        packed = [(w - wmin) << shift | u << ubits | v
                  for w, u, v in zip(ws, us, vs)]
        del ws, us, vs
        packed.sort()
        for p in packed:
            w = (p >> shift) + wmin
            u = (p >> ubits) & vmask
            v = p & vmask
            # Find u with path halving (inlined: no call overhead).
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            # Find v with path halving.
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if ru != v:
                # Union by size.
                if size[ru] < size[v]:
                    ru, v = v, ru
                parent[v] = ru
                size[ru] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
    else:
        # Fallback for huge vertex counts or weight ranges.
        edges = list(zip(ws, us, vs))
        del ws, us, vs
        edges.sort()
        for w, u, v in edges:
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if ru != v:
                if size[ru] < size[v]:
                    ru, v = v, ru
                parent[v] = ru
                size[ru] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break

    sys.stdout.write(str(total) if taken == need else "-1")


if __name__ == "__main__":
    solve()
