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
M = dict((o, int(h,16)) for o,h in stocks)[31]
assert rec["j"] == 1 and rec["partial_key"] == [443713,17]
state, owner, L, U, D = rec["unclosed_state_one_arms"][0]
assert (state, owner) == (1, [31])

parent = "34e9a45740dab59c18303239e30d568f2b555aa5"
pdir = "d13-true-qp3-f20-fixed-u-closure/"
head = "3db32ad09d58e2e614478c3efa588c4c4805144e"
fdir = "lean-q6c-native-f34-signed-control/"
env = {"__name__":"archive"}
exec(fetch(head, fdir+"export_f34.py",
    "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e"), env)
receipt = loads(fetch(head, fdir+"upstream-3337-receipt.json", env["RECEIPT_DIGEST"]))
archive = loads(fetch(parent, pdir+"pinned-parent.json","5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c"))

with TemporaryDirectory() as tmp:
    path = Path(tmp)
    z = path/"archive.zip"
    z.write_bytes(b64decode("".join(archive["base64"]), validate=True))
    f = env["compute"](env["fields"](z), receipt)
    src = path/"prod.cpp"
    src.write_bytes(fetch(parent, pdir+"fast_progression.cpp",
        "f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608"))
    exe = path/"prod"
    run(["g++","-O3","-std=c++17",src,"-lgmpxx","-lgmp","-o",exe], check=True)

    E = rec["denominator"]*443713
    Q, rem = divmod(f["N"], E)
    assert rem==0 and Q%M==0 and gcd(Q//M,M)==1
    EL,EU = rec["height"]
    assert E*(L-D)<EL<=E*L<=E*U<=EU<E*(U+D) and E*L%32==17
    S = f["sigma"]
    C,K,V = S+52*f["A"], 13*f["F"]*f["G"]*E, f["g"]*Q
    p,r = 53,3820083
    assert gcd(M,p)==1
    h,m = p**4,p**5
    P = lambda u: C*u*u-(V-K*u*u)**2
    assert r%p==2 and P(r)%m==7*h
    assert (2*C*r+4*K*r*(V-K*r*r))%p==10
    assert S%p==0 and C%p!=0 and pow(-1,26,p)==1
    digits = [j for j in range(p) if pow(7+10*j,26,p)==1]
    assert len(digits)==26

    acc, count = 1, 0
    for j in digits:
        a = L+D*((r+j*h-L)*pow(D,-1,m)%m)
        step = D*m
        n = (U-a)//step+1
        tag, nr, degree, blocks, tail, g, z = check_output(
            [exe], input=f"{M} {a} {step} {n} 8192\n".encode()).split()
        assert tag==b"END"
        assert list(map(int,[nr,degree,blocks,tail,g]))==[n,8192,n//8192,n%8192,1]
        z = int(z,16)
        assert 0<=z<M and gcd(z,M)==1
        acc, count = acc*z%M, count+n
    assert count==1478333000 and gcd(acc,M)==1
    assert sha256(format(acc,"x").encode()).hexdigest()==(
        "2a2c34daf8f5d794d019551845afa8ad5555878b80937113a3800bb7f579b06e")
    for uu,lead in [(308551510068314958637937,7),(308551513228202628699857,27)]:
        assert L<=uu<=U and (uu-L)%D==0 and P(uu)%m==lead*h
        num=V-K*uu*uu
        assert num>0 and (S-f["L0"]**2)*uu*uu<=num*num<=(S-f["L1"]**2)*uu*uu
        assert f["t0"]*uu<=V<=f["t1"]*uu
        assert f["V0"]*uu<=V+K*uu*uu<=f["V1"]*uu
        assert gcd(M,uu)==1 and f["N"]%(E*uu)!=0
        for modulus in (7,11,17**3,19**2,29,41**2,4297**2):
            assert gcd(uu,modulus)==1
            r1=(S*uu*uu-num*num)%modulus
            r2=P(uu)%modulus
            pp=next(p1 for p1 in (7,11,17,19,29,41,4297) if modulus%p1==0)
            for rr in (r1,r2):
                mm=modulus
                dv=0
                while mm>1 and rr%pp==0:
                    rr//=pp
                    mm//=pp
                    dv+=1
                assert mm==1 or dv%2==0 and pow(rr,(pp-1)//2,pp)==1
    print("PASS:", count, "addresses, pinned combined residue and two signed controls")

