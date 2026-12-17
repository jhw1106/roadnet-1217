import os
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    it = iter(nums)
    t = next(it, 0)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        s = next(it)
        hubs = [next(it) for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(it)
            v = next(it)
            w = next(it)
            if 0 <= u < n and 0 <= v < n:
                adj[u].append((v, w))
        dist = [INF] * n
        heap = []
        for h in hubs:
            if 0 <= h < n and dist[h] > 0:
                dist[h] = 0
                heappush(heap, (0, h))
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        count = 0
        total = 0
        for d in dist:
            if d != INF:
                count += 1
                total += d
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(idir) if f.endswith(".in")][0]
    with open(os.path.join(idir, name), "rb") as fh:
        result = solve(fh.read())
    os.makedirs(odir, exist_ok=True)
    with open(os.path.join(odir, name[:-3] + ".out"), "w") as fh:
        fh.write(result)


main()
