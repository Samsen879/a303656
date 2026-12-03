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
M = dict((o,int(h,16)) for o,h in stocks)[31]
state, owner, L, U, D = rec["unclosed_state_one_arms"][0]
assert (rec["j"],rec["partial_key"],state,owner)==(1,[443713,17],1,[31])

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
    path = Path(tmp)
    z = path/"archive.zip"
    z.write_bytes(b64decode("".join(archive["base64"]),validate=True))
    f = env["compute"](env["fields"](z),receipt)
    source = fetch(parent,pdir+"fast_progression.cpp",
        "f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608")
    src, exe = path/"masked.cpp", path/"masked"
    src.write_bytes(source.split(b"static Vec block_products")[0]
                    +Path(__file__).with_name("masked_suffix.cpp").read_bytes())
    run(["g++","-O3","-std=c++17",src,"-lgmpxx","-lgmp","-o",exe],check=True)

    E = rec["denominator"]*443713
    Q,rem = divmod(f["N"],E)
    assert rem==0 and Q%M==0 and gcd(Q//M,M)==1
    EL,EU = rec["height"]
    assert E*(L-D)<EL<=E*L<=E*U<=EU<E*(U+D) and E*L%32==17
    S = f["sigma"]
    C,K,V = S+52*f["A"],13*f["F"]*f["G"]*E,f["g"]*Q
    P = lambda u,c=C: c*u*u-(V-K*u*u)**2
    dp = lambda u: 2*C*u+4*K*u*(V-K*u*u)

    def lifts(p,k):
        out=[]
        for r in range(1,p):
            if P(r)%p: continue
            assert dp(r)%p and pow(P(r,S),(p-1)//2,p)==1
            for i in range(1,k):
                m=p**i
                r+=m*((-P(r)//m)*pow(dp(r),-1,p)%p)
            assert P(r)%p**k==0
            out.append(r)
        return out

    assert gcd(M,53*47)==1
    rp = lifts(53,2)
    assert rp==[2652,2610,199,157]
    for k in (2,4):
        rq = lifts(47,k)
        assert rq==({2:[1609,858,1351,600],
                     4:[2762859,4326080,553601,2116822]}[k])
        mp,mq = 53**2,47**k
        b,w = D*mp*mq,53*(47 if k==2 else 1)
        count,acc = 0,1
        for r in rp:
            for s in rq:
                a = L+D*((r-L)*pow(D,-1,mp)%mp)
                a += D*mp*((s-a)*pow(D*mp,-1,mq)%mq)
                assert L<=a<L+b and (a-L)%D==0 and a%mp==r and a%mq==s
                n = (U-a)//b+1
                mask = []
                for j in range(w):
                    u = a+b*j
                    lp = P(r)//mp+dp(r)*((u-r)//mp)
                    lq = P(s)//mq+dp(s)*((u-s)//mq)
                    if pow(lp,26,53)==1 and (k==4 or pow(lq,23,47)==1):
                        mask.append(j)
                assert len(mask)==(598 if k==2 else 26)
                terms = n//w*len(mask)+sum(j<n%w for j in mask)
                out = check_output([exe],input=(" ".join(map(str,
                      [M,a,b,n,w,len(mask),32,*mask]))+"\n").encode()).split()
                blocks,tail,g = map(int,out[:3])
                z = int(out[3],16)
                assert blocks==n//w//32 and blocks*32*len(mask)+tail==terms
                assert g==gcd(z,M)==1
                count+=terms
                acc=acc*z%M
        assert (count,sha256(format(acc,"x").encode()).hexdigest())=={
            2:(14718998334,"2f3f77323069097bda2db36aabcb1323864eb6662ec8ed4488cf7eed9cd5b246"),
            4:(13616096,"1fc614afbf818000dfe179f110d33aed8f6825075b1d9c28b6bb47074acfa0ad")
        }[k]
        print(k,count,gcd(acc,M))
    for (x,value) in [(308551513712421138509969,4),(308551513161751870493393,10)]:
        assert L<=x<=U and (x-L)%D==0 and P(x)%53**3==53**2 and P(x)%47**3==value*47**2
        v=V-K*x*x
        assert v>0 and (S-f["L0"]**2)*x*x<=v*v<=(S-f["L1"]**2)*x*x
        assert f["t0"]*x<=V<=f["t1"]*x and f["V0"]*x<=V+K*x*x<=f["V1"]*x
        assert gcd(x,M)==1 and f["N"]%(E*x)!=0
    assert pow(4,23,47)==1 and pow(10,23,47)==46

