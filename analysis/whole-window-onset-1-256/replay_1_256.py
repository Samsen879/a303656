import sys
from pathlib import Path
from hashlib import sha256

ROOT = Path(sys.argv[1]).resolve()
STAGE = sys.argv[2] if len(sys.argv) > 2 else "full"
p = ROOT / "wave-314/sources/2478/replay.py"
b = p.read_bytes()
assert sha256(b).hexdigest() == (
    "af096063b5f6b6ca8d46a9abd70fe632d3ac76a67fef7fbe844e5cd7b51626ae"
)
s = b.decode()

def edit(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new, 1)

edit("L=int(sys.argv[2])", "L=F(sys.argv[2])")
edit("CASES={", """CASES={
  F(1,256):(2**39,1000,1000,169033779469588,
    (169033779469587,168760823191335),(480804795258,309942986080),
    (62510382403165,62184222569029),150501539223),""")
edit("assert 40<zl<zu<60*l2 and 74*u2<52", """assert 27<zl<zu<28 and 74*u2<52
    assert Z==2**39 and Z>=8*10**9
    assert ln(F(8*10**9))[0]>22
    assert ln(F(105))[1]<5 and u2<1
    assert F(1152,840)/zu>F(1,30)
    assert F(2,840*27)+F(5,Z)<F(1,10**4)
    u=F(1,420*22)+F(1,280*22**2)
    ip=F(891,500)*F(11,14)*prod(1-F(1,p*p) for p in (5,13,17))
    sp=F(197074944,327511835)
    p5=F(88473600,102932291)
    assert sp/(1-u)<F(301,500)
    assert ip/(1-u)<F(4,3)
    assert (F(25,9)*p5)**2*ip/(1-u)<F(38,5)
    assert H3==H5==10**6
    assert ln(F(3))[1]<F(1099,1000) and ln(F(5))[1]<F(161,100)
    H=H3
    phi=list(range(H+1))
    for r in range(2,H+1):
        if phi[r]==r:
            for n in range(r,H+1,r):
                phi[n]-=phi[n]//r
    S=sum(phi[1:])
    SI=sum(phi[n] for n in range(1,H+1) if n%4)
    assert (S,SI)==(303963552392,253302793426)
    K0=F(2709,1000)*S+2*H
    KI=F(2709,1000)*SI+2*H
    assert (K0,KI)==(F(102929907928741,125),F(343099633695517,500))
    assert C/2-F(1001,1000)*Z-K0-230*u2>SLACK
    def packing(K,d,e):
        u=d+e
        return F(Z,Z-1)*(2*e+u*ln(1+K/(u*Z))[1])/zl
    e=1/(840*zl)
    assert packing(K0,F(1),F(1,10**4))<F(339,10000)
    assert packing(K0,F(1,2),e)<F(257,10000)
    assert packing(KI,F(1,2),e)<F(232,10000)
    assert K/((Z-1)*zu)>F(1,100)
    assert F(15,37)*F(8*10**9,8*10**9-1)*(F(297,250)+F(86,125)/22)*F(10003,10000)<F(1,2)
    assert F(10001,10000)+28*(F(1,2**19)+F(60,2**26))<F(1001,1000)
    assert F(891,1850)*(2-27)+F(89,375)*27<0
    d7=(1+F(20*37**2,9*2**41))*(32+F(240,2**41))*F(50,27)/F(157,50)**2
    assert d7<F(61,10)
    assert c*c>9*Z and c>2*zu+140 and c>Z/2
    assert 2**39==Z""")
edit("assert ln(F(11,10))[1]<F(1,10) and (213993*u2+1)*1000<H3",
     "assert H3>=10**6")
edit("((5,25,(3,)),(17,14,(3,5)))", "((5,16,(3,)),(17,9,(3,5)))")
edit('","assert LZ>40 and H3>=10**8")', '","assert LZ>22 and H3>=10**6")')
edit("return A/10+F(251,100)/(E0*lo(F(2197*H3*n,2000)))",
     "return A*hi(hi(F(3))+(1+213993*hi(F(2))/n)/H3)+F(251,100)/(E0*lo(F(2197*H3*n,2000)))")
edit("assert lo(F(Z))>40 and hi(F(2**74))<52",
     "assert lo(F(Z))>22 and Z>=8*10**9 and hi(F(2**74))<52")
edit("assert (213993*hi(F(2))+1)*1000<H3", "assert H3>=10**6")
edit("assert lo(F(q))>40", "assert q>=8*10**9 and lo(F(q))>22")
edit("NEWTAIL={1500:", "NEWTAIL={F(1,256):(169033779469587,168760823191335),1500:")
edit("NEWPAY={1500:", "NEWPAY={F(1,256):(62510382403165,62184222569029),1500:")
edit('"full","tail","guards","scalar")', '"full","tail","guards","scalar","low")')
edit("assert c>=2**55 and F(621,1000)*c>Z",
     "assert c>=2**41 and F(621,1000)*c>Z")
pin = 'raw=pin(P,"3686a5b169fb06871664b2330dd983adf3eed3f7f34af6cebf322e5c5fc18430")'
edit(pin, pin + """
    raw=edit(raw,'"assert c>=2**55 and a>b>Z"','"assert c>=2**41 and a>b>Z"')""")
band = r'''    b=edit(b,"    pools=[]","    Rs,ds=Rs[17:],ds[17:]\n    pools=[]")'''
edit(band, band + """
    a=edit(a,"38 < L < U < 52 and Z >= 2**55","22 < L < U < 52 and Z >= 40000")
    b=edit(b,"38<L<U<52 and Z>=2**55","22<L<U<52 and Z>=40000")
    a=edit(a,"K=F(167,500)*H3**2+F(49,100)*H5**2","K=F(102929907928741,125)")
    b=edit(b,"K=Q(167,500)*H3**2+Q(49,100)*H5**2","K=Q(102929907928741,125)")
    a=edit(a,"infl = K/((Z-1)*L)","infl = F(339,10000)")
    b=edit(b,"omega=K/((Z-1)*L)","omega=Q(339,10000)")
    a=edit(a,"assert 0 < infl < F(1,100)","assert 0 < infl < F(1,2)")
    b=edit(b,"assert 0<omega<Q(1,100)","assert 0<omega<Q(1,2)")
    a=edit(a,"F(761,100)*U,10**12)/(1-infl)","F(761,100)*U,10**12)/(1-F(232,10000))")
    b=edit(b,"Q(761,100)*U,grid=10**12)/(1-omega)","Q(761,100)*U,grid=10**12)/(1-Q(232,10000))")
    a=edit(a,"U/(1-2*infl)","U/(1-2*F(257,10000))")
    b=edit(b,"U/(1-2*omega)","U/(1-2*Q(257,10000))")
    a=edit(a,"range(41,101)","range(41,79)")
    b=edit(b,"range(41,101)","range(41,79)")""")
edit("assert ln(F(60,50))[1]/2+F(4,100000)+K/(Z*zl)<F(47,500)",
     "assert F(232,10000)<F(47,500)")
edit("assert C/2-F(1001,1000)*Z-K-230*u2>SLACK",
     "assert C/2-F(1001,1000)*Z-K-230*u2>0")
edit("assert 0<K/((Z-1)*zl)<F(1,100)", "assert 0<K/((Z-1)*zl)<F(1,2)")
s += "\nif STAGE=='low': low_scan()\n"
sys.argv = [str(p), str(ROOT), "1/256", "joint", STAGE]
exec(compile(s, "<L=1/256>", "exec"), {"__name__": "audit"})
