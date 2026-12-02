import numpy as np
from fractions import Fraction as F
from itertools import accumulate
from bisect import bisect_right
from hashlib import sha256
from json import dumps
from math import lcm
from collections import Counter
from itertools import product
from math import prod
P=(7,19,31,11,71)
phases=list(product(range(2),range(18)))
RR=list(product(range(31),range(11),range(71)))
LL=list(product(range(7),range(19)))
def label(phi,u,v,p):
    return (pow(3,phi[0]+2*u,p)+pow(5,phi[1]+18*v,p))%p
def prepare(phi):
    g7={label(phi,r,0,7):r for r in range(3)}
    g19={label(phi,u,0,19):u%3 for u in range(9)}
    g31={label(phi,u,0,31):(u%3,u%5) for u in range(15)}
    g11=[{label(phi,i,v,11):v for v in range(5)} for i in range(5)]
    g71=[{label(phi,u,v,71):v for v in range(5)} for u in range(35)]
    left=[tuple(0 if g7.get(a,-1)==r else 3-int(g19.get(b,-1)==r)
                for r in range(3)) for a,b in LL]
    right=[]
    for b,c in product(range(11),range(71)):
        d=[g11[i].get(b,-1) for i in range(5)]
        cells=tuple(5-len({d[u%5],g71[u].get(c,-1)}-{-1}) for u in range(35))
        col=tuple(tuple(cells[i+5*((j-i)*3%7)] for j in range(7)) for i in range(5))
        sums=tuple(map(sum,zip(*col)))
        right.append((sums,col))
    def packet(a,b,c):
        sums,col=right[71*b+c]
        r,i=g31.get(a,(-1,0))
        return (sums,r,col[i] if r>=0 else ())
    return left,packet
def score(p):
    b,r,col=p
    return tuple(sum(b)-(sum(col) if j==r else 0) for j in range(3))
def vector(a,p):
    b,r,col=p
    return tuple(a[h%3]*(b[h%7]-(col[h%7] if h%3==r else 0))
                 for h in range(21))
def eligible(r):
    return [i for i,(c,d) in enumerate(phases)
            if (1,2,2,0,1,2,0,0)[(r-3**c-5**d)%8]
            and ((r-5**d)%3 or (r-5**d)%27 in (9,18))]
prepared=[prepare(phi) for phi in phases]


# Global common-address classes; right profiles retain a phase-specific histogram.
P5=(43,127,211,631,883)
M=prod(P)
rs=np.array([[score(p(*t)) for l,p in prepared] for t in RR],dtype=np.int16)
cs,ri=np.unique(rs.reshape(len(RR),108),axis=0,return_inverse=True)
ng=len(cs)
cs=cs.reshape(ng,36,3)
assert ng==7552
lhs=np.array([l for l,p in prepared],dtype=np.int16)
keys=[]; kscores=[]
for i,(l,p) in enumerate(prepared):
    ua,ai=np.unique(lhs[i],axis=0,return_inverse=True)
    right=np.array([vector((1,1,1),p(*t)) for t in RR],dtype=np.int16)
    ub,bi=np.unique(right,axis=0,return_inverse=True)
    # Coalesce (right profile, right class); order by right profile.
    c,counts=np.unique(bi*ng+ri,return_counts=True)
    br,rc=divmod(c,ng)
    start=np.flatnonzero(np.r_[True,br[1:]!=br[:-1]])
    assert len(start)==len(ub) and np.array_equal(br[start],np.arange(len(ub)))
    T=(ua[:,None,np.arange(21)%3]*ub[None,:,:]).reshape(-1,21)
    keys.append((ai,rc,counts,start,len(ua),len(ub),T))
    assert 3*int(lhs[i].max())*int(cs[:,i,:].max()) < 2**15
    kscores.append(lhs[i]@cs[:,i,:].T)
def digest(arrays):
    h=sha256()
    for x in arrays:
        a=np.ascontiguousarray(x,dtype="<i8")
        h.update(dumps(list(a.shape),separators=(",",":")).encode("ascii")+b"\n")
        h.update(a.tobytes())
    return h.hexdigest()

packet_arrays=[lhs,cs,ri]+[a for key in keys for a in key if isinstance(a,np.ndarray)]
print("packet classes and sha256",ng,digest(packet_arrays),flush=True)
def pcoef(p):
    return F(p,(p-1)**2)
