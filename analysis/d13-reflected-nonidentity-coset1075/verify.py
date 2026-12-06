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
    assert pin is None or sha256(raw).hexdigest()==pin
    return raw

rec=loads(fetch("4199cd6cf05ed0efc8c2db3f6cd053f22441fce0",
    "d13-j1-joined-floor-square/receipt.json",
    "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8"))
stocks=loads(fetch("b3504c69eaf7798572dece790247bc54cc5cc339",
    "d13-j10-sign17-whole-window/evidence/stocks.json",
    "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"))
M={o:int(h,16) for o,h in stocks}[31]
st,own,L,U,D=rec["unclosed_state_one_arms"][0]
assert (rec["j"],rec["partial_key"],st,own)==(1,[443713,17],1,[31])

parent="34e9a45740dab59c18303239e30d568f2b555aa5"
pdir="d13-true-qp3-f20-fixed-u-closure/"
head="3db32ad09d58e2e614478c3efa588c4c4805144e"
fdir="lean-q6c-native-f34-signed-control/"
ns={"__name__":"archive"}
exec(fetch(head,fdir+"export_f34.py",
    "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e"),ns)
receipt=loads(fetch(head,fdir+"upstream-3337-receipt.json",ns["RECEIPT_DIGEST"]))
archive=loads(fetch(parent,pdir+"pinned-parent.json","5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c"))
source=fetch(parent,pdir+"fast_progression.cpp",
    "f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608")

with TemporaryDirectory() as tmp:
    z,src,exe=(Path(tmp)/name for name in ("arc.zip","solver.cpp","solver"))
    z.write_bytes(b64decode("".join(archive["base64"]),validate=True))
    f=ns["compute"](ns["fields"](z),receipt)
    src.write_bytes(source.split(b"static Vec block_products")[0]
                    +Path(__file__).with_name("pair.cpp").read_bytes())
    run(["g++","-O3","-std=c++17",src,"-lgmpxx","-lgmp","-o",exe],check=True)

    E=rec["denominator"]*443713
    Q,rem=divmod(f["N"],E)
    assert rem==0 and Q%M==0 and gcd(Q//M,M)==1
    EL,EU=rec["height"]
    assert E*(L-D)<EL<=E*L<=E*U<=EU<E*(U+D) and E*L%32==17
    S=f["sigma"]
    C,K,V=S+52*f["A"],13*f["F"]*f["G"]*E,f["g"]*Q
    p,q,l,d=53,4297,47,12
    m,w,c=p*p,p*l,D*p*p
    H=p**3*l*q
    lam=(2*L)*pow(H,-1,D)%D
    lam+=D*((L+U+H*D//2-H*lam)//(H*D))
    xi=H*lam
    B0=xi-L
    assert xi==623738833777916262519010 and 0<U-B0<D*H
    assert xi%D==2*L%D

    def P(u,F,t):
        u%=t
        return ((F%t)*u*u-((V%t)-(K%t)*u*u)**2)%t

    def sq(x,t):
        return pow(x,(t-1)//2,t)==1

    root={i*i%q:i for i in range(1,q//2+1)}
    coset={pow(3,10,q)*pow(361,j,q)%q for j in range(12)}
    assert len(coset)==12 and all(pow(z,12,q)==1075 for z in coset)
    tags=sorted(z for z in coset if all(x%q in root for x in (S-z,C-z,z+4*K*V)))
    assert tags==[418,691,1109,3569,3879,4072]
    inv=pow(2*K,-1,q)
    bucket=sorted({(a*root[z]+b*root[(z+4*K*V)%q])*inv%q
                   for z in tags for a in (-1,1) for b in (-1,1)})
    assert len(bucket)==24 and 0 not in bucket
    unit47=[u for u in range(1,l) if sq(P(u,S,l),l) and sq(P(u,C,l),l)]
    assert unit47==[4,10,14,15,32,33,37,43]

    parts,edge={},set()
    for u in range(1,p):
        if P(u,C,p):continue
        B=(2*C*u+4*K*u*(V-K*u*u))%p
        r=u+p*(-(P(u,C,m)//p)*pow(B,-1,p)%p)
        A=P(r,C,p*m)//m
        assert P(r,C,m)==0 and sq(P(r,S,p),p)
        a=L+D*((r-L)*pow(D,-1,m)%m)
        n=(B0-a)//c+1
        J=[j for j in range(w) if (a+c*q*j)%l in unit47
           and sq(A+B*((a+c*q*j-r)//m),p)]
        mus=[(v-a)*pow(c*w,-1,q)%q for v in bucket]
        assert len(J)==208 and len(set(mus))==24
        count=0
        for mu in mus:
            eta=w*mu
            lo,hi=-(eta//q),(n-1-eta)//q
            count+=sum((hi-j)//w-(lo-1-j)//w for j in J)
            for j in J:
                z=a+c*(eta+q*j)
                x=B0+1+(z-B0-1)%(D*H)
                if x<=U:
                    assert x not in edge
                    edge.add(x)
        parts[r]=(a,n,J,mus,count)

    assert set(parts)=={2652,2610,199,157} and len(edge)==9321
    assert [parts[r][-1] for r in (2652,2610,199,157)]==[
        3947860285,3947860249,3947860249,3947860285]
    acc=1
    for x in edge:acc=acc*x%M
    assert gcd(acc,M)==1
    for r in (2652,2610):
        a,n,J,mus,count=parts[r]
        query=[M,a,c,n,q,w,len(J),d,len(mus),xi,*J,*mus]
        blocks,tail,g,z=check_output(
            [exe],input=(" ".join(map(str,query))+chr(10)).encode()).split()
        assert int(blocks)*d*208*24+int(tail)==count
        v=int(z,16)
        assert int(g)==gcd(v,M)==1
        acc=acc*v%M
    total=sum(t[-1] for t in parts.values())+len(edge)
    assert total==15791450389
    assert sha256(format(acc,"x").encode()).hexdigest()==(
        "a3722f94f319125a57c2c122587ead8cd95f7e4818d82ed94e92f8ec6d7ed0ab")
    print(total,gcd(acc,M))
