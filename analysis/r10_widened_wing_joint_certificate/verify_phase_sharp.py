from itertools import product
from math import isqrt, lcm, prod
from collections import Counter
from functools import cache
from fractions import Fraction as F

@cache
def fac(n):
    f={}
    for d in range(2,isqrt(n)+1):
        if d*d>n: break
        while n%d==0:
            f[d]=f.get(d,0)+1
            n//=d
    if n>1: f[n]=1
    return f

def order(z,p,m):
    a=p-1
    for q in fac(a):
        while a%q==0 and pow(z,a//q,p)==1: a//=q
    return p*a if p!=m and pow(z,a,m)!=1 else a

def row(p):
    m=p if p%4==3 else p*p
    a,b=order(9,p,m),1 if p==5 else order(5**18,p,m)
    f=fac(lcm(a,b))
    q=max(f,default=1)
    return a,b,q,f.get(q,0)

R={p:row(p) for p in range(5,29282) if fac(p)=={p:1}}
def per(P):
    return tuple(lcm(*(R[p][j] for p in P)) for j in (0,1))
H={p for p,(_,_,q,e) in R.items() if p<=12251 and p>=q*q}
B=H|{p for p,(_,_,q,e) in R.items() if q<=103 and p<q*q}|{12323,12343}
E=fac(lcm(*per(B)))
assert max(2*q**(e+1) for q,e in E.items())==29282
L={p for p,(_,_,q,e) in R.items() if e<=E.get(q,0) and p<2*q**(e+1)}
C=L-B
assert (len(H),len(B),len(L),len(C),max(C))==(245,347,205,20,20807)
assert per(B|C)==per(B)

def peel(P):
    P=set(P)
    T=[]
    while P:
        G={}
        for p in P:
            for j,o in enumerate(R[p][:2]):
                for q,e in fac(o).items():
                    a,S=G.get((j,q),(0,set()))
                    if e>a: G[j,q]=e,{p}
                    if e==a: S.add(p)
        A=[(j,q,e,S) for (j,q),(e,S) in sorted(G.items()) if len(S)<q]
        if not A: break
        for j,q,e,S in A:
            S=S&P
            if S:
                T.append((j,q,e,S))
                P-=S
    old=set(P)
    for j,q,e,S in reversed(T):
        assert not old&S and 0<len(S)<q and per(old)[j]%q**e
        assert all(fac(R[p][j])[q]==e for p in S)
        old|=S
    assert old==set(P)|set().union(*(S for _,_,_,S in T))
    return P,T

P,T=peel(B|C)
assert P==peel(B)[0] and len(T)==35 and len(P)==77
assert per(P)==(1206079875,134008875)
assert set().union(*(S for _,_,_,S in T))|P==B|C
loss=prod(F(q-len(S),q) for _,q,_,S in T)
Q={p for p in P if all(v%17 for v in R[p][:2])}
assert len(Q)==58 and all(p%4==3 for p in P) and per(P)==tuple(17*v for v in per(Q))

def cap(p,c,d):
    a,b=R[p][:2]
    X=sum(1<<(3**c*pow(9,i,p)%p) for i in range(a))
    Y=sum(1<<(-pow(5,d+18*j,p)%p) for j in range(b))
    m=(1<<p)-1
    return F(max((X&((Y<<t | Y>>(p-t))&m)).bit_count()
                 for t in range(p)),a*b)

G=({7,19,163},{11,151,251,2251},{23,67})
assert [per(S) for S in G]==[(81,3),(125,125),(11,11)]
def mass(c,d):
    A={p:cap(p,c,d) for p in Q}
    b=[1-sum(A[p] for p in S) for S in G]
    assert min(b)>0
    return prod(b)-sum(A[p]*prod(v for q,v in zip((3,5,11),b)
                                 if all(t%q for t in R[p][:2]))
                       for p in Q-set.union(*G))
assert min(mass(c,d) for c,d in product(range(2),range(18)))==F(320783061607,2959034203125)

K=P-Q
assert len(K)==19
axis={p for p in K if R[p][0]%17}
assert axis=={2551,4591} and all(R[p][1]%17==0 for p in axis)
data={}
for p in K-axis:
    assert all(v%17==0 for v in R[p][:2]) and (p-1)%289!=0
    z,w=[pow(a,(p-1)//17,p) for a in (3,5)]
    assert z!=1 and w!=1
    U=[pow(z,j,p) for j in range(17)]
    D={}
    for x in range(1,p):
        if x not in D: D.update((x*u%p,x) for u in U)
    k=max(Counter((D[x],D[(1-x)%p]) for x in range(2,p)).values())
    data[p]=(U.index(w),k)
bad=[]
for c,d in product(range(2),repeat=2):
    ranks={}
    for p,(a,k) in data.items():
        if pow(-3**c*5**d,(p-1)//2,p)==1: ranks[a]=min(k,ranks.get(a,k))
    bad.append(34+sum(k for _,k in data.values())+sum(max(0,15-k) for k in ranks.values()))
assert bad==[85,168,208,172]
directions=len({a for a,_ in data.values()})
points=sum(k for _,k in data.values())
assert (directions,points)==(11,51)
assert 289-(34+15*directions+points)==39
alpha=F(320783061607,2959034203125)*F(81,289)*loss
assert alpha==F(51273669447017696833044480,36016091439359041843602617716681813)
p=131071
assert fac(p)=={p:1} and row(p)==(65535,21845,257,1) and p<2*257**2
assert (pow(9,per(B)[0],p)+1)%p==104694

# Check actual ascending cohorts, including a gap in the 3-depths,
# a y-only group before an x group, and a physical split prime.
def cohort(q,e):
    candidates=[1+2*j*q**e for j in range(1,q)]
    if e==1 and q%4==1: candidates.append(q)
    return sorted(p for p in candidates if p>=5 and fac(p)=={p:1}
                  and row(p)[2:]==(q,e))

def mod(p):
    return p if p%4==3 else p*p

def depths(z,q):
    return fac(z).get(q,0)

def label(p,x,y):
    m=mod(p)
    return (pow(9,x,m)+(0 if p==5 else pow(5,18*y,m)))%m

assert E[2]==4 and all(not cohort(2,e) for e in range(1,5))
assert cohort(3,7)==cohort(3,8)==[] and cohort(3,9)==[39367]
assert E[3]==6 and depths(per(B)[0],3)==6
old_x=per(B)[0]
assert pow(9,old_x*27,39367)==1 and pow(9,old_x*9,39367)!=1

live=B|C
x=[0,0]
target={p:0 for p in live}
for q,e in ((3,9),(73,2),(109,1),(257,1)):
    S=cohort(q,e)
    # At 257 test the single formerly held-out row.
    if q==257: S=[131071] if 131071 in S else []
    assert S and len(S)<q and not live&set(S)
    for p in S: R[p]=row(p)
    assert all(depths(v,q)<e for v in per(live))
    Y=[p for p in S if depths(R[p][0],q)<e]
    X=[p for p in S if p not in Y]
    if (q,e)==(73,2): assert 159871 in Y and 95923 in X
    if (q,e)==(109,1): assert 109 in X and mod(109)==109**2
    for j,group in ((1,Y),(0,X)):
        if not group: continue
        old=per(live)
        if (q,e,j)==(73,2,0):
            assert depths(old[0],73)==1 and depths(old[1],73)==2
        step=lcm(old[j],*(R[p][j]//q for p in group))
        assert step%old[j]==0 and depths(step,q)==e-1
        z=(9,5**18)[j]
        if (q,e,j)==(109,1,0):
            assert pow(z,step,109)==1 and pow(z,step,109**2)!=1
        for p in group:
            assert depths(R[p][j],q)==e
            assert pow(z,step,mod(p))!=1 and pow(z,step*q,mod(p))==1
        candidates=[]
        for k in range(q):
            u=x.copy()
            u[j]+=k*step
            if all(label(p,*u)!=2 for p in group): candidates.append(u)
        assert len(candidates)>=q-len(group)
        x=candidates[0]
        live.update(group)
        target.update(dict.fromkeys(group,2))
        assert all(label(p,*x)!=target[p] for p in live)
print("anchors PASS; 17 bad caps",bad,"; crude survivors 39")
print("reverse groups",len(T),"; alpha_* =",alpha)
print("ascending digit controls PASS")
