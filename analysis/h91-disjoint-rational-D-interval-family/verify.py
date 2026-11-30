from math import gcd, isqrt

Z = 1000
KZ = 200*Z*Z + 36
seen = set()
for q in range(2, Z//20 + 1):
    for p in range(4*q, 5*q + 1):
        if gcd(p, q) != 1:
            continue
        N, d = p*p - 11*q*q, 2*p*q
        center = KZ*q*q
        reach = Z*N//q
        lo, hi = (center-reach+N-1)//N, (center+reach)//N
        for D in range(lo+(2-lo)%40, hi+1, 40):
            assert D not in seen
            seen.add(D)
            J = N*D - center
            B = (p*p+11*q*q)*D + center
            F = D*(KZ+11*D) - 16
            assert d*d*F == B*B-J*J-16*d*d
            assert 0 < J*J+16*d*d < 2*B-1
            assert isqrt(F)**2 != F
assert len(seen) == 1494
if __name__ == "__main__":
    import sys
    if len(sys.argv)>1:
        from runpy import run_path
        from pathlib import Path
        from hashlib import sha256
        assert sha256(Path(sys.argv[1]).read_bytes()).hexdigest()=="ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
        v=run_path(sys.argv[1])
        R,M,K,T,pell=(v[x] for x in ("R","M","K","T","powring"))
        m=1276000
        assert pell(10*M*T,m)==(1,0)
        z=pell(2*(R+M*K),m)[1]
        assert z==775808
        x,y=56191,551941
        D=x*x+y*y
        F=D*(200*z*z+36+11*D)-16
        assert gcd(gcd(x,y),m)==1 and D%40==2 and F%100==0
        assert [(F//100)%p for p in (8,5,11,29)]==[1,1,9,1]
        print("protected primitive residue packet verified")

