# Replay: TMPDIR="$PWD/.work" timeout 7200 python3 -I -B -S code/siftrest_audit.py | cmp - code/receipts/siftrest_audit.txt
"""Independent small checks and a certified prime from the stated bridge."""
import sys
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod, comb, isqrt, lcm
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'wave4'/'tools'))
import fibrekit as fk
from siftrest import G,SM,up,precalc
from siftrest_full import weights,anchored

def numbers():
    E=[37,41,43,47,53,59,61,251]
    rows={}
    for p in E:
        h=(p**4).bit_length()-1
        v=rows.setdefault(h,[h,0,0,0,p])
        v[1]+=1
        v[2]+=up(G,p)
        v[3]+=up(G,p-1)
    R,Y,U,S=precalc(list(rows.values()),len(E))
    cs=ss=0
    # Exact subset products vs the three lower-length tables.
    for k in range(len(E)+1):
        V=[(prod(z),prod(p-1 for p in z)) for z in combinations(E,k)]
        for h in range(1,66):
            d=[v for v in V if v[0]<1<<h]
            assert len(d)<=U[k][h]
            assert sum(F(G,a) for a,b in d)<=R[k][h]
            assert sum(F(G,b) for a,b in d)<=Y[k][h]
            cs+=1
        if k==0: continue
        for a,_ in V:
            T=[p for p in E if a%p==0]
            for t in range(1,k+1):
                # The support lower log uses the first t real primes above 31.
                L=prod([37,41,43,47,53,59,61,67][:t]).bit_length()-1
                B=[prod(z) for z in combinations(T,t)]
                for Q in (a.bit_length(),a.bit_length()+3):
                    for h in range(L+1,65):
                        if h>=8*t or h>=Q:
                            den=comb(k,t)
                        elif k*h>=t*Q:
                            den=1+(k*h-t*Q)*comb(k,t)//(k*(h-L))
                        else:
                            continue
                        assert den<=sum(x<1<<h for x in B)
                        ss+=1
    print('subsets',cs,ss)
    # Unique nondecreasing prime products, finite exact sum approximated from above.
    primes=list(SM)+E
    T=20
    raw=[[0]*(T+1) for _ in S]
    def visit(a,i,k):
        raw[k][a.bit_length()-1]+=up(G*G,a)
        cnt=1
        for j in range(i,len(primes)):
            p=primes[j]
            if a*p>=1<<T:break
            cnt+=visit(a*p,j,k+(p>31 and a%p!=0))
        return cnt
    cnt=visit(1,0,0)
    for k,col in enumerate(raw):
        for h in range(T+1):
            assert sum(col[h:])<=S[k][h]*G
    print('harmonic',cnt,len(S)*(T+1))

def intervals():
    # No totient sieve: count coprime residue classes directly.
    W=weights()
    sums={d:sum(gcd(d,a)==1 for a in range(1,d)) for d in range(65,4096,2)}
    count=0
    for n in range(7,13):
        T=1<<(n-1)
        D=range(T+1,2*T,2)
        assert W[n]==(len(D),sum(up(G,d*d*sums[d]) for d in D),sum(up(G,d) for d in D))
        for j in range(6*n-5,6*n+1):
            a,b,c=anchored(j,n)
            V=[d for d in D if d**6<=1<<j]
            assert a>=F(sum(V),2*T)
            assert b>=sum(F(G,2*T*d*sums[d]) for d in V)
            assert c>=F(G*len(V),2*T)
            count+=1
    print('intervals',len(sums),count)

def example():
    v=24713611
    D=251*prod(SM)*3**46*v
    M=257*D
    p=2*M+1
    primes=[l for l in range(3,258,2) if all(l%q for q in range(2,isqrt(l)+1))]
    factors={}
    r=D
    for l in primes:
        while r%l==0:
            r//=l
            factors[l]=factors.get(l,0)+1
    assert r==1 and max(factors)==251 and p%4==3 and D*D>p
    assert pow(9,D,p)==pow(25,D,p)==1
    # Every prime divisor w of p has ord_w(9)=D. This proves primality.
    assert all(gcd(pow(9,D//l,p)-1,p)==1 for l in factors)
    h,g=fk.order(9,p),fk.order(25,p)
    assert h==D and lcm(h,g)==D and fk.top_prime(p)==251
    assert pow(3,M,p)==p-1 and M%3==0
    k=D//g
    L=M*M//(h*g)
    C=M//D
    j=p.bit_length()-1
    assert j==150 and j>=13*9 and C==257 and 16*k*k<=D and 4096<L and L*L<=M
    e1,e2,b=2*M//h,2*M//g,2*M//D
    A=e1+e2+b-3
    B=e1*e2-e1-e2-b+2
    e=min(h,g,(p-2+A+isqrt(p*B*B))//(e1*e2))
    assert 2*C*e*gcd(h,g)>0 and C*e<=gcd(h,g)
    print('factors',*(str(l)+'^'+str(a) for l,a in sorted(factors.items())))
    print('p',p,'j',j,'D',D,'h',h,'g',g)
    print('q',251,'s',257,'C',C,'k',k,'L',L,'E+',e)
    print('upper5',up(5*prod(4 if l<=31 else 6 for l in factors)*10**50,3**len(factors)*2*D))
if __name__=='__main__':
    numbers()
    intervals()
    example()
