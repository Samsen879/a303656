# Replay: TMPDIR="$PWD/.work" timeout 7200 python3 -I -B -S code/siftrest.py | cmp - code/receipts/siftrest.txt
"""Integer upper bounds for weighted p with q=P+(D)<P+(M)=s. See SIFTREST.md."""
from math import comb, isqrt, prod
from itertools import accumulate

G = 1 << 224
RG = 10**30
SM = (3,5,7,11,13,17,19,23,29,31)
LG = 4
NMAX = 256
A = 24
K = LG*NMAX
def up(x,y=G):
    return -(-x//y)
def ceil2(x):
    return (x-1).bit_length()

def small():
    V = [(1,1,0)]
    for p in SM:
        V += [(v*p,phi*(p-1),a+1) for v,phi,a in V]
    assert len(V)==1024
    L = [[0,0,0] for _ in range(40)]
    T = [[] for _ in range(11)]
    for v,phi,a in V:
        u = v.bit_length()-1
        row = L[u]
        row[0] += up(G,3**a*phi)
        row[1] += up(G,3**a)
        row[2] += up(G,3**a*v)
        T[a].append((u,up(G,v)))
    supports=[]
    for seg in T:
        arr=[]
        for u in sorted(set(u for u,_ in seg)):
            arr.append((u,sum(c for h,c in seg if h==u)))
        supports.append(arr)
    return [(u,*z) for u,z in enumerate(L) if z[0]],supports

def sieve():
    S = bytearray([1])*(1<<A)
    S[0]=S[1]=0
    for p in range(2,1+(1<<(A//2))):
        if S[p]:
            S[p*p::p] = bytes(1+((1<<A)-1-p*p)//p)
    return S

def weightbands(S):
    # Each tuple stores floor(4 log_2(l)), count, and sums of 1/l, 1/(l-1), also min(l)
    bands=[]; factors=[]; weights={}
    for n in range(6,A+1):
        h = old = -1
        count = Z = Y = 0
        for l in range(max(37,(1<<(n-1))+1),1<<n,2):
            if not S[l]:
                continue
            h = ((l*l)**2).bit_length()-1
            if h!=old:
                bands.append([h,0,0,0,l]);old=h
            C = up(G,l)
            row=bands[-1]
            row[1]+=1
            row[2]+=C
            row[3]+=up(G,l-1)
            count+=1; Z+=C; Y+=up(G,l*l*(l-1))
            if n<=8:
                factors.append(l)
        weights[n]=(count,Y,Z)
    for n in range(A+1,256):
        # Every prime in this interval divides (2^n choose 2^(n-1)).
        count=((1<<n)-1)//(n-1)
        weights[n]=(count,up(count*G,1<<(3*n-3)),up(count*G,1<<(n-1)))
    return bands,factors,weights

def truncated(rows,which,km):
    # Ordered powers then /t!, up; indexed by strict upper bit length.
    a=[G]+[0]*(K-1) if which!=1 else [1]+[0]*(K-1)
    tab=[[a[0]]*(NMAX+1)]
    for t in range(1,km+1):
        b=[0]*K
        for row in rows:
            i,c=row[0],row[which]
            for h in range(i,K):
                b[h]+=a[h-i]*c
        den=t if which==1 else t*G
        # For counts, keep exact ordered powers separate, to avoid ceiling at each degree.
        if which==1:
            a=b
            q=list(accumulate(a))
            f=prod(range(1,t+1))
            tab.append([0]+[up(q[j*LG-1],f) for j in range(1,NMAX+1)])
        else:
            a=[up(z,den) for z in b]
            q=list(accumulate(a))
            tab.append([0]+[q[j*LG-1] for j in range(1,NMAX+1)])
    return tab

def geo(a,h,p):
    # x^h/(1-x^h/p) times a with lengths capped at K.
    b=[0]*(K+1)
    for i in range(h,K):
        b[i]=a[i-h]+up(b[i-h],p)
    b[K]=up(p*sum(a[K-h:])+sum(b[K-h:K]),p-1)
    return b

def smooth(rows,km):
    a=[G]+[0]*K
    for p in SM:
        v=geo(a,ceil2(p**LG),p)
        a=[x+up(y,p) for x,y in zip(a,v)]
    tab=[]
    for t in range(km+1):
        if t:
            b=[0]*(K+1)
            for h,_,c,_,p in rows:
                b=[x+y*c for x,y in zip(b,geo(a,h+1,p))]
            a=[up(x,t*G) for x in b]
        tab.append(list(accumulate(a[::-1]))[::-1][::LG])
    return tab

def precalc(rows,km):
    # lower length witness sums, upper length N/v sums
    return truncated(rows,2,km),truncated(rows,3,km),truncated(rows,1,km),smooth(rows,km)

def prepare():
    S=sieve()
    rows,P,W=weightbands(S)
    assert sum(x[1] for x in rows)==sum(S)-11
    assert P[0]==37 and P[-1]==251
    P0=[1]
    for p in P:
        P0.append(P0[-1]*p)
    assert P0[-1]>2**255
    km=next(i-1 for i,z in enumerate(P0) if z>=2**255)
    L=[v.bit_length()-1 for v in P0]
    KM=[max(i for i,v in enumerate(L) if v<h) for h in range(1,256)]
    KM=[0]+KM
    combs=[[comb(a,b) for b in range(km+1)] for a in range(km+1)]
    V,T=small()
    all_r=sorted(((4**a*3**(10-a)<<m,a,m) for a in range(11) for m in range(1,km+1)),reverse=True)
    return rows,W,L,KM,combs,V,T,all_r

def cell(j,n,prep,tables,full_index=False):
    rows,W,L,KM,combs,V,T,all_r=prep
    R,F,E,S=tables
    count,ys,zs=W[n]
    U=j-n+1
    if U<=7: # N has a prime factor >=251
        return 0,0,0,0
    km=KM[U]
    N=A if full_index else min(n,A)
    pad=17 if full_index else 10
    ma=up(1022*ys,j*1000)
    er=up(449*count*(isqrt(2*G*G)+1 if j%2 else G),100*j*(1<<((j+1)//2)))
    # cap using a global indicator and the joint support tail
    g0=ma+er*(n+pad-1)
    left=g0
    raw=0
    for val,a,k in all_r:
        if k>km: continue
        u=T[a][0][0]
        if L[k]+u>=U: continue
        cap=up(4*zs*sum(c*R[k][U-h] for h,c in T[a] if h+L[k]<U),3*G*G)
        lump=min(cap,left)
        raw+=val*lump
        left-=lump
        if not left: break
    raw=up(raw,3**10)
    # expand small prime powers, count the number of distinct large prime factors.
    result=0
    for u,x,y,z in V:
        Q=U-u
        if Q<=L[1]:break
        kmax=KM[Q]
        A0=up(ma*x);B0=up(er*y)
        G0=A0+B0*(n+pad+u)
        cap=[0]*(kmax+2)
        for k in range(kmax,0,-1):
            t=up(4*R[k][Q],3)
            if n<=A or full_index:
                t=min(t,S[k][max(0,Q-3)])
            cap[k]=cap[k+1]+up(zs*z*t,G*G)
        for m in range(1,kmax+1):
            cap[m]=min(G0,cap[m])
        tmax=min(kmax,(j//2-3*n-u+8)//5)
        if tmax>0:
            for t in range(1,tmax+1):
                hhi=min(t*N,Q,j//2-3*n-u+8)
                if hhi<=L[t]: continue
                base=j//2-3*n-u
                hs={min(hhi,base+d) for d in (-8,-4,0,4,8)}
                for h in hs:
                    if h<=L[t]:continue
                    value=up(A0*F[t][h])+B0*(n+u+h+pad)*E[t][h]
                    if h>=t*N or h>=Q:
                        for m in range(t,kmax+1):
                            cap[m]=min(cap[m],up(value,combs[m][t]))
                    else:
                        for m in range(max(t,up(t*Q,h)),kmax+1):
                            den=1+combs[m][t]*(m*h-t*Q)//(m*(h-L[t]))
                            cap[m]=min(cap[m],up(value,den))
        cost=min(cap[1],G0)
        for m in range(1,kmax+1):
            if m>1: cap[m]=min(cap[m-1],cap[m])
            cost+=cap[m]<<(m-1)
        result+=cost
    return up(5*min(result,raw),2),up(5*result,2),up(5*raw,2),5*g0

def main():
    prep=prepare()
    rows,weights,L,KM,*_=prep
    print('scale',G,RG,LG,NMAX)
    print('support',len(L),KM[-1],sum(z[1] for z in rows))
    count=0
    for n in range(9,81):
        if n<=A:
            tab=precalc([x for x in rows if x[0]<n*LG],KM[-1])
        print('prime',n,*weights[n])
        for j in range(max(41,16*(n-1)//5+1),256):
            assert 16*(n-1)<5*j and j-n+1>7
            val=cell(j,n,prep,tab)
            print('cell',j,n,*(up(v*RG) for v in val))
            count+=1
    print('done',count)
if __name__=='__main__':
    main()
