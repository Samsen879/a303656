from pathlib import Path
import sys

_saved = sys.argv
sys.argv = ["q7.py","controls"]
exec(Path("q7.py").read_text().split('\nif sys.argv[1]=="controls":',1)[0])
sys.argv = _saved

U0,a0,s0,_,_ = verify(dstar,0,4946561,2897952)
assert U0%2**32==465571739
p = P1
ell2 = (a0*a0+s0*s0)%(p*p)
ell = ell2%p
assert ell2==24911995484622 and ell==1791561 and val(A,p)==1

def join(m,hh,queries):
    lines = [f"{m} {len(queries)}",*queries]
    for side in hh:
        lines.append(str(len(side)))
        for q,e in reversed(side):
            l,h = logs(q)
            lines.append(f"{e} {pow(q,2,m)} {pow(q,-2,m)} {l} {h}")
    cp = run(["./batch"],input="\n".join(lines)+"\n",
             text=True,capture_output=True,check=True)
    print("join",cp.stderr.strip(),flush=True)
    return [tuple(map(int,x.split())) for x in cp.stdout.splitlines()]

def lock_plus():
    n = 38
    clock = {pow(9,j,p):j for j in range(n)}
    assert len(clock)==n and pow(9,n,p)==1
    rr = set()
    for z in (-2,2):
        b = (z-ell)%p
        for r in roots(b*b-4*pow(S,2,p),p):
            w = (b+r)*pow(2,-1,p)%p
            if w and roots(w,p):
                rr.add(w)
    assert rr=={963945,2546025}
    assert {(ell+r+pow(S,2,p)*pow(r,-1,p))%p for r in rr}=={p-2}

    es = [(q,val(S,q)) for q in fresh]
    hh = es[::2],es[1::2]
    def half_menu(es0):
        arr = [(1,0,0,0)]
        stride = 1
        for q,e in es0:
            lo,hi = logs(q)
            arr = [(w*pow(q,2*j,p)%p,l+j*lo,h+j*hi,c+j*stride)
                   for w,l,h,c in arr for j in range(e+1)]
            stride *= e+1
        return arr

    L,R = map(half_menu,hh)
    assert (len(L),len(R))==(49152,16384)
    tab = defaultdict(list)
    for w,l,h,c in R:
        tab[pow(w,n,p)].append((w,l,h,c))

    lo,hi = window(S,A)
    blo,bhi = logs(lo)[0],logs(hi)[1]
    match=projected=0
    actual = set()
    for r in sorted(rr):
        r0 = pow(r,n,p)
        for w,l,h,c in L:
            key = r0*pow(w,-n,p)%p
            for y,l0,h0,c0 in tab.get(key,()):
                match+=1
                phase = clock[r*pow(w*y,-1,p)%p]
                k0=max(1,ceil(blo-h-h0,Q))
                k1=min(N-1,(bhi-l-l0)//Q)
                for k in range(k0+(phase-k0)%n,k1+1,n):
                    projected+=1
                    d=product_at(hh[0],c)*product_at(hh[1],c0)*3**k
                    if not lo<=d<=hi:
                        continue
                    t,rem=divmod(S,d)
                    assert not rem and (ell+d*d+t*t)%p==p-2
                    actual.add(min(d,t))
    assert (match,projected,len(actual))==(23640,90,45)
    print("plus",match,projected,len(actual))
    return actual

def lock_minus():
    es=[(q,val(A,q)) for q in atoms if gcd(q,6*P0*P1)==1][:49]
    assert es[:48]==active
    hh=es[::2],es[1::2]
    G0=prod(q**e for q,e in es)
    k0=a0//gcd(a0,G0)
    k0//=gcd(k0,P0*P1)
    ks=[k0*j for j in (1,P0,P1,P0*P1)]
    bot,top=window(A,S)
    M=p*p
    qq=[]
    for i,k in enumerate(ks):
        g,h=k*k%M,pow(A//k,2,M)
        assert bool(g)!=bool(h)
        r=ell2*pow(g,-1,M)%M if g else h*pow(ell2,-1,M)%M
        l,u=logs(ceil(bot,k))[0],logs(top//k)[1]
        qq.append(f"{r} {i} {l} {u}")
    rows0=join(M,hh,qq)
    assert set(rows0)=={(0,21723777,2897952),(1,9049849,20992191)}
    actual=set()
    for i,l,r in rows0:
        a=ks[i]*product_at(hh[0],l)*product_at(hh[1],r)
        s,rem=divmod(A,a)
        assert not rem and (a*a+s*s)%M==ell2 and bot<=a<=top
        actual.add(a)
    assert len(actual)==2 and a0 in actual
    return actual

def exact(a,d):
    s,ar=divmod(A,a)
    t,dr=divmod(S,d)
    assert ar==dr==0 and (s-a)%2==(t-d)%2==0
    x,y=(s-a)//2,(t-d)//2
    U=B+2*(x*x+y*y)
    assert 2*U==a*a+s*s+d*d+t*t
    if not B<U<=V or (U%64,U%3)!=(27,2):
        return None
    assert sum(c*c for c in twice_mul(x,y,x+a,y+d))==U*U-B*B
    assert sum(c*c for c in twice_mul(x+a,y,x,y+d))==U*U-C*C
    pp=tuple(q for j,q in enumerate(F,1) if row(U,j,q))
    bb=tuple(q for q in I if any((U*U-pow(3,e,q))%q==0 for e in E))
    return U,pp,bb

def lock():
    dd=lock_plus()
    aa=lock_minus()
    count=Counter()
    five=set()
    for a in aa:
        for d in dd:
            ss,tt=A//a,S//d
            U=(a*a+ss*ss+d*d+tt*tt)//2
            count["height"]+=B<U<=V
            out=exact(a,d)
            if out is None:
                continue
            v,pp,bb=out
            assert P1 in pp
            count["heads"]+=1
            count["physical",len(pp)]+=1
            if not bb:
                count["inert",len(pp)]+=1
                if len(pp)>=5:
                    five.add(v)
    assert count["height"]==63 and count["heads"]==38
    assert [count["physical",j] for j in range(1,8)]==[28,7,2,0,1,0,0]
    assert [count["inert",j] for j in range(1,8)]==[8,2,1,0,1,0,0]
    assert five=={U0}
    print(dict(count))

def orbit_shelves(q):
    assert q in (5501,P0)
    shape=tuple(i for i,r in enumerate(new) if dstar%r==0)
    base=dstar//3**val(dstar,3)//prod(new[i] for i in shape)
    spine=sum(1<<i for i in shape)
    assert spine==253 and gcd(base,prod(new))==1
    lo,hi=window(S,A)
    blo,bhi=logs(lo)[0],logs(hi)[1]
    def support(p):
        sq={v*v%p for v in range(1,p)}
        if A%p:
            return {(v+pow(A,2,p)*pow(v,-1,p))%p for v in sq}
        assert A%(p*p)
        return sq
    sup={p:support(p) for p in (73,1181,29,53,5501)}
    seen=set()
    good={}
    for u in range(256):
        if (u^spine).bit_count()>2:
            continue
        z=base*prod(r for i,r in enumerate(new) if u>>i&1)
        l,h=logs(z)
        for k in range(max(1,ceil(blo-h,Q)),min(N-1,(bhi-l)//Q)+1):
            d=z*3**k
            if not lo<=d<=hi:
                continue
            t,rem=divmod(S,d)
            assert not rem
            d=min(d,t)
            if d in seen:
                continue
            seen.add(d)
            T=d*d+(S//d)**2
            if not all(any((x-T)%p in sup[p] for x in (-2,2))
                       for p in (73,1181,29,53)):
                continue
            if q==5501 and not any((x-T)%q in sup[q] for x in (-2,2)):
                continue
            l0,h0=window(A,T//2)
            good[d]=(logs(h0)[1]-logs(l0)[0],u,k)
    assert len(seen)==42 and len(good)==(3 if q==5501 else 4)
    return sorted(good,key=lambda d:(good[d],d),reverse=True)

def orbit(q):
    ds=orbit_shelves(q)
    M=32*P1*q
    qq,meta=[],[]
    mods=prod(F)
    for b,k in enumerate(cuts):
        j=A//(k*G)
        for i,d in enumerate(ds):
            T=d*d+(S//d)**2
            lo,hi=window(A,T//2)
            ww,m=[w for w in range(32) if (k*k*w+64+T)%128==54],32
            for p in (P1,q):
                ww,m=crt(ww,m,project(k*k%p,pow(A//k,2,p),T%p,p),p)
            assert m==M and ww
            ll,hh=logs(ceil(lo,k))[0],logs(hi//k)[1]
            qq.extend(f"{w} {len(meta)} {ll} {hh}" for w in ww)
            meta.append((b,i,pow(k,2,mods),pow(j,2,mods),T%mods))
    pairs=join(M,half,qq)
    assert len(pairs)==(904 if q==5501 else 8)
    pw={(r,e):pow(r,2*e,mods) for r,h in active for e in range(h+1)}
    counts=Counter()
    for ix,l,r in pairs:
        b,i,aa,ss,T=meta[ix]
        for side,c in zip(half,(l,r)):
            for a,e in side:
                c,h=divmod(c,e+1)
                aa=aa*pw[a,h]%mods
                ss=ss*pw[a,e-h]%mods
            assert c==0
        u=(aa+ss+T)*pow(2,-1,mods)%mods
        base={p for p in F if u%p in (1,p-1)}
        assert {q,P1}<=base
        counts[len(base)]+=1
        if q==P0 or len(base)>=4:
            v=verify(ds[i],b,l,r)
            if v is not None:
                U,_,_,pp,bb=v
                assert len(pp)<6
                print("literal",b,i,l,r,U%2**32,pp,bb)
    if q==5501:
        assert counts=={2:679,3:201,4:23,5:1}
    print("base histogram",dict(sorted(counts.items())))

arg=sys.argv[1]
if arg=="lock":
    lock()
else:
    orbit(int(arg))
