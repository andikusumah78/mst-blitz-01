import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    head = data[:data.find(b"\n")].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        ans = "0"
    elif m < n - 1:
        ans = "-1"
    else:
        a = list(map(int, data.split()))
        u = a[2::3]
        v = a[3::3]
        w = a[4::3]
        del a, data
        hi = max(w)
        if hi <= 3:
            # Few distinct weights: bucket indices by weight instead of sorting.
            order = [i for k in range(min(w), hi + 1)
                     for i, wi in enumerate(w) if wi == k]
        else:
            order = sorted(range(m), key=w.__getitem__)
        parent = list(range(n))
        size = [1] * n
        par = parent
        siz = size
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            x = u[i]
            y = v[i]
            if x == y:
                continue
            rx = x
            while par[rx] != rx:
                par[rx] = par[par[rx]]
                rx = par[rx]
            ry = y
            while par[ry] != ry:
                par[ry] = par[par[ry]]
                ry = par[ry]
            if rx == ry:
                continue
            if siz[rx] < siz[ry]:
                rx, ry = ry, rx
            par[ry] = rx
            siz[rx] += siz[ry]
            total += w[i]
            taken += 1
            if taken == need:
                break
        ans = str(total) if taken == need else "-1"
    with open(os.path.join(out_dir, name[:-2] + "out"), "w") as f:
        f.write(ans)
        f.write("\n")


main()
