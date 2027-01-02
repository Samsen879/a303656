"""Here: python3 -I -B -S code/ramifiedpair.py | cmp - code/receipts/ramifiedpair.txt"""
from itertools import product,combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairray import jacobi,check,conv,fk

def instance(a,k):
    m=a**k
    pwr=a**(k+1)
    d=m-m//a
    c=8-a
    assert (c**d-1)%m==0 and (c**d-1)%pwr!=0
    def red(Y,N=pwr):
        # Phi_m=1+X^(m/a)+...+X^((a-1)*m/a)
        low=list(Y[:d])
        for i,v in enumerate(Y[d:]):
            for j in range(a-1):
                low[i+j*(m//a)]-=v
        return tuple(x%N for x in low)
    def pad(Y):
        return list(Y)+[0]*(m-len(Y))
    def mul(Y,Z):
        return red(conv(pad(Y),pad(Z)))
    def power(Y,n):
        V=(1,)+(0,)*(d-1)
        while n:
            if n%2:V=mul(V,Y)
            Y=mul(Y,Y)
            n//=2
        return V
    def sub(Y,j):
        W=[0]*m
        for i,x in enumerate(Y):W[(i*j)%m]+=x
        return W
    def norm(Y):
        B=power(Y,0)
        for i in range(d):
            B=mul(power(B,c),red(sub(Y,pow(c,i,m))))
        return B
    # Taking residues before raising to m does not omit any local root.
    S=[set() for _ in range(k+2)]
    for Z in product(range(a),repeat=d):
        T=power(Z,m)
        for i in range(1,k+2):
            S[i].add(red(T,a**i))
        W=[z+a*((7*j+sum(Z))%a) for j,z in enumerate(Z)]
        assert power(W,m)==T
    unitcounts=[sum(sum(z)%a!=0 for z in S[i]) for i in range(1,k+2)]
    expect=[a-1]+[(a-1)*a**((a-1)*a**(i-2)-i) for i in range(2,k+2)]
    assert unitcounts==expect
    print('unit images',*unitcounts)
    rows=[]
    for p in fk.inert_primes(7,4000):
        if p<=5 or (p-1)%m:continue
        w=next(t for t in range(2,p) if pow(t,m,p)==1 and pow(t,m//a,p)!=1)
        Y,e=jacobi(p,m,w,c)
        check(Y,p,c,[(p,w,1)],e)
        rows.append((p,w,Y,e))
        if len(rows)==12:break
    assert len(rows)==12
    hist=[0]*(k+1)
    def trial(Y,slots):
        T=norm(Y)
        passed=0
        for i in range(1,k+2):
            t=a**(i-1)
            # Compare only fixed bases using equality of the indicated powers.
            if t==1:want=True
            else:
                p,w,u,E=slots[0]
                assert E==1
                # Lift the other position's root of unity into this position.
                if len(slots)==1:rhs=1
                else:
                    r,z,v,F=slots[1]
                    rhs=next(pow(w,-F*j*(m//t),p) for j in range(t)
                             if pow(z,j*(m//t),r)==pow(a,(r-1)//t,r))
                want=pow(a,(p-1)//t,p)==rhs
            good=red(T,a**i) in S[i]
            assert good==want,(a,m,i,slots)
            passed+=good
        hist[passed-1]+=1
    for p,w,Y,e in rows:
        trial(Y,[(p,w,e,1)])
    for (p,w,Y,e),(r,z,Z,f) in combinations(rows,2):
        for h in range(m):
            V=conv(Y,sub(Z,-h))
            check(V,p*r,c,[(p,w,1),(r,z,-h)],(e-h*f)%m)
            trial(V,[(p,w,e,1),(r,z,f,-h)])
    assert min(hist)>0
    print('m c residues images counts by last successful L',m,c,a**d,
          *(len(x) for x in S[1:]),'|',*hist)
    return (k+1)*sum(hist)

if __name__=='__main__':
    print('local checks',sum(instance(a,k) for a,k in [(3,1),(5,1),(3,2)]))
    print('PASS')
