"""Here: python3 -I -B -S code/radialdegree.py check | cmp - code/receipts/radialdegree_check.txt
After radialgrid.sh: python3 -I -B -S code/radialdegree.py price | cmp - code/receipts/radialdegree.txt"""
from fractions import Fraction as F
from functools import cache
from collections import Counter,defaultdict
from itertools import combinations_with_replacement
from math import prod,lcm,gcd,ceil
import sys
from pathlib import Path
import contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialmarkov import norm,mass,split,par
from radial import invI,both,fac,ds,fk,active,logs,psi
from radialshort import neg
from radialgrid import hi,read,Z,cut,price
@cache
def pivot(e,T):
    v=1
    for l in sorted(fac(e),reverse=True):
        for _ in range(fac(e)[l]):
            v*=l
            if psi(v)>=T*2**len(fac(v)):
                assert v<=max(max(fac(e)),4*T*T)
                return v
    assert e<=max(max(fac(e)),4*T*T)
    return 0
def low(l,u):
    return prod(r**h for r,h in fac(u).items() if r<l)
@cache
def length_pair(v,z,c):
    # Independent lifts of directions agree at a prime power with probability psi(common)/psi(full).
    A=B=X=Y=F(1)
    for l,h in fac(v).items():
        w=l**h;d=gcd(z,w)
        x=F(psi(d),psi(w)) if c%d==0 else F()
        t=neg(l,h)
        A*=x*(1+t)-t
        B*=x*(1-t)+t
        X*=F(1-t*(psi(w)-1),psi(w))
        Y*=F(1+t*(psi(w)-1),psi(w))
    return (2*A+3*B)/5,(2*X+3*Y)/5,A,X
def polys(L,x,y):
    K=F(1);P=[[F(1)],[F(1)]]
    for l in L:
        a=fac(x).get(l,0);b=fac(y).get(l,0)
        m,t,z=split(l,a,b)
        K*=m+t
        for i,w in enumerate((t,z)):
            p=P[i]
            P[i]=[m*r+w*s for r,s in zip(p+[0],[0]+p)]
    assert sum(P[0])==K
    assert sum(P[1])==(prod(mass(l,fac(x).get(l,0))for l in L) if x==y else 0)
    return P
@cache
def size(q,v,b):
    l=min(fac(v));w=v*l**b
    L=[t for t in fk.primes_upto(q-1) if t>2]
    A=prod(norm(t)for t in L if t<l)
    B=F(1,q-1)
    for p in L:
        if p<l:continue
        r=fac(w).get(p,0)
        B*= F(1,p**(r-1)*(p-1)*invI(p)) if r else 1+F(1,p-1)/invI(p)
    return price(w)*A*B**2
def example(q,rows,T):
    eq=defaultdict(F);An=defaultdict(Counter);Va=defaultdict(Counter)
    L=[l for l in fk.primes_upto(q-1) if l>2]
    raw=short=allv=shift=full=F()
    n=test=0
    for ((M,r,u,a,b),(N,t,d,f,g)) in combinations_with_replacement(rows,2):
        z=gcd(r,t);c=gcd(z,a*g-b*f);m=gcd(u,d);a0=2-int(M==N)
        W=F(a0,M*N*invI(u)*invI(d))
        x=F(1);y=F();y0=F()
        for e in ds(m)[1:]:
            b0=both(e)[0];J=price(e)
            _,_,R,H=length_pair(e,z,c)
            assert J*H==b0
            x+=J*R;y+=J*R-b0
            v=pivot(e,T)
            if not v:continue
            l=min(fac(v));b1=fac(e)[l]-fac(v)[l];w=v*l**b1
            assert low(l,e)*w==e and pivot(w,T)==v
            r0,r1,_,_=length_pair(v,z,c)
            assert r0>=R and 0<=J*r1-b0<=J/T
            eq[v,b1]+=W*J*(r0-r1)
            y0+=J*(r0-R)
            shift+=W*(J*r1-b0)
            n+=1
        assert x*W>=F(a0*c,invI(lcm(r,t))*M*N)
        raw+=W*y;short+=W*(y+y0);allv+=W*m*invI(m)
        # Enumerate only divisors that end at their pivot prime, not the low divisors.
        for w in ds(m)[1:]:
            v=pivot(w,T)
            if not v or min(fac(v))!=min(fac(w)):continue
            l=min(fac(v));b1=fac(w)[l]-fac(v)[l];row=v,b1
            h=low(l,u);k=low(l,d)
            f0,f1,_,_=length_pair(v,z,c)
            P=polys([j for j in L if j<l],h,k)
            w0=W*price(w)*(f0-f1)*h*invI(h)*k*invI(k)
            for j,p in enumerate(P[0]):
                An[row][j]+=w0*p;Va[row][j]+=w0*P[1][j]
            test+=1
    assert set(eq)==set(An) and 0<=raw<=short and 0<=shift<=allv/T
    V=F()
    for r in eq:
        assert eq[r]==sum(An[r].values())
        for k,x in An[r].items():assert 0<=2**k*x<=Va[r][k]
        V+=sum(Va[r].values())
    upper=sum(size(q,*r) for r in eq)
    assert V**2<=upper*allv
    assert upper<=prod(norm(l)for l in L)/(q-1)**2
    assert short>=shift+sum(eq.values())
    return n,test,len(An),len([x for x in eq.values()if x]),sum(len(row)for row in An.values())
def check():
    G=defaultdict(list);n=multi=0
    for p in fk.inert_primes(257,30000):
        q=fk.top_prime(p);M=p//2
        if q not in (11,13,17,19,23,29,31,37,43,47) or q!=max(fac(M)):continue
        h,g=fk.periods(p);D=lcm(h,g);u=M;r=D
        while u%q==0:u//=q
        while r%q==0:r//=q
        a,b=logs(p,D);n+=1;multi+=u!=r
        for s in (1,2,3):
            if active(s,M):G[q,s].append((M,r,u,a,b))
    print("genuine, lower-modulus lifts, active tables",n,multi,len(G))
    for T in (2,4,8,16):
        cnt=[0]*5
        for (q,s),rows in G.items():
            cnt=[x+y for x,y in zip(cnt,example(q,rows,T))]
        print("T, all and grouped pair-divisors, rows, nonempty, energy levels",T,*cnt)
    print("grouped conditional expectations PASS")
def costs():
    B=F(2068024882948566,10**15)
    print("s log2Q j0 k; squared fixed and high x1e18, end norm x1e15; paid norm at 0 10 20 40 60 per mille x1e15")
    for s in (1,2,3):
        with contextlib.redirect_stdout(io.StringIO()):d=read(s)
        R=F([0,483639456032706,630413999980905,549283309270499][s],Z)
        for n,j in [(24,136),(24,160),(28,160),(28,176),(28,0),(32,192),(32,0),(40,0)]:
            i={24:5,28:6,32:7,40:8}[n]
            z,_,_,end=cut(d,n,96,96,j)
            U=sum(d['J',40][1:i+1])
            T=1<<(n//2-1);fixed=R+z+U/T
            for k in (8,10,12,14,16,20):
                h=hi(B*U)/2**k
                print(s,n,j,k,ceil(fixed*Z),ceil(h*Z),ceil(hi(end)*10**15),
                      *(ceil(hi(fixed+(hi(h+F(x,1000)**2)+hi(end))**2)*10**15) for x in (0,10,20,40,60)))
    print("outward grouped prices PASS")
if __name__=='__main__':{'check':check,'price':costs}[sys.argv[1]]()
