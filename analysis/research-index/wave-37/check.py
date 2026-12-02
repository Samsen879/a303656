"""Wave 37: literal Boolean supports and exact arithmetic cross-controls."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from math import isqrt,lcm
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent

def require(p,description):
    if not p:
        raise ValueError(description)

def emit(name,data):
    print(name,json.dumps(data,default=str,sort_keys=True))

def powers(base,cap):
    a=1
    while a<=cap:
        yield a
        a*=base

def labels(X):
    return [(c,d,u+v) for c,u in enumerate(powers(3,X//2))
            for d,v in enumerate(powers(5,X//2)) if u+v<=X//2]

def norm_mask(maxn):
    """Mark odd inert valuations by XOR across divisibility depths."""
    sieve=bytearray(b'\1')*(maxn+1)
    sieve[:2]=b'\0\0'
    for p in range(2,isqrt(maxn)+1):
        if sieve[p]:
            sieve[p*p::p]=b'\0'*((maxn-p*p)//p+1)
    good=bytearray(b'\1')*(maxn+1)
    wrong=bytearray(maxn+1)
    for p in range(3,maxn+1,4):
        if not sieve[p]:
            continue
        m=p
        while m<=maxn:
            for j in range(m,maxn+1,m):
                # Other primes must not cancel parity, so use this p's mask.
                good[j]^=1
            m*=p
        for j in range(p,maxn+1,p):
            wrong[j]|=not good[j]
            good[j]=1
    return [not w for w in wrong]

TARGETS={10:(2,10),14:(6,14)}
def b2(x,m=16):
    if m<=2:
        return 1
    if x%2:
        return 2*int(x%4==1)
    return b2(x//2,m//2)

def mask(r,h):
    return sum((1<<j) for j,k in enumerate(TARGETS[r]) if b2((k-h)%16))

def finite_project(ns,pairs,Q):
    mass=defaultdict(lambda:[0,0,0])
    for n,(a,b) in zip(ns,pairs):
        v=mass[n%Q]
        v[0]+=1
        v[1]+=a
        v[2]+=b
    for n,(a,b) in zip(ns,pairs):
        count,s,t=mass[n%Q]
        # Multiply by count^2 to keep the genuine finite-fiber denominator.
        require((a*count-s)*(b*count-t)==0,'actual projected cross-block product')

def arc_period():
    allowed={10:{0:{4,12},1:{14},2:{6},3:{0,2,8,10}},
             14:{0:{0,8},1:{2},2:{10},3:{4,6,12,14}}}
    squares={ (i*i+j*j)%16 for i,j in product(range(16),repeat=2) }
    require({h for h in squares if h%2==0}=={0,2,4,8,10},'even 2-adic support')
    for r in TARGETS:
        for m in range(4):
            require({h for h in range(0,16,2) if mask(r,h)==m}==allowed[r][m],'whole mod48 support table')
        h0=r
        k=TARGETS[r][0]
        for off in (0,16):
            classes=[(c,d,(pow(3,c,96)+pow(5,d,96))%96)
                     for c,d in product(range(1,9),repeat=2)
                     if (pow(3,c,32)+pow(5,d,32))%32==h0+off]
            require(len(classes)==4,'1/16 native fine-label parity density')
            n,=[j for j in range(96) if j%24==r and j%16==k and (j-(h0+off))%32==8]
            require(all((n-h)%96==72 for c,d,h in classes),'positive-axis leading fine norm quotient 9 mod12')
    emit('support',dict(even_residues=sorted(t for t in squares if t%2==0),
                        mod48={r:{m:sorted(s) for m,s in a.items()} for r,a in allowed.items()}))

def finite(X):
    H=labels(X)
    require([(c,d) for c,d,h in H if h==28]==[(1,2),(3,0)],'multiplicity of 28')
    N=norm_mask(2*X)
    for r,(k0,k1) in TARGETS.items():
        rows=[(c,d,h,mask(r,h)) for c,d,h in H]
        axis=sum(c==0 or d==0 for c,d,h in H)
        labs=Counter(m for c,d,h,m in rows)
        hits=Counter()
        coarse=[]
        subs=[]
        fine=[]
        ns=list(range(X+(r-X)%24,2*X+1,24))
        subsel=[]
        for n in ns:
            c0=[0,0]
            f0=[0,0]
            agg=[0]*4
            for c,d,h,m in rows:
                if not N[n-h]:
                    continue
                require(m&(1<<(n%16==k1)),'true norm in legal support fiber')
                agg[m]+=1
                hits[m]+=1
                if c>0 and c%2==0 and d%2==int(r==10):
                    baseline=6 if r==10 else 2
                    c0[((h-baseline)%16)//8]+=1
                if n%16==k0 and c and d and h%16==r:
                    require((n-h)%32==8,'fine support of actual integers')
                    f0[((h-r)%32)//16]+=1
            require(c0[0]*c0[1]==0 and agg[1]*agg[2]==0 and f0[0]*f0[1]==0,
                    'three literal pointwise products')
            coarse.append(c0)
            subs.append([agg[1],agg[2]])
            if n%16==k0:
                subsel.append(n)
                fine.append(f0)
        finite_project(ns,coarse,48)
        finite_project(ns,subs,240)
        for Q in (96,480):
            finite_project(subsel,fine,Q)
        coarse_totals=[sum(u[i] for u in coarse) for i in (0,1)]
        coarse_pos=[sum(u[i]>0 for u in coarse) for i in (0,1)]
        sizes=[labs[i] for i in range(4)]
        hitcounts=[hits[i] for i in range(4)]
        fcounts=[sum(g[i] for g in fine) for i in (0,1)]
        if X==65536:
            require((coarse_totals,coarse_pos)=={10:([5056,5056],[1363,1364]),
                        14:([6772,6773],[1365,1365])}[r],'fixed #1097 totals')
            require((sizes,axis,hitcounts,fcounts)=={
                10:([19,7,8,35],16,[0,5901,6744,32517],[378,376]),
                14:([15,10,10,34],16,[0,7254,7255,36980],[376,377])}[r],'fixed #1100 totals')
        emit('finite',dict(X=X,slice=r,axis_labels=axis,full_group_labels=sizes,full_group_hits=hitcounts,
                           native_pair_hits=coarse_totals,native_pair_positive=coarse_pos,fine_pair_hits=fcounts,
                           exact_residual_zero_moduli=[48,96,240,480]))

def orbit(a,mod,T):
    x=1
    values=[]
    for i in range(T):
        values.append(x)
        x=x*a%mod
    require(x==1,'full fixed period')
    return values

def projection():
    results={}
    for p in (7,11,19,23):
        T=2*(p-1)
        H3=orbit(3,16*p,T)
        H5=orbit(5,48*p,T)
        for r in TARGETS:
            for k in TARGETS[r]:
                for m in (1<<(k==TARGETS[r][1]),3):
                    bins=Counter()
                    for a,b in product(H3,H5):
                        h=a+b
                        if mask(r,h)==m:
                            bins[h%p]+=b2((k-h)%16)*(1 if (r-b)%3==0 else 4)
                    S=sum(bins.values())
                    require(S==(T*T if m!=3 else 9*T*T//4) and S%p,'integer mass obstruction')
                    z=S%p
                    w=[F(bins[i],3*T*T) for i in range(p)]
                    mu=sum(w)
                    delta=[mu/p-w0 for w0 in w]
                    energy=sum(x*x for x in delta)/p
                    require(sum(delta)==0 and energy>=F(z*(p-z),9*T**4*p*p)>0,
                            'strict population projection energy')
                    if p==7 and m==3:
                        require(energy=={10:F(67,23814),14:F(1,294)}[r],'each published e7')
                    results[f'{p}/{r}/{k}/{m}']=dict(T=T,bins=[bins[i] for i in range(p)],S=S,e=energy)
    emit('projection',results)
    return results

def algebra_controls():
    C,U,W=20186395111860173428050,696150,156026934144900
    B=18981
    a,b=U//2,(U+W)//2
    bands=sorted(i*a+j*b for i in range(3) for j in range(3-i))
    require(min(v-u for u,v in zip(bands,bands[1:]))==348075>170000,'hard ten-dimensional layer gap')
    bound=2*B+8+3*(2*b+170000)
    require(2*(B+516)+6==39000 and 2*B+26==37988<38000
            and bound==468080805071120<C//2 and 2*B+2<41000,'coefficient and valuation boundary')
    evidence=json.loads((ROOT/'inputs/1090-exact.stdout').read_text())
    require(evidence['kernel_members']==10 and evidence['abs_det']=='5^170000'
            and evidence['exact_hex_rows_sha256']=='26264fbe012bca804929cce376b721de9f48fa97b1c582908ccf8f1c49deef89',
            'Wave36 exact ten-dimensional hard dependency')
    def multiply(a,b):
        u,v=a
        x,y=b
        return u*x-v*y,u*y+v*x
    labels0=(754,730,34)
    offsets=((11,-4),(-4,-5),(16,-19))
    for pole in ((5,5),(2,1)):
        square=multiply(pole,pole)
        pcs=[multiply(square,pole),multiply(square,(pole[0],-pole[1]))]
        vals=[(F(x,25)+u,F(y,25)+v) for (x,y),(u,v) in zip([pcs[0],pcs[1],pcs[1]],offsets)]
        norms=[x*x+y*y for x,y in vals]
        if pole==(5,5):
            require([h+v for h,v in zip(labels0,norms)]==[791]*3,'true mixed small integer')
        else:
            require([int(x*625)%625 for x in norms]==[275,0,250]
                    and vals[1]==(F(-18,5),F(-24,5)),'strict-valuation interval countercontrol')
    c0=40
    uv=((100,0),(-75,25))
    D=((33,9),(41,33),(33,41))
    targets=[]
    for Y in (5,25):
        H=(1+Y*Y,10,2)
        q=[1-h for h in H[1:]]
        Z=[F(sum(qt*uvt[i] for qt,uvt in zip(q,uv)),c0*Y) for i in range(2)]
        coords=[tuple(x+F(Y*d,c0) for x,d in zip(Z,row)) for row in D]
        n=[h+sum(x*x for x in xy) for h,xy in zip(H,coords)]
        require(n[0]==n[1]==n[2] and H[0]<n[0]<=2*H[0],'same exact form at both literal scales')
        targets.append((n[0],coords))
    require([n for n,_ in targets]==[27,F(5247,5)],'integer/rational controls')
    emit('algebra',dict(layers=bands,strict_upper=bound,control_791=True,two_scales=targets))

def main():
    for item in json.loads((ROOT/'source-map.json').read_text()):
        data=(ROOT/item['file']).read_bytes()
        require(sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==item['blob'],item['file'])
    for f,h in json.loads((ROOT/'manifest.json').read_text()).items():
        require(sha256((ROOT/f).read_bytes()).hexdigest()==h,f)
    algebra_controls()
    arc_period()
    finite(65536)
    finite(32768)
    data=projection()
    file=ROOT/'projections.json'
    if file.exists():
        require(json.loads(json.dumps(data,default=str))==json.loads(file.read_text()),'saved projection bins')

if __name__=='__main__':
    main()
