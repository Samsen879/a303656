import json, sys
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from functools import cache
from collections import Counter, defaultdict

ROOT=Path(sys.argv[1]).resolve()
L=int(sys.argv[2])
MODE=sys.argv[3] if len(sys.argv)>3 else "capacity"
STAGE=sys.argv[4] if len(sys.argv)>4 else "full"
assert MODE in ("capacity","joint") and STAGE in ("full","tail","guards","scalar")
W=ROOT/"wave-309"
U=W/"sources/updates"
CASES={
  1500:(31*2**54,14500,10000,2626000000,(2625242468,2618959771),(171936356,110832437),(1228526183,996175390),6641316023447618),
  1550:(2**59,14500,10000,2566000000,(2565526473,2559377857),(168463456,108593754),(1201800349,973670367),8119256683662259),
  1650:(69*2**53,12500,9500,2544000000,(2543602898,2537389283),(162065902,104469797),(1163069691,942790074),9578044925095809),
  1700:(34*2**54,17500,12500,2221000000,(2220707196,2215565935),(159062551,102533793),(1108519468,891780963),6961544947297650),
}
Z,I,J,PAID,OLDTAIL,LOW,OLDPAY,SLACK=CASES[L]
H3,H5=I*I,J*J
G,D,P=10**36,5040,1152
E0=F(7453457874,10**9)
A=F(891,500)/E0

def pin(path,digest):
    data=path.read_bytes()
    assert sha256(data).hexdigest()==digest,path
    return data.decode()

def edit(s,old,new):
    assert s.count(old)==1,old
    return s.replace(old,new,1)

