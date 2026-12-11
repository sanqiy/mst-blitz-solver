"""Minimum Spanning Tree solver (Kruskal + union-find).

Reads the single graph file in /input, writes the exact MST total weight
(or -1 when the graph is disconnected) to /output/<id>.out.

Speed notes:
  * The whole input is read as bytes and split once; int() runs in C.
  * Edges are packed into single ints (weight << 34 | u << 17 | v;
    vertices are < 2**17, weights < 2**62), so the built-in sort orders
    plain ints by weight with no key function and no tuple overhead.
  * Union-find uses iterative path halving and union by size, with the
    find steps inlined in the Kruskal loop to avoid call overhead.
  * The loop stops as soon as n - 1 tree edges are taken.
  * All arithmetic is exact Python int (weights reach 2**62 - 1 and the
    total can pass 2**63), never float.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    case_id = names[0][:-3] if names[0].endswith(".in") else names[0]

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    else:
        # Pack each edge into one int: weight << 34 | u << 17 | v.
        # Sorting plain ints orders by weight (then u, then v); the
        # Kruskal loop unpacks each edge as it is processed.
        it = iter(nums)
        next(it)
        next(it)
        edges = [(w << 34) | (u << 17) | v for u, v, w in zip(it, it, it)]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for x in edges:
            v = x & 0x1FFFF
            u = (x >> 17) & 0x1FFFF
            w = x >> 34
            # find(u) with path halving
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            # find(v) with path halving
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                # union by size
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
