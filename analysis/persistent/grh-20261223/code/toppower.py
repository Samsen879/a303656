"""Here: python3 -I -B -S code/toppower.py
Rare sample: python3 -I -B -S code/toppower.py --rare .work/rare0_256.pack
"""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd,lcm,ceil,floor,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kernelcheck import coeffs
from moments import fk,fac,divisors
s=F(257,128)
def up(x,d=10**15):
    return isqrt((d*d*x.numerator-1)//x.denominator)+1
def constants():
    old=24*s/(39*2**29)
    ratio=s*25700*3/(2**51*127*F('.69')**2)
    top=s/(127*2**44)
    assert old<F('.000048')**2
    assert up(top)+up(ratio)<1100000000
    assert s/F(4,3)-F(3,2)==F(3,512)>F(1,256)
    assert 2**55*512**6<=2**128 and F(6,512)<F('.69')/4
    assert F(131,91)**3<3 and 131**2<2**15
    assert F(4,3)*F('4.1')+4*F('2.1')<17 and F('4.1')**2<17
    assert 128**2<2**(128//4) and F(2,128)<F('.69')/4
    assert F(8,3)/F(19,6)==F(16,19) and F(8,3)/(F(10,3)-F(1,9))==F(24,29)
    assert F(56)+8+3<=71
    print('norm up x1e15: index, ratio, top, ratio plus top',up(old),up(ratio),up(top),up(ratio)+up(top))

def qhat(q,a):
    k=F(4,3) if q<=31 else F(1)
    return q+(s/k-F(q,q-1))*q**a/(a*(a+1))
def weights():
    cases=witness=0
    for q in fk.primes_upto(1000)[1:]:
        k=F(4,3) if q<=31 else F(1)
        W=A=U=F(0)
        for a in range(1,37):
            Q=q**a;H=qhat(q,a)
            assert q<H<=2*Q and H>=F(Q,256*a*(a+1))
            W+=k*H/(s*Q)
            assert 1-W==k/s*(F(q,(q-1)*Q)+(s/k-F(q,q-1))/(a+1))
            v=(a*q+247)**2%379
            A+=F(v,Q);U+=F(v*v,Q)/H
            assert k*A*A<=s*U
            cases+=1
            witness+=int(v>0 and a>1 and H>=2*q)
    print('prior prefixes, nonzero with at least double price denominator',cases,witness)

def extremal():
    test=0
    for q in (3,5,7,37,41):
        for a in range(1,7):
            Q=q**a
            for r in range(1,48,2):
                if r>Q or any(x>=q for x in fac(r)):continue
                d=Q*r
                for h in divisors(d):
                    for g in divisors(d):
                        if lcm(h,g)!=d:continue
                        n=gcd(h,g);k=d//n
                        R=q**fac(n).get(q,0);u=Q//R
                        assert R**3*k*k>=d and u<=k<=u*r
                        assert min(h,g)<=d//u and d//max(h,g)<=r
                        if R==Q:assert r%k==0
                        test+=1
    print('ordered pairs of axes tested',test)

def sample():
    repeated=partials=complete=total=0
    groups=defaultdict(list)
    for p in fk.inert_primes(6,1<<19):
        h,g=fk.periods(p);D=lcm(h,g)
        if D<=1:continue
        q=max(fac(D));a=fac(D)[q];Q=q**a;r=D//Q
        total+=1
        if a<=1:continue
        repeated+=1
        C=p//2//D
        assert 2*C*D+1==p
        n=gcd(h,g);k=D//n
        R=q**fac(n).get(q,0);u=Q//R
        if u==1:complete+=1
        else:partials+=1
        if u>1:
            groups[D,u].append((p,k))
    edges=0
    for (D,u),pairs in groups.items():
        B=D.bit_length()-1
        assert len(pairs)*B<8*(D//u)
        for p,k in pairs:
            assert (pow(9,D//u,p)-1)*(pow(25,D//u,p)-1)==0
            assert k<=u*D//(max(fac(D))**fac(D)[max(fac(D))])
            edges+=1
    print('true positions, repeated Q, both complete, one partial, log groups, labels',total,repeated,complete,partials,len(groups),edges)

def read_eta():
    lines=Path('code/receipts/ratioprice.txt').read_text().splitlines()
    entries=[tuple(map(int,x.split())) for x in lines[2:2+57]]
    assert [r[0] for r in entries]==list(range(8,65))
    return [(m,F(m,128),F(y,128)) for m,d,y in entries]+[(-l,F(1,l),4*2**l) for l in range(33,148)]

def values():
    eta=read_eta()
    ts=[(m,F(t),F(e)) for m,t,e in coeffs() if m>=-147]
    scale=10**6
    print('L; k=1 z,m; both complete z,m,eta; partial a>=2 z,m; partial a>=3 z,m; all z; all a>=3 z (z up x1e6)')
    for L in (512,1024,2048,4096,8192,16384,32768,65536,1<<24,1<<48,1<<64,1<<128):
        b=L.bit_length()-1
        assert L==1<<b
        z1,m1=min(((F(2,3)+t+(64+e+2*b)/L)/(1+t),m) for m,t,e in ts if e<L)
        zc,mc,nc=min(((F(5,3)+t+v+F(64+e+5*b+c,L))/(2+t+v),m,n)
            for m,t,e in ts if e<L for n,v,c in eta if c<L)
        row=[L,ceil(z1*scale),m1,ceil(zc*scale),mc,nc]
        allz=[]
        for a in (2,3):
            zp,mp=min(((F(8,3)+t+(71+e+5*b)/L)/(F(10,3)+t-F(1,3*a)),m)
                for m,t,e in ts if e<L)
            row.extend((ceil(zp*scale),mp))
            allz.append(ceil(max(zc,zp)*scale))
            assert isinstance(zp,F) and F(4,5)<zp<1
            t,e=next((t,e) for m,t,e in ts if m==mp)
            assert (F(10,3)+t-F(1,3*a))*zp==F(8,3)+t+(71+e+5*b)/L
        assert isinstance(z1,F) and isinstance(zc,F)
        assert F(2,3)<z1<zc<1 and zc>F(5,6)
        for z,ix,iv,u in ((z1,m1,0,0),(zc,mc,nc,1)):
            t,e=next((t,e) for m,t,e in ts if m==ix)
            v,h=next(((v,h) for n,v,h in eta if n==iv),(F(0),F(0)))
            w=u+t+v
            assert z*(1+w)==F(2,3)+w+(64+e+h+(2+3*u)*b)/L
        print(*row,*allz)
    print('L; z,a; beta wrt D down x1e6, t index; beta wrt X/2 down x1e6')
    for L in (512,2048,1<<16,1<<64):
        b=L.bit_length()-1
        for z,a in ((F(1,2),2),(F(3,4),2),(F(9,10),2),(F(9,10),4),(F(1),2),(F(1),8)):
            c,m=max(((z*(2-F(1,a))-t*(1-z)-(54+e+7*b)/L)/2,m)
                for m,t,e in ts if e<L)
            assert isinstance(c,F) and 0<c<z
            print(L,z,a,floor(c*scale),m,floor(c/(1+c)*scale))
def rare(file):
    from rarecheck import packed
    from collections import Counter
    counts=Counter()
    groups=defaultdict(list)
    examples=0
    for p,a,b,q in packed(file):
        C=gcd(a,b);D=p//2//C;r=D//q;v=1
        counts['all']+=1
        assert C>32 and D%q==0
        if r%q:continue
        while r%q==0:
            r//=q;v+=1
        Q=q**v;h=p//2//a;g=p//2//b
        n=gcd(h,g);k=D//n
        u=1;x=k
        while x%q==0:
            u*=q;x//=q
        assert lcm(h,g)==D and Q*r==D and k<=u*r and r%x==0
        counts['repeated']+=1;counts['a='+str(min(v,6))]+=1
        if u==1:
            counts['complete']+=1
            continue
        counts['partial']+=1
        assert (pow(9,D//u,p)-1)*(pow(25,D//u,p)-1)==0
        assert min(h,g)<=D//u and D//max(h,g)<=r
        if Q<r:continue
        counts['partial Q>=r']+=1
        assert (Q//u)**3*k*k>=D
        if Q**19>=D**16:counts['partial 16/19']+=1
        if C**3>D:
            counts['log test']+=1
            groups[D,u].append(p)
            assert fk.periods(p)==(h,g)
            if examples<4:
                print('p,h,g,D,q,a,r,C,u',p,h,g,D,q,v,r,C,u);examples+=1
    assert counts['all']==3242249
    assert counts['repeated']==counts['complete']+counts['partial']
    for (D,u),ps in groups.items():
        assert len(set(ps))==len(ps)
        assert len(ps)*(D.bit_length()-1)<8*(D//u)
    print('rare:',sorted(counts.items()),'log groups',len(groups))
if __name__=='__main__':
    if len(sys.argv)>1:
        assert sys.argv[1]=='--rare'
        rare(sys.argv[2])
    else:
        constants();weights();extremal();sample();values()
