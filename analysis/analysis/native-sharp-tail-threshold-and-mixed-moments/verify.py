for r, expected in [(71, (111, 21, 5)), (179, (100, 36, 12))]:
    A = -((r - 2**14)//216)
    B = (2**17-r)//216
    N = r+216*B
    labels = [3**c+5**d for c in range(12) for d in range(9)
              if 3**c+5**d < N]
    assert len(labels) == 87 and min(3**12, 5**9) > N

    def terms(p):
        ans = []
        for s in labels:
            start = max(A, (s-r)//216+1)
            d = 3
            while p**d < N:
                for m, w in [(p**d, 1), (p**(d+1), -1)]:
                    ans.append((start, m, (s-r)*pow(216,-1,m) % m, w))
                d += 2
        return ans

    cross = 0
    for a,m,x,w in terms(7):
        for b,l,y,z in terms(11):
            c = x + m*((y-x)*pow(m,-1,l) % l)
            cross += w*z*((B-c)//(m*l)-(max(a,b)-1-c)//(m*l))

    def tail(m,p):
        d = 0
        while m % p == 0:
            m //= p
            d += 1
        return d >= 3 and d % 2 == 1

    totals = [0,0,0]
    for k in range(A,B+1):
        rem = [r+216*k-s for s in labels if s < r+216*k]
        u = sum(tail(m,7) for m in rem)
        v = sum(tail(m,11) for m in rem)
        for j,value in enumerate((u,v,u*v)):
            totals[j] += value
    assert tuple(totals) == expected and cross == expected[2]
    print(r, B-A+1, *totals)
