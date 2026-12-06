import sys
from pathlib import Path
from hashlib import sha256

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
  F(1,1024):(2**35,1000,200,18131781485172677,(0,0),
    (1104731257685,712150982707),(1634443756866004,1633723796906970),
    11827494180),""")
edit("assert 40<zl<zu<60*l2 and 74*u2<52", """assert 24<zl<zu<25 and 74*u2<52
    assert Z==2**35 and Z>=8*10**9 and ln(F(8*10**9))[0]>22
    assert ln(F(105))[1]<5 and u2<1
    assert F(1152,840)/zu>F(1,30)
    assert F(2,840*24)+F(5,Z)<F(1,10**4)
    u=F(1,420*22)+F(1,280*22**2)
    ip=F(891,500)*F(11,14)*prod(1-F(1,p*p) for p in (5,13,17))
    sp=F(197074944,327511835)
    p5=F(88473600,102932291)
    assert sp/(1-u)<F(301,500) and ip/(1-u)<F(4,3)
    assert (F(25,9)*p5)**2*ip/(1-u)<F(38,5)
    assert H3==10**6 and H5==40000
    assert ln(F(3))[1]<F(1099,1000) and ln(F(5))[1]<F(161,100)
    phi=list(range(H3+1))
    for r in range(2,H3+1):
        if phi[r]==r:
            for n in range(r,H3+1,r):
                phi[n]-=phi[n]//r
    S=[sum(phi[1:t+1]) for t in (H3,H5)]
    SI=[sum(phi[n] for n in range(1,t+1) if n%4) for t in (H3,H5)]
    assert (S,SI)==([303963552392,486345716],[253302793426,405282438])
    def cyclo(terms):
        return F(1099,1000)*terms[0]+F(161,100)*terms[1]+H3+H5
    K0,KI=cyclo(S),cyclo(SI)
    assert (K0,KI)==(F(41855000085196,125),F(139516657350177,500))
    assert C/2-F(1001,1000)*Z-K0-230*u2>SLACK
    def packing(K,d,e):
        u=d+e
        return F(Z,Z-1)*(2*e+u*ln(1+K/(u*Z))[1])/zl
    e=1/(840*zl)
    assert packing(K0,F(1),F(1,10**4))<F(979,10000)
    assert packing(K0,F(1,2),e)<F(623,10000)
    assert packing(KI,F(1,2),e)<F(587,10000)
    assert K/((Z-1)*zu)>F(1,100)
    assert F(15,37)*F(8*10**9,8*10**9-1)*(F(297,250)+F(86,125)/22)*F(10003,10000)<F(1,2)
    assert F(10001,10000)+25*(F(1,2**17)+F(60,2**23))<F(1001,1000)
    assert F(891,1850)*(2-24)+F(89,375)*24<0
    d7=(1+F(20*37**2,9*2**39))*(32+F(240,2**39))*F(50,27)/F(157,50)**2
    assert d7<F(61,10)
    assert c*c>9*Z and c>2*zu+140 and c>Z/2
    assert 2**35==Z""")
for old,new in (
    ("assert ln(F(11,10))[1]<F(1,10) and (213993*u2+1)*1000<H3",
     "assert H3>=10**6"),
    ("((5,25,(3,)),(17,14,(3,5)))","((5,15,(3,)),(17,8,(3,5)))"),
    ("NEWPAY={1500:","NEWPAY={F(1,1024):(1634443756866004,1633723796906970),1500:"),
    ('"full","tail","guards","scalar"','"full","tail","guards","scalar","low"'),
    ("assert c>=2**55 and F(621,1000)*c>Z","assert c>=2**39 and F(621,1000)*c>Z"),
    ("assert ln(F(60,50))[1]/2+F(4,100000)+K/(Z*zl)<F(47,500)",
     "assert F(587,10000)<F(47,500)"),
    ("assert C/2-F(1001,1000)*Z-K-230*u2>SLACK",
     "assert C/2-F(1001,1000)*Z-K-230*u2>0"),
    ("assert 0<K/((Z-1)*zl)<F(1,100)","assert 0<K/((Z-1)*zl)<F(1,2)"),
    ("F(L*2**50,2**13)>4*60011+400 and min(H3,H5)>=10**6",
     "F(L*2**50,2**13)>4*60011+400 and H3>=10**6 and H5>=40000"),
):
    edit(old,new)
pin = 'raw=pin(P,"3686a5b169fb06871664b2330dd983adf3eed3f7f34af6cebf322e5c5fc18430")'
edit(pin, pin + """
    raw=edit(raw,'"assert c>=2**55 and a>b>Z"','"assert c>=2**39 and a>b>Z"')""")
band = r'''    b=edit(b,"    pools=[]","    Rs,ds=Rs[17:],ds[17:]\n    pools=[]")'''
edit(band, band + """
    a=edit(a,"38 < L < U < 52 and Z >= 2**55","22 < L < U < 52 and Z >= 40000")
    b=edit(b,"38<L<U<52 and Z>=2**55","22<L<U<52 and Z>=40000")
    a=edit(a,"min(H3,H5)>=10**6","H3>=10**6 and H5>=40000")
    b=edit(b,"min(H3,H5)>=10**6","H3>=10**6 and H5>=40000")
    a=edit(a,"K=F(167,500)*H3**2+F(49,100)*H5**2","K=F(41855000085196,125)")
    b=edit(b,"K=Q(167,500)*H3**2+Q(49,100)*H5**2","K=Q(41855000085196,125)")
    a=edit(a,"infl = K/((Z-1)*L)","infl = F(979,10000)")
    b=edit(b,"omega=K/((Z-1)*L)","omega=Q(979,10000)")
    a=edit(a,"assert 0 < infl < F(1,100)","assert 0 < infl < F(1,2)")
    b=edit(b,"assert 0<omega<Q(1,100)","assert 0<omega<Q(1,2)")
    a=edit(a,"F(761,100)*U,10**12)/(1-infl)","F(761,100)*U,10**12)/(1-F(587,10000))")
    b=edit(b,"Q(761,100)*U,grid=10**12)/(1-omega)","Q(761,100)*U,grid=10**12)/(1-Q(587,10000))")
    a=edit(a,"U/(1-2*infl)","U/(1-2*F(623,10000))")
    b=edit(b,"U/(1-2*omega)","U/(1-2*Q(623,10000))")
    a=edit(a,"range(41,101)","range(41,71)")
    b=edit(b,"range(41,101)","range(41,71)")""")
h,rest = s.split("def tail(kind):\n",1)
_,rest = rest.split("def low_scan():\n",1)
s = h + '''def asymmetric_tail():
    g={}
    exec(pin(W/"sources/2458/guards.py","93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"),g)
    ln=g["ln"]
    zl=ln(F(Z))[0]
    hlow,hup=ln(F(H3))
    l2=ln(F(2))[1]
    assert H3==10**6 and H5==40000 and hlow>13 and hup<14
    assert ln(F(3))[0]>F(109,100) and F(9,100)*H3>l2
    assert ln(F(3))[1]<F(1099,1000)
    assert F(1099,1000)+(1+37000)/F(H3)<F(6,5)
    assert F(11,5)+F(251,1300)/F(891,500)<F(7,3)
    assert F(1099,1000)*(3/F(157,50)**2+F(14,10**6)+F(3,2*10**6)+F(1,2*10**12))+F(1,10**6)<F(17,50)
    assert F(2,5)**3>F(1,16)
    u=F(10001,10000)
    D=F(17,50)*4*H3**2/(u*Z)
    L0=hup+F(7,3)
    B0=F(2,10000)+u*ln(1+D)[1]
    B1=2*u*l2
    def series(t):
        return B0*L0+B1*(L0*t/(1-t)+l2*t/(1-t)**2)
    main=F(891,3700)*F(Z,Z-1)/zl*(series(F(1,2))/(H3*H5)+F(12,5*10**8)*series(F(2,5)))
    power=F(53,10)/isqrt(Z)/zl*F(15,37)*(F(297,250)*hup+F(86,125))/H3
    fifth=F(3,2*Z)
    v=tuple(ceil(x*10**24) for x in (main,power,fifth,main+power+fifth))
    assert v==(18079954913690184,8170825797391,43655745685101,18131781485172676)
    assert v[-1]<NEWPAID[L]
    print("asymmetric exact tail",v,flush=True)

def low_scan():
''' + rest
edit('if STAGE in ("full","guards"):', 'NEWPAID[L]=PAID\nif STAGE in ("full","guards"):')
edit('''    got=tuple(tail(k) for k in ("a","p"))
    assert got==(OLDTAIL if MODE=="capacity" else NEWTAIL[L])
    assert max(got)<(PAID if MODE=="capacity" else NEWPAID[L])''',
     "    asymmetric_tail()")
s += "\nif STAGE=='low': low_scan()\n"
sys.argv = [str(p), str(root), "1/1024", "joint", stage]
exec(compile(s, "<asymmetric L=1/1024>", "exec"), {"__name__":"audit"})
