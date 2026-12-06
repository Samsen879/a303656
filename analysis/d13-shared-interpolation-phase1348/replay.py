from base64 import b64decode
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
from sys import argv

def fetch(commit, path, pin=None):
    raw = (Path(argv[1]) / Path(path).name).read_bytes()
    assert pin is None or sha256(raw).hexdigest() == pin
    return raw

rec = loads(fetch("4199cd6cf05ed0efc8c2db3f6cd053f22441fce0",
    "d13-j1-joined-floor-square/receipt.json",
    "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8"))
stocks = loads(fetch("b3504c69eaf7798572dece790247bc54cc5cc339",
    "d13-j10-sign17-whole-window/evidence/stocks.json",
    "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"))
state,owner,L,U,D = rec["unclosed_state_one_arms"][0]
assert (rec["j"],rec["partial_key"],state,owner)==(1,[443713,17],1,[31])
M = dict((o,int(h,16)) for o,h in stocks)[31]

parent = "34e9a45740dab59c18303239e30d568f2b555aa5"
pdir = "d13-true-qp3-f20-fixed-u-closure/"
head = "3db32ad09d58e2e614478c3efa588c4c4805144e"
fdir = "lean-q6c-native-f34-signed-control/"
env = {"__name__":"archive"}
exec(fetch(head,fdir+"export_f34.py",
    "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e"),env)
receipt = loads(fetch(head,fdir+"upstream-3337-receipt.json",env["RECEIPT_DIGEST"]))
archive = loads(fetch(parent,pdir+"pinned-parent.json","5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c"))

with TemporaryDirectory() as tmp:
    path=Path(tmp)
    z=path/"archive.zip"
    z.write_bytes(b64decode("".join(archive["base64"]),validate=True))
    f=env["compute"](env["fields"](z),receipt)
    raw=fetch(parent,pdir+"fast_progression.cpp",
        "f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608")
    src,exe=path/"shared.cpp",path/"shared"
    src.write_bytes(raw.split(b"static Vec block_products")[0]
                    +Path(__file__).with_name("shared_suffix.cpp").read_bytes())
    run(["g++","-O3","-std=c++17",src,"-lgmpxx","-lgmp","-o",exe],check=True)

    E=rec["denominator"]*443713
    Q,rem=divmod(f["N"],E)
    assert rem==0 and Q%M==0 and gcd(Q//M,M)==1
    EL,EU=rec["height"]
    assert E*(L-D)<EL<=E*L<=E*U<=EU<E*(U+D) and E*L%32==17
    S=f["sigma"]
    C,K,V=S+52*f["A"],13*f["F"]*f["G"]*E,f["g"]*Q
    p,q,ell,d=53,4297,47,64
    assert gcd(M,p*q*ell)==1
    m,w,c=p*p,p*ell,D*p*p
    def P(u,x,mod):
        return ((x%mod)*u*u-((V%mod)-(K%mod)*u*u)**2)%mod
    def dp(u,x,mod):
        return (2*(x%mod)*u+4*(K%mod)*u*((V%mod)-(K%mod)*u*u))%mod
    def sq(x,r):
        return pow(x,(r-1)//2,r)==1
    def phase(u):
        return ((V%q)*pow(u,-1,q)-(K%q)*u)**2%q

    J47=[u for u in range(1,ell) if sq(P(u,S,ell),ell) and sq(P(u,C,ell),ell)]
    assert J47==[4,10,14,15,32,33,37,43]
    fibers={}
    for u in range(1,q):
        lo,up=P(u,S,q),P(u,C,q)
        assert up!=0
        if lo==0:
            assert dp(u,S,q)==0 and P(u,S,q*q)==4223*q
        if sq(lo,q) and sq(up,q):
            fibers.setdefault(phase(u),[]).append(u)
    assert len(fibers)==539 and all(len(v)==4 for v in fibers.values())
    bucket=fibers[1348]
    assert phase(1)==1348 and bucket==[1,2064,2233,4296]

    prod,count=1,0
    roots=[]
    for v in range(1,p):
        if P(v,C,p): continue
        r=v+p*(-(P(v,C,m)//p)*pow(dp(v,C,p),-1,p)%p)
        assert P(r,C,m)==0 and sq(P(r,S,p),p)
        roots.append(r)
        A,B=P(r,C,p*m)//m,dp(r,C,p)
        a=L+D*((r-L)*pow(D,-1,m)%m)
        n=(U-a)//c+1
        mask=[j for j in range(w) if (a+c*q*j)%ell in J47
              and sq(A+B*((a+c*q*j-r)//m),p)]
        assert len(mask)==208
        mus=[(s-a)*pow(c*w,-1,q)%q for s in bucket]
        args=[M,a,c,n,q,w,len(mask),d,len(mus),*mask,*mus]
        out=check_output([exe],input=(" ".join(map(str,args))+"\n").encode())
        assert [int(line.split()[0]) for line in out.splitlines()]==mus
        for line in out.splitlines():
            mu,blocks,fringe,g,z=line.split()
            mu,blocks,fringe,g=map(int,(mu,blocks,fringe,g))
            eta=w*mu
            lo,hi=-(eta//q),(n-1-eta)//q
            n0=sum((hi-j)//w-(lo-1-j)//w for j in mask)
            assert n0==blocks*d*208+fringe
            z=int(z,16)
            assert g==gcd(z,M)==1
            prod,count=prod*z%M,count+n0
    assert roots==[2652,2610,199,157]
    assert count==2631908384 and gcd(prod,M)==1
    assert sha256(format(prod,"x").encode()).hexdigest()==(
        "8e2989a174b36691efccc2a79d0a37e04c067a54ec8fd35ab281ce6f6aebc73a")
    for (a0,ph) in [(308551765115294490430385,1348),(308551569104373267140081,2)]:
        assert L<=a0<=U and (a0-L)%D==0 and phase(a0%q)==ph
        assert a0%ell==4 and P(a0,C,p**3)==p*p and gcd(a0,M)==1 and f["N"]%(E*a0)!=0
        num=V-K*a0*a0
        assert num>0 and (S-f["L0"]**2)*a0*a0<=num*num<=(S-f["L1"]**2)*a0*a0
        assert f["t0"]*a0<=V<=f["t1"]*a0 and f["V0"]*a0<=V+K*a0*a0<=f["V1"]*a0
    print("PASS",len(fibers),count,gcd(prod,M))

