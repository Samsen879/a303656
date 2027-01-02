"""Here: python3 -I -B -S code/ordscale.py | cmp - code/receipts/ordscale.txt"""
from fractions import Fraction as F
from math import ceil,prod,isqrt,factorial
from functools import cache
from collections import Counter
from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk,floorroot
S=1<<80
R=Path(__file__).resolve().parent/'receipts'
UN=10**8
@cache
def cut(z):
    a=S**5<<4*z
    v=floorroot(a,5)
    assert v**5<=a<(v+1)**5
    return F(v,S),F(v+1,S)
def volume(z,J,up):
    w=cut(z)[up]
    top=1<<(2*z)
    p=F(top,1<<J)
    x=isqrt(((S*S)*top)>>J)
    assert F(x,S)**2<=p<F(x+1,S)**2
    return min(w,p+128*F(x+up,S))/z
def cap(j):
    # The two sub-prices from PLAINPOWER (1528) and the first line of (1534).
    inp=(R/'windoweta.txt').read_text().splitlines()
    loc,=[k for k,r in enumerate(inp) if r.startswith('J '+str(j)+' ')]
    paid=int(inp[loc].split()[-1])
    t=inp[loc+7].split()
    assert t[:3]==['plan','6','x1e12']
    return F(paid+int(t[3]),10**12)
def prices():
    # Exact maximum of J0 at each d, over all sets of prime factors.
    ps=fk.primes_upto(2000)[1:]
    assert ps[10]==37 and ps[9]==31
    Z=512
    H=[F(1)]*(Z+1)
    tests=0
    for i in range(11):
        D=prod(ps[:i])
        for k in range(100):
            z=D.bit_length()-1
            if z>Z:break
            I=F(4,3)**i*2**k
            g=min(I,max(F(4,3)**10,I/2))
            H[z]=max(H[z],g); tests+=1
            D*=ps[10+k]
        else:raise AssertionError('too few primes')
    for z in range(1,Z+1):
        H[z]=max(H[z-1],H[z])
        if z>=18:assert H[z]<=2*H[z-5]
    assert 2**3*208**3<100**3*2**7 # 2.08 * 2^(-4/3) < 1
    assert 208**3*1000**3<830**3*100**3*16
    assert 20**25<2**2*19**25
    assert 5*147*2*20 < 2**15
    # Common tail for the two sums beyond z=511.
    r0=F(2**15,1<<194)
    r1=F(2**15,512*(1<<40))
    assert F(19,50)*Z>=194 and F(2,25)*Z>=40
    sp=F(5,64*511)
    base=sum(5*H[z]*isqrt(1<<(z-18))/2**z for z in range(18,Z))+r0
    print('H candidates',tests,'up x1e12 free + factorial tail',
          ceil(base*10**12),ceil(sp*10**12))
    w=0;prodw=1
    for z in (18,32,48,64,128,256,512,1024,2048,4096,8192,16384,65536):
        while prodw*(2*w+2)<1<<(z+1):
            w+=1;prodw*=2*w
        assert factorial(w)<<w < 1<<(z+1) <= factorial(w+1)<<(w+1)
        print('z',z,'W',w,'H',H[z] if z<=Z else '-',
              'extra bits',((1<<z)//(64*z*(z-1)*(1<<w))).bit_length() if z>=512 else 0)
    for j,credit in [(226,629674),(236,291138),(246,134657),(256,62309)]:
        prev=(R/'exactsum.txt').read_text().splitlines()
        b,=[list(map(int,s.split()[2:6])) for s in prev if s.startswith(str(j)+' matched ')]
        lev=sum(5*H[z]*volume(z,j,1)/2**z for z in range(18,Z))+r1
        print('J',j,'x1e12 regular scale',ceil(cap(j)*10**12),ceil(lev*10**12))
        for g in (4,5,6,8):
            total=ceil(UN*(base+sp+g*lev+cap(j)))
            print('g',g,'due',total,'x1e8',*(x+credit-total for x in b))
def sample(lo,hi):
    ztab=Counter();alln=Counter();types=Counter();ref=Counter()
    with (R/f'ordbins_{lo}_{hi}.csv').open() as f:
        lab=next(f)
        for line in f:
            j,d,w,u,a,b,c,h=map(int,line.split(','))
            assert 23<=j<39 and 0<=w<=d<j and u>0 and 0<=a<=h<=a+c and a+b+c<=u
            assert min(a,b,c,h)>=0 and (j,d,w) not in alln
            if 2*w>d:assert not c
            if 2*w+2<=d:assert u==c
            alln[j,d,w]=u
            z=min(d,d//2+w-3)
            assert z>=1
            # Stronger than testing (hg)^3<M^5 on the true periods.
            if 3*(d+w)<5*j:ztab[j,z]+=u
            types[j,0]+=u;types[j,1]+=a+b+c
    with (R/f'ordmoment_{lo}_{hi}.csv').open() as f:
        assert next(f)==lab
        for line in f:
            j,q,i,n,_,m=map(int,line.split(','))
            if q==1:ref[j,0]+=n;ref[j,1]+=m
    assert types==ref and sum(alln.values())==sum(map(int,lab.split(',')[1:]))
    sub=Counter();picked=Counter()
    for row in csv.reader((R/'sel.csv').open()):
        p,q,h,g=map(int,row)
        if not (lo<<31)<p<=(hi<<31):continue
        assert fk.is_inert(p) and fk.periods(p)==(h,g) and fk.top_prime(p)==q
        from math import lcm,gcd
        D=lcm(h,g);n=gcd(h,g);M=p//2
        j=p.bit_length()-1;d=D.bit_length()-1;w=n.bit_length()-1
        assert D*n==h*g and M%D==0
        z=min(d,d//2+w-3)
        sub[j,d,w]+=1
        if (h*g)**3<M**5:
            assert 3*(d+w)<5*j
            picked[j,z]+=1
    assert sub<=alln and picked<=ztab
    print('blocks',lo,hi,'counts',sum(alln.values()),'cells',len(alln),
          'fibrekit',sum(sub.values()),'boxed',sum(ztab.values()))
    return ztab
def test():
    grid=sample(0,32)+sample(32,256)
    print('J z rows at-max g-decimal-up x1e8 total minimum-z')
    for J in range(23,39):
        entries=Counter()
        for (j,z),v in grid.items():
            if j>=J:entries[z]+=v
        lev,z=max((v/volume(t,J,0),t) for t,v in entries.items() if v>0)
        sub=lev.numerator*UN//lev.denominator
        g=ceil(lev*UN)
        assert sub<=g and entries[z]>F(g-1,UN)*volume(z,J,1)
        print(J,z,len(entries),entries[z],g,sum(entries.values()),min(entries))
if __name__=='__main__':
    prices()
    test()
