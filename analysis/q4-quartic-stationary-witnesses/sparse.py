# sparse.py — independent replay of the quartic screen and sparse character
from itertools import combinations, product
from math import comb

p=1009
A=(0,1,681,545,869,391,607,689,126,884,900,981,991,686,169,759,557,911)
inv=[0]+[pow(x,-1,p) for x in range(1,p)]
root={x*x%p:x for x in range(1,p)}
chi=lambda x: 0 if x%p==0 else (1 if x%p in root else -1)
G={(u+439*v)%p:comb(4,(4+u)//2)*comb(4,(4+v)//2)
   for u,v in product(range(-4,5,2),repeat=2)}
assert len(G)==25 and 439**2%p==2
assert [chi(a) for a in (-1,2,11,303)]==[1,1,-1,1]
del G[0]
W={g*g%p:w for g,w in G.items()}
C=-inv[2]%p

def quartics(sgn):
    beta=inv[16*sgn%p]
    lines=[[(beta*s*a%p,beta*s%p) for s in W] for a in A]
    lower=sq=bad=0
    for i,j,k in combinations(range(18),3):
        for (x,s),(y,t),(z,u) in product(lines[i],lines[j],lines[k]):
            a,b=inv[4]+z-x-y,u-s-t
            U,V,T=a*a+z-4*x*y,2*a*b+u-4*(x*t+y*s),b*b-4*s*t
            v=T*T%p
            if not v:
                lower+=1
                continue
            B=(2*V*T-4*b*b*u)*inv[2*v%p]%p
            Q=((V*V+2*U*T-4*(b*b*z+2*a*b*u))*inv[v]-B*B)*inv[2]%p
            if (2*U*V-4*(2*a*b*z+a*a*u)-2*v*B*Q)%p: continue
            if (U*U-4*a*a*z-v*Q*Q)%p: continue
            sq+=1
            bad+=chi(B*B-4*Q)==-1
    return lower,sq,bad

def counts(sgn):
    beta=inv[16*sgn%p]
    smooth=odd=cluster=mixed=im=trace=0
    for z in range(p):
        delta=[(z+a)%p for a in A]
        at_cluster=0 in delta
        pts=[(inv[d],{g*root[beta*d%p]%p:m for g,m in G.items()})
             for d in delta if beta*d%p in root]
        assert (len(pts)==(17 if at_cluster else 18))==(z==0)

        def put(vals,weight):
            nonlocal cluster,trace
            if not weight: return
            weight*=18*36**(3-len(vals))
            cluster+=weight
            if z: return
            b=1
            for j in range(1,len(vals)+1):
                b=b*(3-2*j)*inv[2*j]%p
                h=2*b*sum(q*pow(r,j,p) for q,r in vals)%p
                if h:
                    trace+=chi(h)*weight
                    return
            raise AssertionError("contact bound")

        if at_cluster:
            for r,M in pts:
                put([(C,r)],M.get(C,0))
            for (r,M),(s,N) in combinations(pts,2):
                for a,m in M.items():
                    b=(C-a)%p
                    put([(a,r),(b,s)],m*N.get(b,0))
            for (r,M),(s,N),(t,K) in combinations(pts,3):
                for a,m in M.items():
                    for b,n in N.items():
                        c=(C-a-b)%p
                        put([(a,r),(b,s),(c,t)],m*n*K.get(c,0))
            ns=[d for d in delta if chi(d)==-1]
            for x,y in combinations(ns,2):
                for a,m in W.items():
                    n=W.get(a*x*inv[y]%p,0)
                    if not n: continue
                    for r,M in pts:
                        k=M.get(C,0)
                        if not k: continue
                        h=((C*r)**2-beta*a*x*(inv[x]-inv[y])**2)%p
                        assert h
                        mixed+=36*m*n*k
                        im+=18*m*n*k*(chi(h)==-1)
        else:
            for (r,M),(s,N) in combinations(pts,2):
                a=-C*s*inv[(r-s)%p]%p
                smooth+=1296*M.get(a,0)*N.get((C-a)%p,0)
            for (r,M),(s,N),(t,K) in combinations(pts,3):
                q=inv[(s-t)%p]
                for a,m in M.items():
                    b=(-r*a-t*(C-a))*q%p
                    c=(C-a-b)%p
                    count=m*N.get(b,0)*K.get(c,0)
                    if (a*r*r+b*s*s+c*t*t)%p: smooth+=36*count
                    else: odd+=count
    assert odd==0
    D=smooth+cluster+mixed
    return D,trace,D-4*im,(D-2*im+trace)//2,(D-2*im-trace)//2,im,im

assert quartics(1)==(117504,22,0) and quartics(-1)==(117504,18,0)
out=[counts(s) for s in (1,-1)]
assert out==[(424677870,-1503612,424636398,211576761,213080373,10368,10368),
             (417099672,-5977638,416871576,205503993,211481631,57024,57024)]
print(out)
