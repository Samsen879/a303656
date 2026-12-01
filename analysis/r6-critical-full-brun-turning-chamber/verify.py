from math import gcd, isqrt

def direct(lo, hi, S):
    out = set()
    for a in range(-isqrt(hi), isqrt(hi)+1):
        if not a % 2:
            continue
        J = isqrt(hi-a*a)
        for j in range(-J, J+1):
            if j % 2 or a*a+j*j < lo:
                continue
            for c in range(-S, S+1, 2):
                b, rem = divmod(6+j*c, a)
                if rem == 0 and b % 2 == 0 and c*c+b*b <= S*S:
                    out.add((a,j,c,b))
    return out

def switched(lo, hi, S):
    out = set()
    for r in (1,2,3,6):
        n = 6//r
        for q in range(1,S//r+1):
            for u in range(-q,q+1):
                w = q*q+u*u
                if gcd(q,u) != 1 or r*r*w > S*S:
                    continue
                l2 = max(0,q*q*(w*lo-n*n))
                h2 = q*q*(w*hi-n*n)
                if h2 < l2:
                    continue
                low = isqrt(l2)
                low += low*low < l2
                high = isqrt(h2)
                base = n*pow(u,-1,q)%q if q > 1 else 0
                for L,R in ((-high,-low),(low,high)):
                    a0 = (n*u+L+w-1)//w
                    a1 = (n*u+R)//w
                    for a in range(a0+(base-a0)%q,a1+1,q):
                        j,rem = divmod(a*u-n,q)
                        assert rem == 0
                        assert (w*a-n*u)**2+(n*q)**2 == w*q*q*(a*a+j*j)
                        row = (a,j,r*q,r*u)
                        for _ in range(4):
                            aa,jj,c,b = row
                            assert aa*b-jj*c == 6
                            if aa%2 and jj%2 == c%2 == b%2 == 0:
                                out.add(row)
                            row = (jj,-aa,b,-c)
    return out

for s,t,c,b,phase in ((219,218,6,6,73),(227,224,2,2,181)):
    hi = s*s+t*t
    m = hi+c*c+b*b-12
    rows = switched(hi-163,hi,12)
    assert rows == direct(hi-163,hi,12)
    assert (s,t,c,b) in rows
    assert (s,t,c,b) not in switched(hi-163,hi-1,12)
    assert m%216 == phase
    assert (s-b)**2+(t+c)**2 == m
    assert (s+b)**2+(t-c)**2 == m+24
    print(phase,m,len(rows))