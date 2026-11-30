from math import gcd, isqrt

def cut(M,u):
    C = M+u*u
    S = isqrt(M)
    assert S*S<M and M-4*u-4>(S-1)**2
    B = {g:(g*g*(2*S-1)-9)//(8*u) for g in (1,2)}
    stop = max(B[g]//g for g in B)
    a,m,Q = S,0,1
    p0,p,q0,q = 0,1,1,0
    count, tested, hits = 0,{1:0,2:0},[]
    while True:
        p0,p,q0,q = p,a*p+p0,q,a*q+q0
        if q>stop:
            break
        assert gcd(p,q)==1
        count += 1
        n = p*p-M*q*q
        for g,cap in B.items():
            k,b = g*q,g*p
            if k<=cap and (k-b)%2==0:
                tested[g] += 1
                for e in (-1,1):
                    if g*g*n==e*4*u*k-4:
                        A = M*k+2*e*u
                        assert A*A-M*b*b==4*C
                        hits.append((k,A,b))
        m = Q*a-m
        Q,r = divmod(M-m*m,Q)
        assert r==0 and Q>0
        a = (S+m)//Q
    return B,count,tested,hits

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M = C-u*u
assert not r and C%24==17 and M%8==5 and gcd(C,2*u*M)==1
B,n,tested,hits = cut(M,u)
assert (n,tested,hits)==(235,{1:77,2:235},[])
A = M*(min(B.values())+1)-2*u
D = A*A-4*C
b = isqrt(D//M)
b += M*b*b<D
assert (A.bit_length(),b.bit_length())==(1235,819)

# 同一递推的正控，确实命中截断范围内的实二次范数。
assert cut(941,6)[3]==[(1,953,31)]
assert 977==941+6**2==31**2+4**2
print(n,tested,A.bit_length(),b.bit_length())
