"""Here: python3 -I -B -S code/empirical.py | cmp - code/receipts/empirical.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as R
from itertools import product
from math import prod,lcm,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,divisors,phi
from abovehalf import crt

def constants():
    Y,L,H,S,T,neg=map(R,('.545','.455','.409','.0452','.246','.45499'))
    assert Y+L==1 and Y+H==R('.954') and 23*S>1
    assert L-neg-S<R('-.045')
    assert R('.5')-2*T==R('.008')
    assert 1-neg-S<=R('.49981') and 1-neg-L==R('.09001')
    assert Y-neg+H<R('.4991')
    assert Y+H-2*R('.47')==R('.014')<R('.4995')-R('.47')
    assert R('.4999')-H>R('.09')
    assert R('.49995')-R('.4999')-R('.00001')>R('.00003')
    assert R('.091')-R('.1')<R('-.008')
    assert Y-1+R('.00001')<R('-.44')
    assert 5000-1000>3500>3000 and 5001<1000000//100
    print('exponents PASS')

T=315
U=9
n=3
dirs=[(u,v) for u,v in product(range(-4,5),repeat=2) if gcd(u,v)==1]
def dlog(gen,b,p,t):
    f=(p-1)//t
    lookup={pow(gen,f*i,p):i for i in range(t)}
    assert len(lookup)==t
    return lookup[pow(b,f,p)]
def samples(a,q,A,B):
    F=T*a*q
    groups=defaultdict(list)
    for ell in fk.primes_upto(330000):
        if ell<=31:continue
        M=F*ell;p=2*M+1
        if not fk.is_inert(p):continue
        if pow(9,M//A,p)!=1 or pow(25,M//B,p)!=1:continue
        if fk.periods(p)!=(M//A,M//B):continue
        factors=list(fac(F))+[2,ell]
        g=next(z for z in range(2,p) if all(pow(z,2*M//s,p)!=1 for s in factors))
        # Normalize a unit or a nonzero 3-multiple only on the small component.
        base,idx=(5,B) if B<U else (3,A)
        z=dlog(g,base,p,U)
        k=z//idx
        assert z%idx==0 and gcd(k,3)==1
        g=pow(g,crt(k,U,1,2*a*q*5*7*ell),p)
        x,y=0,0
        t=1
        for s in (9,5,7,a,q):
            x=crt(x,t,dlog(g,3,p,s),s)
            y=crt(y,t,dlog(g,5,p,s),s)
            t*=s
        assert t==F and gcd(F,x)==A and gcd(F,y)==B
        key=x%U,y%U
        groups[key].append((p,ell,g,x,y))
        if len(groups[key])==3*n:return groups[key]
    raise ArithmeticError((a,q,A,B,list(map(len,groups.values()))))

def samplecheck(a,q,A,B,counts):
    F=T*a*q;c=gcd(A,B);D=F//c;r=D//q
    chosen=samples(a,q,A,B)
    coords=sorted(chosen)
    assert len({(x%U,y%U) for p,ell,g,x,y in coords})==1
    counts['positions']+=len(coords)
    slopes=[t for t in range(1,q) if all((u+v*t)%q for u,v in dirs if max(abs(u),abs(v))<=1)]
    assert len(slopes)>=4*n
    for start in range(0,len(coords),n):
        pack=coords[start:start+n]
        for s in divisors(T):
            for i,(u,v) in enumerate(dirs):
                for stop in (1,2):
                    subset=[(u,v),(v,-u)][:stop]
                    yes=[all((x*w+y*z)%s==0 for w,z in subset) for _,_,_,x,y in pack]
                    for j in range(1,n+1):
                        delta=[j*int(hit)-sum(yes[:j]) for hit in yes]
                        counts['prefix']+=1
                        if sum(delta):counts['biased']+=1
                        if j==n:assert not sum(delta)
                        assert sum(t*t for t in delta)*n-sum(delta)**2==j*j*sum(yes)*(n-sum(yes))
                        assert sum(t*t for t in delta)<=n*n*n
                    for p,ell,g,x,y in pack:
                        assert all((x*w+y*z)%s==0 for w,z in subset)==all(
                            pow(9,w*(p//2//s),p)*pow(25,z*(p//2//s),p)%p==1 for w,z in subset)
                        counts['true']+=1
        for rep in pack:
            x0,y0=rep[-2:]
            low=None
            for j,(p,ell,g,x,y) in enumerate(pack):
                M=F*ell
                a1=crt(crt(x0,T,x,a),T*a,x,q)
                b1=crt(crt(y0,T,2*x,a),T*a,slopes[j]*x,q)
                assert gcd(a1,F)==A and gcd(b1,F)==B
                assert (a1-x)%U==(b1-y)%U==0
                a2,b2=a1//c,b1//c
                assert gcd(gcd(a2,b2),D)==1
                if low is None:low=a2,b2
                assert (low[0]*b2-low[1]*a2)%r==0
                def new(b0,t):
                    z=crt(crt(t,F,0,ell),M,int(pow(b0,M,p)==p-1),2)
                    return pow(g,z,p)
                g3,g5=new(3,a1),new(5,b1)
                assert fk.order(g3**2%p,p)==F//A and fk.order(g5**2%p,p)==F//B
                for old,z in [(3,g3),(5,g5)]:
                    assert pow(old,M,p)==pow(z,M,p)
                    assert pow(old,2*M//U,p)==pow(z,2*M//U,p)
                for h in range(24):
                    i=(b2*h-1)*pow(2,-1,D)%D
                    m=a2*h*pow(2,-1,D)%D
                    for di,dj in [(0,0),(0,1),(1,0)]:
                        X,Y=2*(i+di)+1,2*(m+dj)
                        assert ((a2*X-b2*Y)%D==0)==((pow(g3,X,p)+pow(g5,Y,p))%p==0)==(not di and not dj)
                        counts['line']+=1
                for u,v in dirs:
                    e=D//gcd(D,a2*u+b2*v)
                    assert fk.order(pow(g3,2*u,p)*pow(g5,2*v,p)%p,p)==e
                    b=gcd(D//e,T//c)
                    assert (u*x0+v*y0)%b==0 and M%(e*b)==0
                    h=D//(e*b)
                    if q%h!=0 and h!=1:assert h in (a,a*q)
                    if e%q:assert max(abs(u),abs(v))>1
                    counts['direction']+=1
                for m in (ell,q,T,q*ell,a*ell,3*M,9*M):
                    for i,j1 in ((1,1),(m,1),(1,m),(m,m)):
                        for d in (1,2,3,4,9,ell):
                            def hit(k):return pow(p,d,lcm(m,i*k//A,j1*k//B))==1
                            assert hit(M)<=hit(F)
                            if hit(F)!=hit(M):
                                assert m%ell==0 and pow(p,d,m)==1
                                counts['changed']+=1
                            counts['higher']+=1
    for u,v in dirs:
        for h in divisors(a*q):
            yes=sum((u+v*crt(s,a,t,q))%h==0 for s,t in product(range(1,a),slopes))
            assert yes*phi(h)<=2*(a-1)*len(slopes)
            counts['random']+=1
    print('a q A B',a,q,A,B,'min max p',coords[0][0],coords[-1][0])
def check():
    counts=Counter()
    for case in [(11,23,3,1),(13,23,1,3),(11,29,9,3),(13,29,3,3)]:
        samplecheck(*case,counts)
    assert counts['biased'] and counts['changed']
    print(' '.join(k+'='+str(counts[k]) for k in sorted(counts)),'PASS')
def panel(k):
    # One nonunit first coefficient. All the early low lines reduce to y=0 (mod 3).
    R0=3; L=135
    first=[q for q in fk.primes_upto(199) if q>31][:k]
    P=prod(first)
    alpha=[];local=[];good=[];early=0
    for q in first:
        n=(q-1)//4
        targets=set(range(2,n+2))
        assert targets<=set(range(2,2*n+2)) and q-1>2*n+1
        bad=use=0
        for y in range(q):
            hits={t*y%q for t in targets}
            for x in range(q):
                early+=1
                bad+=x in hits
                use+=x not in hits and (x+y)%q==0
        assert bad==1+n*(q-1) and use==q-1 and 2*bad<q*q
        alpha.append(R(bad,q*q))
        local.append(R(use,q*q-bad))
        good.append(R(q-1,q))
    assert prod(good)>R(1,2)
    Z=(3,9,15); aux=(211,223,227)
    r=[P*z*s for z,s in zip(Z,aux)]
    modes=Counter()
    special=Counter()
    for x,y in product(range(L),repeat=2):
        active=y%R0==0
        v=tuple(i for i,z in enumerate(Z) if (3*x-y)%z==0)
        modes[active,v]+=1
        for i,z in enumerate(Z):
            if x%(R0*z)==y%(R0*z)==0:
                assert i in v and active
                special[i]+=1
    low=Counter()
    chosen=prod(local)
    for (active,v),m in modes.items():
        p=R(m,L*L)*(chosen if active else R(1,P))
        for bits in product((0,1),repeat=3):
            a=tuple(i for i in v if bits[i])
            low[a]+=p*prod(R(1 if b else s-1,s) for s,b in zip(aux,bits))
    assert sum(low.values())==chosen/R0+R(R0-1,P*R0)
    amplify=prod(1/(1-a) for a in alpha)
    gain=[]
    for i,z in enumerate(Z):
        assert special[i]*(R0*z)**2==L*L
        mass=sum(p for a,p in low.items() if i in a)
        conditioned=R(special[i],L*L)*chosen/aux[i]
        assert mass>=conditioned and conditioned*r[i]==amplify*prod(good)/(R0**2*z)
        assert mass*r[i]==amplify*prod(good)
        gain.append(r[i]*mass)
        for j in range(3):
            pair=sum(p for a,p in low.items() if i in a and j in a)
            assert pair*lcm(r[i],r[j])<=amplify<=2**k
    if k>=32:
        # First four terms in the exponential series for each alpha.
        lo=prod(1+a+a**2/2+a**3/6 for a in alpha)/(2*R0**2*max(Z))
        assert 1<lo<min(gain)
    total=pos=0
    for q in (229,233):
        top=[tuple(2+2*i+t for t in range(6)) for i in range(3)]
        # Enumerate all q^2 points once and compare the orbit histogram.
        hist=Counter()
        for x,y in product(range(q),repeat=2):
            z=x*pow(y,-1,q)%q if y else -1 if not x else -2
            hist[z]+=1
        assert hist[-1]==1 and hist[-2]==q-1
        assert all(hist[t]==q-1 for t in range(q))
        for sizes in product(range(7),repeat=3):
            score=0
            for a,p in low.items():
                targets={t for i in a for t in top[i][:sizes[i]]}
                val=(hist[-1]+sum(hist[z] for z in targets)) if targets else 0
                score+=p*R(val,q*q)**2
            fact=2**k if k==4 else amplify
            lower=sum(R(sizes[i]**2,4*q*q*r[i])*(min(gain)-
                        fact*sum(R(gcd(r[i],r[j]),r[j]) for j in range(3) if i!=j)) for i in range(3))
            assert score>=lower
            pos+=lower>0;total+=1
    assert pos==total-2
    print('k first_states low_states union_tests positive floor_gain',k,early,L*L,total,pos,int(min(gain)),'PASS')
if __name__=='__main__':
    constants()
    check()
    panel(4)
    panel(32)
