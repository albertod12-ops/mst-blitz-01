"""Minimum Spanning Tree Blitz: fastest exact MST solver (Python 3.13, stdlib only).

Kruskal with C-level parsing and sorting:
- input parsed with bytes.split() + map(int, ...) (all C-level),
- edges built as (w, u, v) tuples via slicing + zip (C-level, no Python loop),
- sorted by weight with Timsort (C-level),
- union-find with path halving + union by size, early stop at n-1 edges.
Exact Python ints throughout: weights reach 2**62 - 1 and the total can pass
2**63, so no float and no 64-bit truncation anywhere. Loops (u == v) are
rejected by the find (same root) and never enter the tree.
Reads /input/<id>.in, writes the MST total (or -1 if disconnected) to
/output/<id>.out. Exits with os._exit(0) after an unbuffered os.write.
"""
import os
from operator import itemgetter

def main():
    inp = os.listdir('/input')[0]
    out = '/output/' + inp[:-2] + 'out'
    data = open('/input/' + inp, 'rb').read().split()
    nums = list(map(int, data))
    n = nums[0]
    if n == 1:
        fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        os.write(fd, b'0\n')
        os.close(fd)
        os._exit(0)
    m = nums[1]
    if m == 0:
        fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        os.write(fd, b'-1\n')
        os.close(fd)
        os._exit(0)
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]), key=itemgetter(0))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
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
    ans = str(total) if taken == need else '-1'
    fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, (ans + '\n').encode())
    os.close(fd)
    os._exit(0)

main()