def up(a,b):
    return -(-a//b)

def ceil(x):
    return up(x.numerator,x.denominator)

def guards():
    pin(W/"manifest.json","c50329a4e1a38dfa0a50dd9fbc417ffa43d00f4586c37c6a4a37ee05426703da")
    g={}
    exec(pin(W/"sources/2458/guards.py","93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"),g)
    ln=g["ln"]
    l2,u2=ln(F(2))
    C=F(693147,10**6)*L*2**50
    c=F(99,100)*C
    K=F(167,500)*H3**2+F(49,100)*H5**2
    zl,zu=ln(F(Z))
    assert C/2-F(1001,1000)*Z-K-230*u2>SLACK
    assert 40<zl<zu<60*l2 and 74*u2<52
    assert c>=2**55 and F(621,1000)*c>Z
    assert F(L*2**50,2**13)>4*60011+400 and min(H3,H5)>=10**6
    assert 0<K/((Z-1)*zl)<F(1,100)
    assert ln(F(60,50))[1]/2+F(4,100000)+K/(Z*zl)<F(47,500)
    assert ln(F(3))[1]<F(1099,1000) and ln(F(3))[0]-u2/H3>F(2197,2000)
    assert ln(F(11,10))[1]<F(1,10) and (213993*u2+1)*1000<H3
    assert (((Z-1)//2)**32).bit_length()-1<=1887
    assert (H3**32).bit_length()-1<=960 and (H5**32).bit_length()-1<=904
    for b,x in ((3,F(91,100)*c),(5,F(621,1000)*c)):
        assert ln(F(b))[1]*(x+4)+ln(F(4))[1]<c
    for p,e,axes in ((5,25,(3,)),(17,14,(3,5))):
        assert p**e<=Z<p**(e+1) and (p-1)*p**e>max(H3,H5)
        for b in axes:
            assert pow(b,(p-1)//2,p)==p-1 and pow(b,p-1,p*p)!=1
    for X in (F(401,4),F(403,4)):
        for t in (3**2+5**3,3**3+5**2):
            assert (2*X-t)//1-(X-t)//1==(2*X)//1-X//1
    p=U/"wave-292/window_family.py"
    ns={"__name__":"audit","__file__":str(p)}
    exec(pin(p,"e0554461d2ae9f709543a3c8f5cd8ae65e32e2b260c52bef70091f9567039dc3"),ns)
    ns["controls"]()
    r=json.loads(pin(U/"wave-295/receipts/physical-moment.raw.json","2bdf23681fde3d4805a538ed9c4ef1cb568b1aef3033a04414f74cb7690f6db8"))
    assert F(r["K42_upper_num"],r["K42_upper_den"])==F(276048209661,10**12)<F(277,1000)
    assert 16*F(31,100)**2*F(19,100)<F(2,3)**3
    t=F(41600,45074619)
    assert 10*(1+F(1,10**18))*F(1,2**220)*(1/t**2+128/t)<F(1,10**18)
    assert 2*128**2*F(1,2**357)+F(2,2**256)<F(1,10**18)
    print("physical guards",L,SLACK,flush=True)

N,M=2**18,D
fac=list(range(N+1))
for r in range(2,isqrt(N)+1):
    if fac[r]==r:
        for x in range(r*r,N+1,r):
            if fac[x]==x:
                fac[x]=r

def order(b,r):
    q,k=r-1,r-1
    while q>1:
        d=fac[q]
        while k%d==0 and pow(b,k//d,r)==1:
            k//=d
        while q%d==0:
            q//=d
    return k

m=[r for r in range(5,N+1,4) if fac[r]==r]
old=[r for r in range(7,35802,4) if fac[r]==r]
bits=(6*prod(old)*prod(m)).bit_length()
assert 3*prod(F(r,r-1) for r in old)>E0
assert bits==213993 and len(m)==11472
group={}
small={}
for r in m:
    a,b=order(3,r),order(5,r) if r!=5 else 1
    n=a//gcd(a,b)*b
    ell=1
    while n>1:
        ell=fac[n]
        while n%ell==0:
            n//=ell
    if ell<37:
        ell=1
    d=(gcd(M,a),gcd(M,b),ell)
    if MODE=="joint" and ell==1:
        lo0,hi0=small.get(d[:2],(G,G))
        small[d[:2]]=(lo0*(r-1)//r,up(hi0*(r-1),r))
    else:
        group[d]=up(group.get(d,G)*(r-1),r)
assert 37**15>2**74
print("panel",len(m),bits,"large/small groups",len(group),len(small),flush=True)

phases=Counter()
for h in range(1,M):
    if gcd(h,M)!=1:
        continue
    half=(h-1)//2 if h%16!=1 else h-1
    s3=half if h%12 in (1,11) else h-1
    s5=half if h%5 in (1,4) else h-1
    phases[gcd(M,s3),gcd(M,s5)]+=1
assert sum(phases.values())==P

def mul(x,y):
    return up(x*y,G)

@cache
def linked(N0,s3,s5):
    by_pair={}
    for (a,b),(low,high) in small.items():
        u,v=a//gcd(a,s3),b//gcd(b,s5)
        if (u,v)==(1,1):
            continue
        d,e=by_pair.get((u,v),(G,G))
        by_pair[u,v]=(d*low//G,mul(e,high))
    state={(1,1):G}
    for (u,v),(low,high) in sorted(by_pair.items()):
        nxt=defaultdict(int)
        for (a,b),w in state.items():
            nxt[a,b]+=mul(w,high)
            aa,bb=lcm(a,u),lcm(b,v)
            if aa<=N0 and bb<=N0:
                nxt[aa,bb]+=mul(w,G-low)
        state=nxt
    rows=[0]*(N0+1)
    for (a,b),w in state.items():
        rows[max(a,b)]+=w
    for j in range(1,N0+1):
        rows[j]+=rows[j-1]
    return [min(G,x) for x in rows]

@cache
def masks(N0,near):
    out=[Counter() for _ in range(N0+1)]
    for (s3,s5),count in phases.items():
        joint=linked(N0,s3,s5) if MODE=="joint" else [G]*(N0+1)
        g=[G]*(N0+2)
        extra=[defaultdict(lambda:G) for _ in range(33)]
        for (a,b,ell),w in group.items():
            t=min(N0+1,max(a//gcd(a,s3),b//gcd(b,s5)))
            g[t]=mul(g[t],w)
            if ell>1 and t<=32:
                extra[t][ell]=mul(extra[t][ell],w)
        w=G
        weights=[G]*(N0+1)
        for n in range(N0,0,-1):
            w=mul(w,g[n+1])
            weights[n]=w
        eligible=defaultdict(lambda:G)
        for n in range(1,N0+1):
            w=weights[n]
            if near and n<=32:
                for ell,v in extra[n].items():
                    eligible[ell]=mul(eligible[ell],v)
                for v in sorted(eligible.values())[14:]:
                    w=mul(w,v)
            out[n][mul(w,joint[n])]+=count
    assert all(sum(row.values())==P for row in out[1:])
    return out

def tail(kind):
    p=U/"wave-295/sources"
    if kind=="a":
        raw=pin(p/"inherited-independent-tail.py","f39d52fda5ff7ca28fd547cf27da2b53c5385affd834c98cfb2b8f633c58a6f1")
        raw=edit(raw,"assert LZ>40 and ln(F(H3))[0]>F(251,12)","assert LZ>40 and H3>=10**8")
        raw=edit(raw,"assert len(rows)==116","assert len(rows)>1")
    else:
        raw=pin(p/"s62_tail.py","4fa6be5a0101803f6a0f9af01d94217c5a8e6a7cd2557bc85a850ae452a58ab5")
        raw=raw.split("\nZ,H3,H5,LZ =")[0]
    ns={"__name__":"audit"}
    exec(raw,ns)

    def lo(x):
        if kind=="a":
            return ns["ln"](x)[0]
        e=x.numerator.bit_length()-x.denominator.bit_length()
        if x<F(2)**e:
            e-=1
        t=1-F(2)**e/x
        return e*ns["L2"]+sum(t**j/j for j in range(1,65))

    def hi(x):
        return ns["ln"](x)[1] if kind=="a" else ns["logup"](x)

    def offset(n):
        return A/10+F(251,100)/(E0*lo(F(2197*H3*n,2000)))

    assert lo(F(Z))>40 and hi(F(2**74))<52
    assert lo(F(3))-hi(F(2))/H3>F(2197,2000)
    assert (213993*hi(F(2))+1)*1000<H3
    assert hi(F(3))<F(1099,1000) and hi(F(11,10))<F(1,10)

    def compile_rows(N0,near):
        phi=list(range(N0+1))
        for q in range(2,N0+1):
            if phi[q]==q:
                for n in range(q,N0+1,q):
                    phi[n]-=phi[n]//q
        out=defaultdict(lambda:[F(0),F(0)])
        S=0
        for n,row in enumerate(masks(N0,near)[1:],1):
            S+=phi[n]
            B=F(ceil(G*(A*hi(F(S))+offset(n))),G)
            c,prev=P,0
            for w,num in sorted(row.items()):
                nc=min(P,8*up(c,8))
                v=F(w-prev,G*n*(n+1))
                out[nc][0]+=A*v
                out[nc][1]+=B*v
                c-=num
                prev=w
        out[P][0]+=A/(N0+1)
        out[P][1]+=(2*A*(hi(F(N0+1))+1)+offset(N0+1))/(N0+1)
        return out

    def slopes(c,q):
        if c==P:
            return F(9999,10000),F(10001,10000)
        e=1/(840*lo(F(q)))
        return c*(F(1,P)-e),c*(F(1,P)+e)

    def calc(q,near):
        assert lo(F(q))>40
        def rows(N0):
            for c,(aa,bb) in compile_rows(N0,near).items():
                l,u=slopes(c,q)
                yield l*q,u*aa,u*bb,u
        if kind=="a":
            v=ns["SUM"]
            ns["grouped_layers"]=lambda marks,mod,n0: [
                (q0,ceil(v*aa),ceil(v*bb)) for q0,aa,bb,_ in rows(n0)]
            return ns["for_point"](q,H3,H5,sub=24)
        v=10**64
        ns["layers"]=lambda z,lz,n0,coarse: [
            (q0,F(ceil(v*aa),v),F(ceil(v*bb),v),u) for q0,aa,bb,u in rows(n0)]
        return ns["tail"](q,H3,H5,lo(F(q)),True)

    first,last=calc(Z,True),calc(2**74,False)
    total=first[-1]+sum(last[:4])
    print("tail",MODE,L,kind,first,last,total,flush=True)
    return total

def low_scan():
    p=ROOT/"wave-311/sources/2464/low_degree.py"
    s=pin(p,"f6b94fcec2a5b97432fe93425778fe27ad2e441f88751fc5046108fafb53f5df")
    s=edit(s,"B, Y, J, V = 2**26","B, Y, J, V = 2**28")
    s=edit(s,"count == 1977401","count == 7313707").split("D = [energy(row)")[0]
    ns={}
    exec(s,ns)
    c=F(99,100)*F(693147,10**6)*L*2**50
    ns.update(a=F(91,100)*c,b=F(621,1000)*c)
    D=[ns["energy"](r) for r in ns["rows"]]
    vals=[]
    for K in (F(2,3),F(277,1000)):
        xs=[F(x,10**30)*K/F(277,1000) for x in ns["test"]]
        xs[0]=F(ns["test"][0],10**30)+ns["be"]**2*(K-F(277,1000))/ns["lam"]**2
        vals.append(ceil(2*(10**18+1)*sum(ns["rt"](ns["mark"]*x*y) for x,y in zip(xs,D))))
    assert tuple(vals)==LOW
    print("direct low",L,LOW,flush=True)

def scalers(T,expect):
    P=W/"sources/2458/bundle.py"
    U=W/"sources/updates"
    raw=pin(P,"3686a5b169fb06871664b2330dd983adf3eed3f7f34af6cebf322e5c5fc18430")
    s=raw.split("\nfor L, Z, i, j, B, safe, tight, ea, ep in cases:",1)[0]
    mark="    return a, b\n"
    s=edit(s,mark,r'''    a=edit(a,"    P = [F()]","    R,d=R[17:],d[17:]\n    P = [F()]")
    b=edit(b,"    pools=[]","    Rs,ds=Rs[17:],ds[17:]\n    pools=[]")
    a=edit(a,"1/t**2+1/t","1/t**2+128/t")
    b=edit(b,"1/t**2+1/t","1/t**2+128/t")
    a=edit(a,"    payment = up(","    assert cs<=F(5008291,10**6)\n    costs[5]+=F(LOW,10**18)\n    payment = up(")
    b=edit(b,"    ticks=[ceilq","    assert cs<=Q(5008291,10**6)\n    ledger[5]+=Q(LOW,10**18)\n    ticks=[ceilq")
'''+mark)
    s=edit(s,"if ELL == 2**61:","if True:")
    s=edit(s,"point = (61 if L == 2048 else 62, Z, i, j, B)","point = (61,Z,i,j,B)")
    s=edit(s,'ns["replay"](L == 2048, 0 if L == 2048 else 4096-L)','ns["replay"](True,4096-2*L)')
    for before in ("env.update(kernels=kernels,smooth=smooth,prefix=prefix)",
                   "kernels=kernels, smooth=smooth, prefix=prefix)"):
        s=edit(s,before,before[:-1]+",LOW=LOW)")
    k="'nt.update(smooth=smooth,prefix=prefix)'"
    s=edit(s,k,"'nt.update(smooth=smooth,prefix=prefix,LOW=LOW)'+chr(10)+'ns.update(LOW=LOW)'")
    sys0=sys.argv[:]
    try:
        for flag,low in zip((True,False),LOW):
            mark="    line='data = json.loads(read(posterior,"
            filt=("    src=swap(src,'    table = {int(j)',"
                  "'    if col.startswith(\"caps_safe\")!="+str(flag)
                  +": continue'+chr(10)+'    table = {int(j)')\n")
            ss=edit(s,mark,filt+mark)
            ns=dict(__name__="audit",LOW=low)
            sys.argv=[str(P),str(U)]
            exec(compile(ss,str(P),"exec"),ns)
            ns["window"](L,Z,I,J,T,*expect)
    finally:
        sys.argv=sys0

NEWTAIL={1500:(2618270991,2612014328),1550:(2558731505,2552608255),
         1650:(2537128996,2530939346),1700:(2214451434,2209333824)}
NEWPAID={l:max(x)+1 for l,x in NEWTAIL.items()}
NEWPAY={1500:(1227585872,995235079),1550:(1200915841,972785859),
        1650:(1162234900,941955283),1700:(1107717624,890979119)}

if STAGE in ("full","guards"):
    guards()
if STAGE in ("full","tail"):
    got=tuple(tail(k) for k in ("a","p"))
    assert got==(OLDTAIL if MODE=="capacity" else NEWTAIL[L])
    assert max(got)<(PAID if MODE=="capacity" else NEWPAID[L])
if STAGE=="full":
    low_scan()
if STAGE in ("full","scalar"):
    scalers(PAID,OLDPAY) if MODE=="capacity" else scalers(NEWPAID[L],NEWPAY[L])
