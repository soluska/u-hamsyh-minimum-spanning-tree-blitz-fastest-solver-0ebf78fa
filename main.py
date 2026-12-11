import os

def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(inp)[0]
    nums = list(map(int, open(inp + '/' + name, 'rb').read().split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        it = iter(nums)
        next(it)
        next(it)
        edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
        edges.sort()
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
        ans = total if taken == need else -1
    open(out + '/' + name[:-3] + '.out', 'w').write(str(ans) + '\n')

main()
