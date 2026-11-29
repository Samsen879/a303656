from collections import Counter,defaultdict
from itertools import product
from math import gcd,lcm
from hashlib import sha256
from support import support

def bound(q,v,h,T,dirs,phys=0):
    assert 0<=v<q and 0<=h<q
    E=0;cost=0
    for k,m in enumerate(sorted(dirs.values()),1):
        cost+=m
        U=max(k*(q-1-a-b)+min(k*a,k*b,a*b)+(1-i)*(1-j)
              for i in range(min(1,v)+1) for j in range(min(1,h)+1)
              for a,b in [(v-i,h-j)])
        E=max(E,U-cost)
    return q*(v+h)-v*h+T+E+q*phys

def verify():
    R,W,order,stage,rem,stable,fresh=support()
    F={(q,p):v for q,p,*v in (list(map(int,s.split())) for s in open('caps.out'))}
    assert all(len(t)==324 for t in F.values()) and stable==381 and fresh==63
    fail=[]
    targets={103:80,107:17,113:106,109:439,127:262,131:389,311:49007}
    with open('states.tsv','w') as out:
        for j,q,e,U,z in order:
            if q not in targets or j!=2 or e!=1:continue
            A=[];v=h=phys=0
            for p in U|W[q]:
                m,a,b,_,_=R[p]
                assert a%(q*q) and b%(q*q)
                if m!=p:
                    assert p==q
                    phys+=1;continue
                if a%q:
                    assert b%q==0;h+=1;continue
                if b%q:
                    assert a%q==0;v+=1;continue
                g=pow(9,(a//q)*pow(a//q,-1,q),p)
                k=pow(5**18,(b//q)*pow(b//q,-1,q),p)
                slope=next(d for d in range(1,q) if pow(g,d,p)==k)
                L=lcm(a//gcd(a,9),b)
                assert L%q==0 and L%2==1
                A.append((p,L,slope,F[q,p]))
            S=[];raw=[]
            for i,(c,d,r) in enumerate(product(range(2),range(18),range(9))):
                T=0;Z={}
                for p,L,slope,cap in A:
                    k=cap[i];T+=k
                    t=pow(3,(c+2*r)*L,p)*pow(5,-d*L,p)%p
                    if t==p-1:Z[slope]=min(k,Z.get(slope,k))
                bad=bound(q,v,h,T,Z,phys)
                s=q*q-bad
                fields=(q,c,d,r,v,h,T,len(Z),sum(Z.values()),phys,bad,s)
                out.write('\t'.join(map(str,fields))+'\n')
                raw.append(s)
                if (c,d,r) not in ((1,0,4),(1,9,4)):
                    S.append(s)
                if s<=0:fail.append((q,c,d,r,s))
                if q==107 and s==17:print('tight',fields,flush=True)
            print('grid',q,len(U),len(W[q]),min(S),min(raw),flush=True)
            if q in (103,107,109,113):
                assert min(S)==targets[q]
            else:
                assert min(S)>=targets[q]
                C=[]
                for c,d in product(range(2),range(18)):
                    o=(18*c+d)*9
                    T=0;Z={}
                    for p,L,slope,cap in A:
                        k=max(cap[o:o+9]);T+=k
                        if any(pow(3,(c+2*r)*L,p)*pow(5,-d*L,p)%p==p-1 for r in range(9)):
                            Z[slope]=min(k,Z.get(slope,k))
                    C.append(q*q-bound(q,v,h,T,Z,phys))
                print('unconditioned over x mod9',q,min(C),flush=True)
                assert min(C)>=targets[q]
    assert {tuple(t[:4]) for t in fail}=={
        (q,1,d,4) for q in (103,107,109,113) for d in (0,9) if (q,d)!=(113,9)}
    print('excluded',fail)
    print('states SHA256',sha256(open('states.tsv','rb').read()).hexdigest())
    p,q=643,107
    _,a,b,_,_=R[p]
    H={pow(9,(a//q)*j,p) for j in range(q)}
    k=lcm(a//gcd(a,9),b)
    for c,d,r in ((0,0,0),(1,0,4),(1,6,4),(1,9,4),(0,17,8)):
        z=pow(3,(c+2*r)*k,p)*pow(5,-d*k,p)%p
        seen=set()
        v=0
        for t in range(1,p):
            if pow(t,k,p)!=z:continue
            typ=pow(t,q,p)
            if typ in seen:continue
            seen.add(typ)
            C=Counter(pow((1+t*h)%p,q,p) for h in H)
            v=max(v,max(count for val,count in C.items() if val))
        assert F[q,p][(18*c+d)*9+r]==v
    m=169
    assert pow(9,3,m)==1+4*13 and pow(5,36,m)==1+3*13
    actual={(u,v) for u,v in product(range(13),repeat=2)
            if (pow(9,3*u,m)+pow(5,36*v,m))%m==15}
    assert actual=={(u,v) for u,v in product(range(13),repeat=2) if (4*u+3*v)%13==1}
    assert len(actual)==13

if __name__=='__main__':verify()