def target_rep(p):
    s=pow(5,18*21,p)
    assert s!=1 and pow(s,5,p)==1
    a=[i for i in range(p) if i==min(i*pow(s,j,p)%p for j in range(5))]
    assert len(a)==1+(p-1)//5
    ix=np.full(p,-1,dtype=np.int64);ix[a]=np.arange(len(a))
    return len(a),ix
def counts(ids,lab,p):
    a=np.zeros((int(ids.max())+1,p),dtype=np.int64)
    np.add.at(a,(np.repeat(ids,7),lab.ravel()),1)
    return a
def outer(A,p,ix,m):
    a=np.zeros((m,p),dtype=np.int64)
    for v in A:
        support=np.flatnonzero(v)
        left=support[ix[support]>=0]
        a[np.ix_(ix[left],support)]+=v[left,None]*v[None,support]
    return a
def rownorm(a):
    return int(np.abs(a).sum(axis=1).max())
def structures(phi,lattice):
    # lattice[u,v,pindex], v-major coordinate before fixing its mod-5 digit.
    pc=(0,1,4)
    ps=np.array([P5[j] for j in pc],dtype=np.int64)
    labs=lattice[:63,::5,:][:,:,pc]
    total=np.ones((63,63,7,7),dtype=np.int64)
    for j,p in enumerate(ps):
        z=labs[:,:,j]
        total *= (p-2+(z[:,None,:,None]==z[None,:,None,:]))
    den=49*prod((int(p)-1)**2 for p in ps)
    ceiling=49*prod(map(int,ps))*prod(int(p)-1 for p in ps)
    assert 36*63*max(den,ceiling)<2**63
    G=prod(map(int,ps))*total.sum(axis=(2,3))-den
    I=np.arange(63)%21
    K=G.reshape(63,3,21).sum(axis=1)
    H=K.reshape(3,21,21).sum(axis=0)
    AC=25*F(rownorm(9*G-3*(K[:,I]+K[:,I].T)+H[I[:,None],I]),9*den)
    comps=[(K,3*den,25,3)]
    for j,A,b in ((2,105,3),(3,315,1)):
        p=P5[j]
        T=lattice[:A,:,j].reshape(A,7,5).transpose(0,2,1).reshape(5*A,7)
        assert (np.sort(T,axis=1)[:,1:]>np.sort(T,axis=1)[:,:-1]).all()
        u=np.repeat(np.arange(A),5)
        v=np.tile(np.arange(5),A)
        assert 172*T.size**2<2**63
        H=counts(u%21,T,p)
        m=5*A//21
        reps=lattice[:A,::5,j]
        M=p*H[:,reps].sum(axis=2).T-49*m
        comps.append((M,49*m*(p-1)**2,5*b,m//5))
        s=pow(5,18*21,p)
        d=next(a for a in range(A) if pow(9,a,p)==s)
        assert d%21==0
        # Verify that the representative gives every original linear coefficient.
        assert np.array_equal(p*H[:,T].sum(axis=2).T-49*m,M[(u-v*d)%A])
        nr,ix=target_rep(p)
        OH=outer(H,p,ix,nr)
        eye=counts(np.arange(5*A),T,p)
        OE=outer(eye,p,ix,nr)
        if j==2:
            AF=3*pcoef(p)*F(rownorm(25*OE-OH),25*49)
        else:
            OC=outer(counts(u%63,T,p),p,ix,nr)
            OF=outer(counts(5*(u%105)+v,T,p),p,ix,nr)
            # Integer numerators of T_C,T_F,T_H, common denominator 75*49.
            TC,TF,TH=3*OC-OH,25*OF-OH,75*OE-3*OC-25*OF+OH
            sig=pcoef(p)*F(rownorm(4*TC+2*TF+TH),4*75*49)
    return comps,sorted((AC+sig,AF+2*sig,4*sig),reverse=True), (AC,AF,sig)

Ssets=[tuple(i for i in range(5) if mask>>i&1) for mask in range(32)]
W=[prod(P5[i]-2 for i in range(5) if i not in S) for S in Ssets]
Dm=prod(P5)
d5=prod(F(p-1,p) for p in P5)
d0=F(prod(p-1 for p in P),M)
K=F(15007470831624601,14371504259765625)
fac=[1+F(p-(7-j),p*p*(6-j)) for j,p in enumerate(P5)]
K5=K/prod(fac)
C0,D0,E0=(F(n,10**24) for n in (271772074279126736580,759407019371064967,291803558458345998))
alpha,beta=E0/(1-E0),(C0-D0)/(1-E0)
R=10**20
frozen=dict(P=P,Q=P5,K=[K.numerator,K.denominator],
            variance=[int(x*10**24) for x in (C0,D0,E0)],
            Y=35801,R=R,seed_floor=1095,
            old=[224919250630854,227614963118998])
fd=sha256(dumps(frozen,sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
print("literal inputs sha256",fd,flush=True)
def rounded(x,up=True):
    den=x.numerator+x.denominator
    assert x>=0
    n=(R*x.numerator+(den-1 if up else 0))//den
    assert 0<=n<2**63
    return n
def cert_linear(T,M,d,b,m):
    # Round entries downward on a decimal grid; bound final error in both directions.
    A=10**15
    while True:
        Z=np.array([[(int(x)*A)//d for x in row] for row in M],dtype=np.int64)
        if 3*m*1575**2*max(1,int(np.abs(Z).max())) < 2**63:
            break
        A//=10
    s=T.astype(np.int64)@Z.T
    mass=T.astype(np.int64)
    total=np.zeros(len(T),dtype=np.int64)
    for h in range(21):
        x=s[:,h::21]
        assert x.shape[1]==m
        ds=-np.sort(-x,axis=1)
        prefix=np.c_[np.zeros(len(x),dtype=np.int64),ds.cumsum(axis=1)]
        q,r=np.divmod(mass[:,h],b)
        assert q.max()<=m and (r[q==m]==0).all()
        high=b*prefix[np.arange(len(x)),q]+r*ds[np.arange(len(x)),np.minimum(q,m-1)]
        total+=2*m*high-mass[:,h]*x.sum(axis=1)
    return total,m*A,F(1,A)

def fill_curves(tab):
    from collections import Counter
    ret=[]; peaks=[]
    for S in Ssets[1:]:
        c=sorted(Counter(tuple(row[i] for i in S) for row in tab).values(),reverse=True)
        ret.append(([0]+list(accumulate(c)),[0]+list(accumulate(x*x for x in c))))
        if len(S)==1: peaks.append(c[0])
    return ret,peaks
def fill(t,L):
    a,b=L
    j=bisect_right(a,t)-1
    return b[j]+(t-a[j])**2

def one_scores(i):
    c,d=phases[i]
    T,rev=np.unique(keys[i][-1],axis=0,return_inverse=True)
    good=np.flatnonzero(T.sum(axis=1)>=1095)
    TT=T[good]
    lat=np.stack([(np.array([pow(3,c+2*u,p) for u in range(315)])[:,None]
                   +[pow(5,d+18*v,p) for v in range(35)])%p for p in P5],axis=2)
    comps,qsort,params=structures((c,d),lat)
    AC,AF,sig=params
    assert qsort==[AC+sig,AF+2*sig,4*sig]
    L=[cert_linear(TT,M,d,b,m) for M,d,b,m in comps]
    den=lcm(*(x[1] for x in L))
    er=sum(x[2] for x in L)
    lin=[sum(int(x[j])*(den//d) for x,d,e in L) for j in range(len(TT))]
    caps,peaks=fill_curves(lat.reshape(-1,5).tolist())
    records={}
    for k in np.unique(TT.sum(axis=1)):
        k=int(k);t=7*k
        sq=[fill(t,x) for x in caps]
        old=F(W[0]*t*t+sum(w*x for w,x in zip(W[1:],sq)),Dm*t*t)/d5**2-1
        mixed=sum(prod(pcoef(P5[j]) for j in S)*F(x,t*t)
                  for S,x in zip(Ssets[1:],sq) if not (set(S)<={0,1,4} or S in ((2,),(3,))))
        ell=(1-sum(min(F(1,7),F(x,t)) for x in peaks))/d5
        assert 0<ell<=1
        records[k]=(old,mixed,ell)
    q=np.zeros((len(T),4),dtype=np.int64)
    q[:,0]=-1
    for j,row in enumerate(TT.tolist()):
        k=sum(row)
        old,mixed,ell=records[k]
        B=F(75*k-sum(t*t for t in row),75*k*k)
        BC=B-sum(F(t%25*(25-t%25),25*k*k) for t in row)
        BF=B-sum(F(t%3*(3-t%3),3*k*k) for t in row)
        xc=BC; xf=min(BF,B-xc); xh=B-xc-xf
        assert min(xc,xf,xh)>=0
        s=F(lin[j],den*k*k)+mixed+sum(w*x for w,x in zip(qsort,(xc,xf,xh)))
        a,b=s-er,s+2*er
        # Three scores: reference, downward and upward enclosures of the new certificate.
        if i==5 and row==[69,57,66,66,54,69,69,57,69,66,57,66,69,57,69,69,54,66,66,57,69]:
            native=F(8443569536215234231674973,98767908235762305225436800000)
            assert a<=native<=b<old
            print("native enclosure ok",flush=True)
        q[good[j]]=[rounded(alpha+beta*K5*d0*F(1575,k)*(1+v/ell),t!=1)
                    for t,v in enumerate((old,min(a,old),min(b,old),b))]
    return q[rev]
def run():
    Qs=[]
    for i in range(36):
        Qs.append(one_scores(i))
        if i%6==5: print("phase certificates",i+1,flush=True)
    print("score tables sha256",digest(Qs),flush=True)
    radix=10**9
    Hi,Lo=zip(*(np.divmod(q,radix) for q in Qs))
    assert M*max(int(np.abs(a).max()) for a in Hi+Lo)<2**63
    js=[tuple(eligible(r)) for r in range(216)]
    uniq=list(dict.fromkeys(js))
    assert len(uniq)==114
    out={}
    usedmax=0
    for ix,j in enumerate(uniq):
        best=kscores[j[0]].copy()
        winner=np.full(best.shape,j[0],dtype=np.uint8)
        for i in j[1:]:
            swap=kscores[i]>best
            best[swap]=kscores[i][swap]
            winner[swap]=i
        assert best.min()>=1095
        vals=[0]*4
        seen,non=0,0
        for i in j:
            u,v=np.nonzero(winner==i)
            if not len(u): continue
            ai,rc,counts,start,na,nb,T=keys[i]
            f=np.bincount(ai[u].astype(np.int64)*ng+v,minlength=na*ng).reshape(na,ng)
            wt=np.add.reduceat(f[:,rc]*counts,start,axis=1).ravel()
            seen+=int(wt.sum())
            assert (wt[Qs[i][:,0]<0]==0).all()
            non+=int(wt[Qs[i][:,3]>=Qs[i][:,0]].sum())
            for n,(a,b) in enumerate(zip(wt@Hi[i],wt@Lo[i])):
                vals[n]+=radix*int(a)+int(b)
        assert seen==M
        usedmax=max(usedmax,non)
        out[j]=vals
        if ix%12==11: print("selector lists",ix+1,flush=True)
    assert all(a[2]<a[0] for a in out.values())
    print("max pure-weighted non-improved count",usedmax,flush=True)
    j0=LL.index((3,3)); t0=RR.index((3,3,3)); cls=int(ri[t0])
    i=max(js[11],key=lambda i:(int(kscores[i][j0,cls]),-i))
    ai,rc,counts,start,na,nb,T=keys[i]
    lab=np.array(vector((1,1,1),prepared[i][1](3,3,3)))
    row=tuple(prepared[i][0][j0][h%3]*lab[h] for h in range(21))
    assert i==5 and sum(row)==1341
    r0=int(ai[j0])*nb+int(np.flatnonzero((T[int(ai[j0])*nb:(int(ai[j0])+1)*nb]==row).all(axis=1))[0])
    print("native seed score brackets 1e20:",*map(int,Qs[i][r0,:3]),flush=True)
    def up(a,b):
        return (a+b-1)//b
    for col in range(4):
        val=[out[j][col] for j in js]
        rounder=(lambda a,b:a//b) if col==1 else up
        frac=(rounder(10**18*sum(val),216*R*M),rounder(10**18*max(val),R*M))
        assert frac==(
            (224919250630854,227614963118998),
            (224885250841748,227577731963238),
            (224885250841757,227577731963248),
            (224885250845665,227577731966424))[col]
        print(col,*frac,[r for r,x in enumerate(val) if x==max(val)],flush=True)
    print("native slice 11 values at 1e18",*[up(10**18*x,R*M) for x in out[js[11]]])
    print("max grid plateau width at 1e18",up(10**18*max(out[j][2]-out[j][1] for j in uniq),R*M))
run()
