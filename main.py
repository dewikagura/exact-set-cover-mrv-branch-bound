import sys
sys.setrecursionlimit(10000)

def solve_one(U, masks):
    full = (1 << U) - 1
    masks = [m for m in set(masks) if m]
    union = 0
    for m in masks: union |= m
    if union != full: return -1
    # remove dominated subsets
    masks.sort(key=lambda m: -m.bit_count())
    keep = []
    for m in masks:
        if not any(m | k == k for k in keep):
            keep.append(m)
    masks = keep
    # greedy upper bound
    unc = full; ub = 0
    while unc:
        best = max(masks, key=lambda m: (m & unc).bit_count())
        unc &= ~best; ub += 1
    best_ans = [ub]
    # element -> covering masks
    cover = [[] for _ in range(U)]
    for m in masks:
        mm = m
        while mm:
            b = mm & -mm; cover[b.bit_length()-1].append(m); mm ^= b
    memo = {}
    def dfs(unc, depth):
        if not unc:
            if depth < best_ans[0]: best_ans[0] = depth
            return
        if depth + 1 >= best_ans[0]: return
        prev = memo.get(unc)
        if prev is not None and prev <= depth: return
        memo[unc] = depth
        # lower bound
        maxcov = 0
        for m in masks:
            c = (m & unc).bit_count()
            if c > maxcov: maxcov = c
        need = unc.bit_count()
        if depth + (need + maxcov - 1)//maxcov >= best_ans[0]: return
        # packing bound: elements pairwise not co-coverable
        rest = unc; pack = 0
        while rest:
            b = rest & -rest; e = b.bit_length()-1; pack += 1
            if depth + pack >= best_ans[0]: return
            kill = 0
            for m in cover[e]: kill |= m
            rest &= ~kill
        # MRV element
        chosen = None; chosen_list = None
        mm = unc
        while mm:
            b = mm & -mm; e = b.bit_length()-1; mm ^= b
            lst = [m for m in cover[e] if m & unc]
            if chosen_list is None or len(lst) < len(chosen_list):
                chosen_list = lst
                if len(lst) <= 2: break
        chosen_list.sort(key=lambda m: -(m & unc).bit_count())
        for m in chosen_list:
            dfs(unc & ~m, depth + 1)
    dfs(full, 0)
    return best_ans[0]

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data: return
    it = iter(data); T = next(it); out = []
    for _ in range(T):
        U = next(it); M = next(it); masks = []
        for _ in range(M):
            k = next(it); m = 0
            for _ in range(k): m |= 1 << next(it)
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
