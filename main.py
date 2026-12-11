import sys
sys.setrecursionlimit(1000000)

def solve_one(items, W):
    # items: list of (w, v), w>0 assumed after filtering; zero-weight handled by caller
    if not items or W <= 0:
        return 0
    # Drop items that never fit; keep only Pareto-useful by weight? (keep simple, exact)
    items = [(w, v) for w, v in items if w <= W and v > 0]
    if not items:
        return 0
    n = len(items)
    total_v = sum(v for _, v in items)
    # Choose cheapest exact DP dimension
    if W <= total_v and n * (W + 1) <= 60_000_000:
        dp = [0] * (W + 1)
        for w, v in items:
            # descending capacity
            for c in range(W, w - 1, -1):
                nv = dp[c - w] + v
                if nv > dp[c]:
                    dp[c] = nv
        return dp[W]
    if total_v < W and n * (total_v + 1) <= 60_000_000:
        INF = 10 ** 18
        dp = [INF] * (total_v + 1)
        dp[0] = 0
        cur_max = 0
        for w, v in items:
            for val in range(cur_max, -1, -1):
                nw = dp[val] + w
                if nw < dp[val + v]:
                    dp[val + v] = nw
            cur_max += v
        best = 0
        for val in range(total_v, -1, -1):
            if dp[val] <= W:
                best = val
                break
        return best
    if n <= 42:
        # meet in the middle
        def enum(part):
            res = [(0, 0)]
            for w, v in part:
                res += [(cw + w, cv + v) for cw, cv in res if cw + w <= W]
            # prune dominated: sort by weight, keep strictly increasing value
            res.sort()
            pruned = []
            best_v = -1
            for w, v in res:
                if v > best_v:
                    pruned.append((w, v))
                    best_v = v
            return pruned
        import bisect
        left = enum(items[: n // 2])
        right = enum(items[n // 2 :])
        rw = [w for w, _ in right]
        best = 0
        for w, v in left:
            i = bisect.bisect_right(rw, W - w) - 1
            if i >= 0 and v + right[i][1] > best:
                best = v + right[i][1]
        return best
    # Branch and bound, ratio order, fractional (LP) upper bound via prefix sums
    items.sort(key=lambda x: x[1] / x[0], reverse=True)
    ws = [w for w, _ in items]
    vs = [v for _, v in items]
    # greedy lower bound
    cap, best = W, 0
    for w, v in items:
        if w <= cap:
            cap -= w
            best += v
    # iterative DFS: (idx, cap_left, value)
    stack = [(0, W, 0)]
    while stack:
        i, cap, val = stack.pop()
        if val > best:
            best = val
        if i >= n:
            continue
        # fractional bound
        bound = val
        c = cap
        j = i
        while j < n and ws[j] <= c:
            c -= ws[j]
            bound += vs[j]
            j += 1
        if j < n:
            bound += vs[j] * c / ws[j]
        if bound <= best:
            continue
        # branch: skip first pushed, take processed first (LIFO)
        stack.append((i + 1, cap, val))
        if ws[i] <= cap:
            stack.append((i + 1, cap - ws[i], val + vs[i]))
    return best

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    t = data[0]
    p = 1
    out = []
    for _ in range(t):
        if p + 1 >= len(data):
            break
        n, W = data[p], data[p + 1]
        p += 2
        items = []
        free = 0
        for _ in range(n):
            if p + 1 >= len(data):
                break
            w, v = data[p], data[p + 1]
            p += 2
            if w == 0:
                if v > 0:
                    free += v
            elif v > 0:
                items.append((w, v))
        out.append(str(free + solve_one(items, W)))
    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    main()
