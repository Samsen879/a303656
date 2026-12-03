from base64 import b64decode
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
from sys import argv

def fetch(commit, path, pin=None):
    raw = (Path(argv[1])/Path(path).name).read_bytes()
    assert pin is None or sha256(raw).hexdigest()==pin
    return raw

old = "4199cd6cf05ed0efc8c2db3f6cd053f22441fce0"
rec = loads(fetch(old,"d13-j1-joined-floor-square/receipt.json",
    "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8"))
raw = fetch("b3504c69eaf7798572dece790247bc54cc5cc339",
    "d13-j10-sign17-whole-window/evidence/stocks.json",
    "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa")
M = {o:int(h,16) for o,h in loads(raw)}[31]
st,own,L,U,D = rec["unclosed_state_one_arms"][0]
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
                    +Path(__file__).with_name("suffix.cpp").read_bytes())
    run(["g++","-O3","-std=c++17",src,"-lgmpxx","-lgmp","-o",exe],check=True)

    E=rec["denominator"]*443713
    Q,rem=divmod(f["N"],E)
    assert rem==0 and Q%M==0 and gcd(Q//M,M)==1
    EL,EU=rec["height"]
    assert E*(L-D)<EL<=E*L<=E*U<=EU<E*(U+D) and E*L%32==17
    S=f["sigma"]
    C,K,V=S+52*f["A"],13*f["F"]*f["G"]*E,f["g"]*Q
    p,q,l,d=53,4297,47,16
    m,w,c=p*p,p*l,D*p*p
    def red(u,X,r):
        u%=r
        return ((X%r)*u*u-((V%r)-(K%r)*u*u)**2)%r
    def sq(v,r):return pow(v,(r-1)//2,r)==1
    def tsq(u):return ((V%q)*pow(u,-1,q)-(K%q)*u)**2%q
    unit47=[u for u in range(1,l) if sq(red(u,S,l),l) and sq(red(u,C,l),l)]
    assert unit47==[4,10,14,15,32,33,37,43]
    tags=sorted(x for x in {pow(361,j,q) for j in range(12)}
                if sq(S-x,q) and sq(C-x,q) and sq(x+4*K*V,q))
    assert tags==[1964,1972,2333,2887]
    bucket=[u for u in range(1,q) if tsq(u) in tags]
    assert len(bucket)==16 and all(sum(tsq(u)==x for u in bucket)==4 for x in tags)
    R=[]
    acc,total=1,0
    for u in range(1,p):
        if red(u,C,p):continue
        B=(2*C*u+4*K*u*(V-K*u*u))%p
        r=u+p*(-(red(u,C,m)//p)*pow(B,-1,p)%p)
        A=red(r,C,p*m)//m
        assert red(r,C,m)==0 and sq(red(r,S,p),p)
        R.append(r)
        a=L+D*((r-L)*pow(D,-1,m)%m)
        n=(U-a)//c+1
        J=[j for j in range(w) if (a+c*q*j)%l in unit47
           and sq(A+B*((a+c*q*j-r)//m),p)]
        mu=[(v-a)*pow(c*w,-1,q)%q for v in bucket]
        assert len(J)==208 and len(set(mu))==16
        args=[M,a,c,n,q,w,len(J),d,len(mu),*J,*mu]
        B0,tail,g,z=check_output([exe],input=(" ".join(map(str,args))+chr(10)).encode()).split()
        count=0
        for x in mu:
            eta=w*x
            lo,hi=-(eta//q),(n-1-eta)//q
            count+=sum((hi-j)//w-(lo-1-j)//w for j in J)
        assert count==int(B0)*d*208*16+int(tail)
        val=int(z,16)
        assert int(g)==gcd(val,M)==1
        acc,total=acc*val%M,total+count
        if len(argv)>2 and argv[2]=='first':
            assert r==2652 and count==2631908388
            assert sha256(z).hexdigest()=="40160377e36bc0388d58687973a5a6a8749875ec9b70407138af78e38e3515d3"
            raise SystemExit
    assert R==[2652,2610,199,157] and total==10527633544
    assert sha256(format(acc,"x").encode()).hexdigest()==(
        "3674b87a3774cbc933045811f950f019552cc0fa60435eaa131e24228162fa78")
    print(total,gcd(acc,M))
