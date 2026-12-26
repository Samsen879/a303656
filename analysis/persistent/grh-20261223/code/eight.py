"""Here: python3 -I -B -S code/eight.py"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds,expbounds

def interval():
    s=F('.00422');eps=F('.0000003');V=10**77
    assert logbounds(V)[1]<180
    assert logbounds(2)[1]/(180-3*logbounds(180)[1])<s
    assert (42+12*181)/V+2*s*185/180**3<eps
    assert (1-s)/2-eps>F('.2494')*(2-s)
    assert eps/(1-2*s)<F('.115')
    assert F(25600,112)+224<460
    assert 12+32+920+32+80<1200
    assert F('.02456')-logbounds(1200)[1]/V>8*F('.00306')
    assert 4*F('.000001')*V>logbounds(4)[1]
    for a in (F('.22'),F('.25'),F('.251')):
        w=min(a,F('.5')-a);h=1-a
        assert a-(1-s)*w+eps<F('.00306')
        assert a < (1-s)*(a+F('.0012')-F('.000001'))-eps
        assert F('.49')-h/2>=F('.1')
        assert F(2,3)*F('.1')-logbounds(5)[1]/V>F('.00306')
        for y in (h/2-F('.0006'),F('.49')):
            assert y>F('.37') and 2*y+logbounds(2)[1]/V<1
            g=max(-y,3*h-2-y,1-3*y,F('.3')*h-2*y/3,F('1.5')*h-1-2*y/3)
            assert g< -F('.02456')
    print('8-point coefficients, endpoints and moment allowance PASS')

def native():
    # Use the first three positive targets and the value at the origin.
    cc=Counter()
    for p in fk.inert_primes(7,2**18):
        h,g=fk.periods(p);H,f=max(h,g),min(h,g)
        if f<64 or p<=2*f*f:continue
        m=(p-1)//H;mu=F(p-3,m**3)
        level=max(2*mu,F(112*p,f*f))
        C=F(12,f)+2*level/f+F(25600*p*p,f**5)/level
        assert C<=F(12,f)+4*mu/f+F(460*p,f**3)
        cc['primes']+=1
        cc['mean' if level==2*mu else 'balanced']+=1
        for a,b in fk.CLASSES:
            r,s=3**a,5**b
            if H==h:Y=25
            else:Y=9;r,s=s,r
            for z in set((1,2,3,r+s)):
                E=sum(pow(z-s*pow(Y,i,p),H,p)==pow(r,H,p) for i in range(f))
                cc['fibres']+=1;cc['hits']+=E
                v=(F(E,f)**8-C)/8
                if v>0:
                    assert (v**6*f**4)**5<=16**15*H**9 or v**6*f**4<=(F(96*H**3,p*p))**3
    print('native',cc)

def transpose():
    # Compute the full distribution with empty classes included analytically.
    cases=lines=active=large=0
    for p in (11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71):
        for H in (h for h in range(2,p) if (p-1)%h==0):
            m=(p-1)//H;mu=F(p-3,m**3);k=(p-2)*m**3
            T=[pow(i,H,p) for i in range(p)]
            vals=[]
            for t in range(2,p):
                L=Counter((T[i],T[i-1],T[i-t]) for i in range(2,p) if i!=t)
                vals.extend(L.values())
            assert sum(vals)==mu*k
            assert sum(n*n for n in vals)-mu*mu*k<=100*mu*k
            assert all(n**5<=16**5*H**3 or n*p*p<=96*H**3 for n in vals)
            for cut in (2*mu,max(1,4*mu),max(2,8*mu)):
                c=sum(n for n in vals if n>cut)
                assert c*cut<=400*p*p
                large+=c>0
            active+=len(vals);cases+=1;lines+=k
    print('third shifts',cases,lines,active,'nonempty large sets',large)
if __name__=='__main__':
    interval();native();transpose()
