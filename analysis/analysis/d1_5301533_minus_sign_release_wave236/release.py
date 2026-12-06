from pathlib import Path
import sys

_release_args=sys.argv
sys.argv=["six7.py","lock"]
exec(Path("six7.py").read_text().split("\narg=sys.argv[1]",1)[0])
sys.argv=_release_args

mode=sys.argv[1] if len(sys.argv)>1 else "full"
p=P1
small=(73,1181,53)
old={73,1181,29,53,p}
key0,J=[54],128
for q in small:
    key0,J=crt(key0,J,[-2,2],q)
assert len(key0)==8 and J==584868992

es=[(q,val(A,q)) for q in atoms if gcd(q,6*P0*P1)==1][:49]
assert es[:48]==active
hh=es[::2],es[1::2]
G0=prod(q**e for q,e in es)
k0=a0//gcd(a0,G0)
k0//=gcd(k0,P0*P1)
ks=[k0*j for j in (1,P0,P1,P0*P1)]
hp=list(zip(fresh,[val(S,q) for q in fresh]))
hp=hp[::2],hp[1::2]

def minus(b,l,r):
    return ks[b]*product_at(hh[0],l)*product_at(hh[1],r)

if mode=="controls":
    for b,l,r,x,y,k,tag,h,sign,trace,profile,bad in (
        (1,8039684,16908379,19792,14181,21426,2766101851,
         19197,p-1,15574579218496,(73,1181,29,53,p),()),
        (2,25741930,15860336,32368,137,2053,315579931,
         10014,1,22254150294256,(73,1181,29,53,p),()),
        (2,22093850,10162111,19854,16165,19133,2751798427,
         16996,1,11273238735813,(73,1181,5501,p),(7,)),
    ):
        a=minus(b,l,r)
        d=product_at(hp[0],x)*product_at(hp[1],y)*3**k
        u,ff,bb=exact(a,d)
        assert (u%2**32,u%p,ff,bb)==(tag,sign,profile,bad)
        assert (a*a+(A//a)**2)%(p*p)==trace
        assert 10000*(25+u*u)//(25+B*B)==h
        assert a not in (a0,s0) and dstar not in (d,S//d)
        if tag==2751798427:
            assert (u*u-pow(3,E[3],53**2))%(53**2)==0
        print(tag,ff,bb,tuple(u%(q*q) for q in ff))
    raise SystemExit

ds=orbit_shelves(5501)
ells=[]
for d,b,l,r,tag,ell in (
    (ds[0],3,345145,21725542,826224027,647746),
    (ds[2],1,4510143,8938777,822513563,4749415),
):
    u,a,s,ff,bb=verify(d,b,l,r)
    assert u%2**32==tag and {5501,p}<=set(ff)
    assert (a*a+s*s)%p==ell
    assert a//gcd(a,G0) in ks
    ells.append(ell)

n=38
clock={pow(9,j,p):j for j in range(n)}
assert len(clock)==n and pow(9,n,p)==1

def half_menu(es0):
    out=[(1,0,0,0)]
    stride=1
    for q,e in es0:
        lo,hi=logs(q)
        out=[(w*pow(q,2*j,p)%p,l+j*lo,h+j*hi,c+j*stride)
             for w,l,h,c in out for j in range(e+1)]
        stride*=e+1
    return out

L,R=map(half_menu,hp)
tab=defaultdict(list)
for w,l,h,c in R:
    tab[pow(w,n,p)].append((w,l,h,c))
lo,hi=window(S,A)
blo,bhi=logs(lo)[0],logs(hi)[1]

def catalog(ell):
    rr=set()
    for t in (-2,2):
        v=(t-ell)%p
        for r in roots(v*v-4*pow(S,2,p),p):
            w=(v+r)*pow(2,-1,p)%p
            if w and roots(w,p):
                rr.add(w)
    actual=set()
    for r in sorted(rr):
        r0=pow(r,n,p)
        for w,l,h,c in L:
            for y,l0,h0,c0 in tab.get(r0*pow(w,-n,p)%p,()):
                phase=clock[r*pow(w*y,-1,p)%p]
                k0=max(1,ceil(blo-h-h0,Q))
                k1=min(N-1,(bhi-l-l0)//Q)
                for k in range(k0+(phase-k0)%n,k1+1,n):
                    d=product_at(hp[0],c)*product_at(hp[1],c0)*3**k
                    if lo<=d<=hi:
                        t,rem=divmod(S,d)
                        assert not rem and (ell+d*d+t*t)%p in (2,p-2)
                        actual.add(min(d,t))
    return sorted(actual)

cases=[]
for ell in ells:
    dd=catalog(ell)
    cases.append((ell,dd))
    flipped=defaultdict(list)
    for d in dd:
        R0=(d*d+(S//d)**2)%p
        u=(ell+R0)%p
        flipped[(-u-R0)%p].append(d)
    cases.extend(sorted(flipped.items()))
assert [(e,len(d)) for e,d in cases]==[
    (647746,48),(647750,48),(4749415,87),(4749411,51),(4749419,36)]

bot,top=window(A,S)
lines=[f"{p} {J}"]
for side,fs in zip(hh,(-2,2)):
    lines.append(str(len(side)))
    for q,e in reversed(side):
        l,h=logs(q)
        lines.append(f"{e} {pow(q,fs,p)} {pow(q,2,J)} {l} {h}")
lines.append(str(len(cases)))
for ell,dd in cases:
    lines.append(str(len(dd)*len(key0)))
    for i,d in enumerate(dd):
        T=(d*d+(S//d)**2)%J
        lines.extend(f"{(r-T)%J} {i}" for r in key0)
    for k in ks:
        j,rem=divmod(A,k*G0)
        assert not rem and k%3 and (A//k)%3==0
        g,h=k*k%p,pow(A//k,2,p)
        assert bool(g)!=bool(h)
        w=ell*pow(g,-1,p)%p if g else h*pow(ell,-1,p)%p
        l,u=logs(ceil(bot,k))[0],logs(top//k)[1]
        lines.append(f"{w} {pow(k,2,J)} {pow(j,2,J)} {l} {u}")

cp=run(["./release"],input="\n".join(lines)+"\n",
       capture_output=True,text=True,check=True)
stats=[tuple(map(int,x.split())) for x in cp.stderr.splitlines()]
assert sum(x[2] for x in stats)==7429040
assert sum(x[3] for x in stats)==744

M=prod(q*q for q in F)*prod(I)
pw={(q,e):pow(q,2*e,M) for q,j in es for e in range(j+1)}
coeff=[(pow(k,2,M),pow(A//(k*G0),2,M)) for k in ks]
rt=[[(pow(d,2,M)+pow(S//d,2,M))%M for d in dd] for _,dd in cases]
cnt=Counter()
good=set()
for line in cp.stdout.splitlines():
    c,b,l,r,i=map(int,line.split())
    aa,ss=coeff[b]
    for side,code in zip(hh,(l,r)):
        for q,e in side:
            code,j=divmod(code,e+1)
            aa=aa*pw[q,j]%M
            ss=ss*pw[q,e-j]%M
        assert code==0
    v=(aa+ss+rt[c][i])*pow(2,-1,M)%M
    base={q for q in F if v%q in (1,q-1)}
    assert set(small+(p,))<=base and len(base) in (4,5)
    cnt[c,"base",len(base)]+=1
    if len(base)<5 and mode!="all":
        continue

    a=minus(b,l,r)
    d=cases[c][1][i]
    out=exact(a,d)
    if out is None:
        continue
    u,ff,bb=out
    assert u%M==v
    cnt[c,"height"]+=1
    if len(ff)>=5:
        assert set(ff)==old
        cnt[c,"physical five"]+=1
        if not bb:
            good.add(u)
            cnt[c,"inert five"]+=1
            print("five",c,b,l,r,i,u%2**32)

assert [cnt[c,"base",4] for c in range(5)]==[182,167,163,89,77]
assert [cnt[c,"base",5] for c in range(5)]==[18,19,15,4,10]
assert [cnt[c,"physical five"] for c in range(5)]==[12,12,12,2,9]
assert [cnt[c,"inert five"] for c in range(5)]==[3,5,3,0,3]
assert len(good)==14
if mode=="all":
    assert [cnt[c,"height"] for c in range(5)]==[179,170,153,74,78]
print(sorted(cnt.items()),"distinct inert-passing five-row targets",len(good))

