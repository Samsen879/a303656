from math import comb

p, k = 3, 14
q = p**k
grid = [(i, j) for j in range(7) for i in range(7-j)]
selected = [(i, j) for j, hi in enumerate((6, 5, 4, 3, 0))
            for i in range(hi+1)]

def spectrum(rows):
    E = [[comb(1+3*i, a)*comb(2+27*j, b) % q for a,b in grid]
         for i,j in rows]

    def val(x):
        if not x:
            return k
        v = 0
        while x % p == 0:
            x //= p
            v += 1
        return v

    out = []
    for h in range(len(E)):
        v,i,j = min((val(E[i][j]),i,j)
                    for i in range(h,len(E)) for j in range(h,len(grid)))
        if v == k:
            break
        out.append(v)
        E[h],E[i] = E[i],E[h]
        for row in E[h:]:
            row[h],row[j] = row[j],row[h]
        g = p**v
        u = pow(E[h][h]//g, -1, q//g)
        for i in range(h+1,len(E)):
            c = E[i][h]//g * u % (q//g)
            E[i][h+1:] = [(x-c*y)%q for x,y in
                           zip(E[i][h+1:], E[h][h+1:])]
    return out

full = spectrum(grid)
assert spectrum(selected) == full
assert len(full) == len(selected) == 23
assert sum(k-v for v in full) == 180
print(len(grid), len(selected), sum(k-v for v in full))  # 28 23 180
