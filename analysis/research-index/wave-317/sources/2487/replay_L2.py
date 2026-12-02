import sys
from pathlib import Path
from hashlib import sha256

ROOT = Path(sys.argv[1]).resolve()
STAGE = sys.argv[2] if len(sys.argv) > 2 else "full"
p = ROOT / "wave-314/sources/2478/replay.py"
if not p.is_file():
    p = Path(__file__).with_name("base_replay.py")
b = p.read_bytes()
assert sha256(b).hexdigest() == (
    "af096063b5f6b6ca8d46a9abd70fe632d3ac76a67fef7fbe844e5cd7b51626ae"
)
s = b.decode()

def edit(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

edit("CASES={", """CASES={
  2:(5*2**47,3600,2300,639833137095,(639833137094,638419522328),
     (10755578423,6933277541),(225100859168,215339048821),6211630109666),""")
edit("assert 40<zl<zu<60*l2 and 74*u2<52", """assert 34<zl<zu<35 and 74*u2<52
    assert Z>=3**31 and 2**49<=Z<2**50
    assert ln(F(8*10**9))[0]>22
    assert ln(F(105))[1]<5 and u2<1
    assert F(1152,840)/zu>F(1,30)
    c4=F(1,2000)
    assert 2*c4/22+F(5,8*10**9)<F(1,10**4)
    assert F(15,37)*F(8*10**9,8*10**9-1)*(F(297,250)+F(86,125)/22)*F(10003,10000)<F(1,2)
    assert F(10001,10000)+35*(F(1,2**24)+F(60,2**32))<F(1001,1000)
    assert F(891,1850)*(2-34)+F(89,375)*34<0
    assert F(9999,10000)*3**31-2**49*u2>223*10**12
    p49,p50=2**49,2**50
    assert F(p50-Z,2)-F(p50+Z,840*34)-K>14*10**13
    d7=(1+F(20*37**2,9*2**50))*(32+F(240,2**50))*F(50,27)/F(157,50)**2
    assert d7<F(61,10)
    assert c*c>9*Z and c>2*zu+140 and c>Z/2
    el,er,erhi=49*l2,zl,zu
    err=(F(3,2)/el**2+F(1,2)/er**2+1/el-1/erhi)/840
    assert err<F(4,100000)""")
edit("assert ln(F(11,10))[1]<F(1,10) and (213993*u2+1)*1000<H3",
     "assert H3>=10**6")
edit("((5,25,(3,)),(17,14,(3,5)))", "((5,21,(3,)),(17,12,(3,5)))")
edit('","assert LZ>40 and H3>=10**8")', '","assert LZ>22 and H3>=10**6")')
edit("return A/10+F(251,100)/(E0*lo(F(2197*H3*n,2000)))",
     "return A*hi(hi(F(3))+(1+213993*hi(F(2))/n)/H3)+F(251,100)/(E0*lo(F(2197*H3*n,2000)))")
edit("assert lo(F(Z))>40 and hi(F(2**74))<52",
     "assert lo(F(Z))>22 and Z>=8*10**9 and hi(F(2**74))<52")
edit("assert (213993*hi(F(2))+1)*1000<H3", "assert H3>=10**6")
edit("assert lo(F(q))>40", "assert q>=8*10**9 and lo(F(q))>22")
edit("NEWTAIL={1500:", "NEWTAIL={2:(639833137094,638419522328),1500:")
edit("NEWPAY={1500:", "NEWPAY={2:(225100859168,215339048821),1500:")
edit('"full","tail","guards","scalar")', '"full","tail","guards","scalar","low")')
edit("assert c>=2**55 and F(621,1000)*c>Z",
     "assert c>=2**50 and F(621,1000)*c>Z")
pin = 'raw=pin(P,"3686a5b169fb06871664b2330dd983adf3eed3f7f34af6cebf322e5c5fc18430")'
edit(pin, pin + """
    raw=edit(raw,'"assert c>=2**55 and a>b>Z"','"assert c>=2**50 and a>b>Z"')""")
band = r'''    b=edit(b,"    pools=[]","    Rs,ds=Rs[17:],ds[17:]\n    pools=[]")'''
edit(band, band + """
    a=edit(a,"38 < L < U < 52 and Z >= 2**55","32 < L < U < 52 and Z >= 3**31")
    b=edit(b,"38<L<U<52 and Z>=2**55","32<L<U<52 and Z>=3**31")
    a=edit(a,"range(41,101)","range(41,99)")
    b=edit(b,"range(41,101)","range(41,99)")""")
edit("assert ln(F(60,50))[1]/2+F(4,100000)+K/(Z*zl)<F(47,500)",
     "assert ln(zu/(49*l2))[1]/2+err+K/(Z*zl)<F(47,500)")
s += "\nif STAGE=='low': low_scan()\n"
sys.argv = [str(p), str(ROOT), "2", "joint", STAGE]
exec(compile(s, "<configured L2>", "exec"), {"__name__": "audit"})
