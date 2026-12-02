import sys
from hashlib import sha256
from pathlib import Path

root = Path(sys.argv[1]).resolve()
stage = sys.argv[2] if len(sys.argv) > 2 else "full"
p = root / "wave-314/sources/2478/replay.py"
data = p.read_bytes()
assert sha256(data).hexdigest() == (
    "af096063b5f6b6ca8d46a9abd70fe632d3ac76a67fef7fbe844e5cd7b51626ae"
)
s = data.decode()

def edit(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

edit("L=int(sys.argv[2])", "L=F(sys.argv[2])")
edit("CASES={", """CASES={
  F(11,1024):(3*2**40,1000,1000,51811090888619,
    (51811090888618,51709875183364),(260729295887,168074281863),
    (22784800219284,22600730135738),65844106046),""")
edit("assert 40<zl<zu<60*l2 and 74*u2<52", """assert 28<zl<zu<29 and 74*u2<52
    assert Z==3*2**40 and Z>=8*10**9 and ln(F(8*10**9))[0]>22
    assert ln(F(105))[1]<5 and u2<1
    assert F(1152,840)/zu>F(1,30)
    assert F(2,840*28)+F(5,Z)<F(1,10**4)
    u=F(1,420*22)+F(1,280*22**2)
    ip=F(891,500)*F(11,14)*prod(1-F(1,p*p) for p in (5,13,17))
    sp=F(197074944,327511835)
    p5=F(88473600,102932291)
    assert sp/(1-u)<F(301,500)
    assert ip/(1-u)<F(4,3)
    assert (F(25,9)*p5)**2*ip/(1-u)<F(38,5)
    zmin=F(82400000000000,29)
    assert zmin<Z
    assert F(1001,1000)*zmin+824000000000>9*2**39*F(7,10)
    assert F(9999,10000)*zmin>7*2**39*F(7,10)
    assert F(15,37)*F(8*10**9,8*10**9-1)*(F(297,250)+F(86,125)/22)*F(10003,10000)<F(1,2)
    assert F(10001,10000)+29*(F(1,2**20)+F(60,2**27))<F(1001,1000)
    assert F(891,1850)*(2-28)+F(89,375)*28<0
    d7=(1+F(20*37**2,9*2**42))*(32+F(240,2**42))*F(50,27)/F(157,50)**2
    assert d7<F(61,10)
    assert c*c>9*Z and c>2*zu+140 and c>Z/2
    el,er,erhi=41*l2,zl,zu
    err=(F(3,2)/el**2+F(1,2)/er**2+1/el-1/erhi)/840
    assert err<F(4,100000)""")
edit("assert ln(F(11,10))[1]<F(1,10) and (213993*u2+1)*1000<H3",
     "assert H3>=10**6")
edit("((5,25,(3,)),(17,14,(3,5)))", "((5,17,(3,)),(17,10,(3,5)))")
edit('","assert LZ>40 and H3>=10**8")', '","assert LZ>22 and H3>=10**6")')
edit("return A/10+F(251,100)/(E0*lo(F(2197*H3*n,2000)))",
     "return A*hi(hi(F(3))+(1+213993*hi(F(2))/n)/H3)+F(251,100)/(E0*lo(F(2197*H3*n,2000)))")
edit("assert lo(F(Z))>40 and hi(F(2**74))<52",
     "assert lo(F(Z))>22 and Z>=8*10**9 and hi(F(2**74))<52")
edit("assert (213993*hi(F(2))+1)*1000<H3", "assert H3>=10**6")
edit("assert lo(F(q))>40", "assert q>=8*10**9 and lo(F(q))>22")
edit("NEWTAIL={1500:", "NEWTAIL={F(11,1024):(51811090888618,51709875183364),1500:")
edit("NEWPAY={1500:", "NEWPAY={F(11,1024):(22784800219284,22600730135738),1500:")
edit('"full","tail","guards","scalar")', '"full","tail","guards","scalar","low")')
edit("assert c>=2**55 and F(621,1000)*c>Z",
     "assert c>=2**42 and F(621,1000)*c>Z")
pin = 'raw=pin(P,"3686a5b169fb06871664b2330dd983adf3eed3f7f34af6cebf322e5c5fc18430")'
edit(pin, pin + """
    raw=edit(raw,'"assert c>=2**55 and a>b>Z"','"assert c>=2**42 and a>b>Z"')""")
band = r'''    b=edit(b,"    pools=[]","    Rs,ds=Rs[17:],ds[17:]\n    pools=[]")'''
edit(band, band + """
    a=edit(a,"38 < L < U < 52 and Z >= 2**55","22 < L < U < 52 and Z >= 40000")
    b=edit(b,"38<L<U<52 and Z>=2**55","22<L<U<52 and Z>=40000")
    a=edit(a,"range(41,101)","range(41,83)")
    b=edit(b,"range(41,101)","range(41,83)")""")
edit("assert ln(F(60,50))[1]/2+F(4,100000)+K/(Z*zl)<F(47,500)",
     "assert ln(zu/(41*l2))[1]/2+err+K/(Z*zl)<F(47,500)")
s += "\nif STAGE=='low': low_scan()\n"
sys.argv = [str(p), str(root), "11/1024", "joint", stage]
exec(compile(s, "<L=11/1024>", "exec"), {"__name__": "audit"})
