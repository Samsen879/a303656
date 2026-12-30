"""In grh-20261223: python3 -I -B -S code/packetwidth.py | cmp - code/receipts/packetwidth.txt"""
from collections import defaultdict
from fractions import Fraction as F
from math import ceil


def constants():
    assert F(3,2)**2 > 2 and 9**2 > 72
    assert 106*8000+72 < 10**6
    assert 12*F(106,100)+3 < 16
    assert 12*106000 == 1272000
    assert 1272000*F(8,3)+16*40*9 < 4000000
    groups=8*10**18*4000000
    n=groups*(2*10**18*120000+5100)*F(512,511)
    r=groups*(2*10**21*120000*18+5100)*F(512,511)
    assert n<10**49 and r<10**54
    print('groups N1-ceil R17-ceil',groups,ceil(n),ceil(r))
    assert 6*850<4*100*13 and 60000*2<2**17
    cases=0
    for b in (20,25,40,64,256,1024,8192):
        X=1<<b
        for j in range(1,b//2+4,1+b//115):
            T=1<<j
            K=F(X,T*T)
            if K<F(1,72):continue
            scales=[(1<<i) for i in range(max(0,j-3),b//2+3) if 6*(1<<i)>=T and (1<<(2*i))<=8*X]
            tot=F()
            for U in scales:
                V=F(4*X,U)
                assert 6*V>=T
                t=ceil(100*V/T)
                s=ceil(F(100*U,T))
                A=F(T,1000*t)
                B=F(T,1000*s)
                assert 1+2*U/A<=10**6*K and 1+2*V/B<=10**6*K
                assert A*V/(U*B)<=F(106,100)
                w=3*U+12*A*V/U+B
                assert w/B+2<=1272000*K*U/V+16
                tot+=w/B+2
            assert tot<=4000000*K
            cases+=1
    print('exact dyadic parameters',cases)


def test_strips(n,m):
    # Artificial rectangular meshes deliberately coarse enough to give repeated boxes.
    points=groups=ties=0
    for U in (2,4,8,16):
        V=128//U
        A=F(2*U,n)
        B=F(2*V,m)
        seen=defaultdict(list)
        def cell(x,H,g):
            return min(g-1,(x+H)*g//(2*H))
        for u in range(-U,U+1):
            for v in range(-U,U+1):
                d=u*u+v*v
                if not U*U<4*d<=4*U*U:continue
                key=(cell(u,U,n),cell(v,U,n))
                for x in range(-V,V+1):
                    for y in range(-V,V+1):
                        if abs(2*(u*x+v*y))<=d:
                            seen[key].append((u,v,x,y))
                            points+=1
                            ties+=abs(2*(u*x+v*y))==d
        for rows in seen.values():
            u0,v0=rows[0][:2]
            if abs(v0)>abs(u0):
                u0,v0=v0,u0
                rows=[(v,u,y,x) for u,v,x,y in rows]
            assert 9*u0*u0>U*U and abs(v0)<=abs(u0)
            sub=defaultdict(list)
            cap=F(U*U,2)+2*A*V
            for u,v,x,y in rows:
                assert abs(u-u0)<=A and abs(v-v0)<=A
                assert abs(u0*x+v0*y)<=cap
                sub[cell(y,V,m)].append(x)
            for xs in sub.values():
                width=3*U+12*A*V/U+B
                assert max(xs)-min(xs)<=width
                assert len({cell(x,V,m) for x in xs})<=width/B+2
                groups+=1
    print('mesh n m points boundary strips',n,m,points,ties,groups)


if __name__=='__main__':
    constants()
    for n,m in ((4,9),(11,20),(37,64)):
        test_strips(n,m)
