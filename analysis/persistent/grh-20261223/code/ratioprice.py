"""From here: python3 -I -B -S code/ratioprice.py"""
from fractions import Fraction as F
from math import gcd,lcm,isqrt,ceil,prod
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kernelcheck import coeffs
from moments import fac,fk,divisors

def constants():
    h=17000+F(2*44**4,3*17**2)
    assert h<25700 and F(3,2)+2*F('.694')<3
    E=F(2*25700*3,127*2**51)/F('.69')**2
    assert E<F('.0000011')**2
    assert F('.199990844954742')+F('.0000011')<F(1,5)
    assert F('4.1')**2<17 and 4*F('4.1')/3+9<17
    assert F(17,32)+F(1,4)<1 and 17*2**51<=2**56
    assert 53+6+1==60 and 2*10**60<(10**60)**25
    # Concrete endpoint conditions in sections 3.3 and 3.4.
    for l in range(33,513):
        assert 2**(l+1)-1>2*l and l>=33
        assert F(1,l)<=F(1,33)
    assert 2**17>(320+1) and 2*2**51<2**56
    assert 2**80>=2**43*(2+F(4,3)*320)**4
    assert F(1,4)>4/(320*F('.69'))
    assert F(131072,131071)**16<2 and F('.69') * (2**34-1)>33
    # Dyadic harmonic intervals, including nonintegral endpoints.
    for n in range(1,12):
        for x in range(1,2**n):
            lo=(2**(n-1)+x-1)//x
            hi=(2**n-1)//x
            assert hi-lo+1<=lo
    print('moment up, squared cost x1e18 up, combined x1e15',ceil(h),ceil(E*10**18),199990844954742+1100000000)

def ratio_coeffs():
    pp=fk.primes_upto(131072)[1:]
    assert len(pp)==12250
    out=[]
    print('eta numerator /128, active primes, log2 F_eta up x128')
    for m in range(8,65):
        ps=[]
        for p in pp:
            if (2*p)**128<=(p-1)**128*p**m:break
            ps.append(p)
        # P^128 / Q^128 * P^(-m) times 2^(128*len(ps)).
        P=prod(ps);Q=prod(p-1 for p in ps)
        a=max(0,P.bit_length()-56)
        b=max(0,Q.bit_length()-56)
        A=((P+2**a-1)>>a)**(128-m)
        B=(Q>>b)**128
        c=128*len(ps)+a*(128-m)-b*128
        d=A.bit_length()-B.bit_length()
        y=c+d+(int((A<<max(0,-d))>(B<<max(0,d))))
        assert A<<max(0,c-y)<=B<<max(0,y-c)
        print(m,len(ps),y)
        out.append((m,F(m,128),F(y,128)))
    out.extend((-l,F(1,l),4*2**l) for l in range(33,144))
    return out

def table():
    rs=ratio_coeffs()
    ts=[(m,t,e) for m,t,e in coeffs() if m>=-143]
    print('L, k=1: z x1e6 up, m; all k: z x1e6 up, m, eta index')
    for L in (320,384,448,512,640,768,1024,1536,2048,4096,8192,16384,32768,
              65536,1<<20,1<<24,1<<32,1<<48,1<<64,1<<96,1<<128):
        ell=F((((6+L)**256-1)//6**256).bit_length(),256)
        prices=[(0,F(0),F(0))]
        row=[]
        for broad in (0,1):
            vals=[]
            for m,t,e in ts:
                if 56+e>L:continue
                for n,a,c in (rs if broad else prices):
                    if c>L:continue
                    w=broad+a+t
                    A=56+e+c+broad*3*ell
                    z=(F(2,3)+w+A/L)/(1+w)
                    assert (z-F(2,3)-w*(1-z))*L==A
                    vals.append((z,m,n))
            z,m,n=min(vals)
            up=ceil(z*10**6)
            assert 6*up>10**6*(4+broad) and up<=10**6
            row.extend((up,m))
            if broad:row.append(n)
        print(L,*row)

def examples():
    panels=defaultdict(list)
    shells=defaultdict(dict)
    TOT=0
    for p in fk.inert_primes(6,1<<18):
        h,g=fk.periods(p);D=lcm(h,g)
        if D<2:continue
        # Mix true orders and multiples. Use h=g=D as dummy for zero targets.
        if p%11<6:h=g=D
        w=gcd(h,g)
        u,v=h//w,g//w
        assert D==u*v*w and pow(9,h,p)==pow(25,g,p)==1
        panels[D].append((u,v,p))
        TOT+=1
    many=groups=0
    for D,cells in panels.items():
        B=D.bit_length()-1
        count=defaultdict(F)
        height=defaultdict(F)
        total=0
        for u,v,p in cells:
            j=p.bit_length()-1
            a=p%3+1
            total+=a
            count[u,v]+=F(7*(j+1),10*D)
            height[u,v]=max(height[u,v],F(a*B,j))
        l=r=F(0)
        many+=len(count)>1
        groups+=len(count)
        for (u,v),alpha in count.items():
            k=u*v
            U=k*k.bit_length()**3
            assert D%k==0 and gcd(u,v)==1
            # Cauchy works for arbitrary positive weights. Test with k floor(k^(1/3)).
            Z=k
            while (Z+k)**3<=k**4: Z+=k
            l+=U*height[u,v]**2/Z
            r+=Z*alpha**2/U
            shells[B,u,v][D]=alpha
        assert (F('.69')*B*total)**2<=D*D*l*r
    for (B,u,v),vals in shells.items():
        k=u*v
        assert sum(vals.values())**2*k**2<=10**6*2**B
        assert sum(a*a for a in vals.values())**3*k**4<=25700**3*2**B
        for n,a in enumerate(sorted(vals.values(),reverse=True),1):
            assert n*a**4*k**2<=44**4
    for r in range(1,8192,2):
        fs=fac(r)
        prices=sum(k*2**len(fac(k)) for k in divisors(r))
        assert prices==prod(1+2*sum(p**i for i in range(1,a+1)) for p,a in fs.items())
        assert prices*prod(p-1 for p in fs)<=r*prod(2*p for p in fs)
    print('labels, D, D with multiple ratios, cells, ratio windows, odd r',TOT,len(panels),many,groups,len(shells),4096,'PASS')

if __name__=='__main__':
    constants();table();examples()
