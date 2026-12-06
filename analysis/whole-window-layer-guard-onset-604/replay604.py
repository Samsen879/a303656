import json, sys
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F

ROOT=Path(sys.argv[1]).resolve()
STAGE=sys.argv[2] if len(sys.argv)>2 else "full"
assert STAGE in ("full","guards","tail","low","scalars")
W=ROOT/"wave-309"
P=ROOT/"wave-313/sources/2471"
L,Z,I,J=604,26761*2**43,3500,1800
H3,H5=I*I,J*J
TAIL=(9564071723,9565409937)
PAID=max(TAIL)+1
LOW=(304836763,196502086)
TOTAL=(2827259910,2438816993)

def pin(path,digest):
    b=path.read_bytes()
    assert sha256(b).hexdigest()==digest,path
    return b.decode()

def edit(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b,1)

def run(s,p,*args):
    saved=sys.argv
    try:
        sys.argv=[str(p),*(str(a) for a in args)]
        exec(compile(s,str(p),"exec"),{"__name__":"audit","__file__":str(p)})
    finally:
        sys.argv=saved

def guards():
    g={}
    p=W/"sources/2458/guards.py"
    exec(pin(p,"93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"),g)
    ln=g["ln"]
    l2,u2=ln(F(2))
    zm=26760*2**43
    z,v=ln(F(Z))
    assert ln(F(zm))[1]<40<z<v<60*l2
    assert F(9999,10000)*zm-603*2**49*u2>64985604126676
    C=F(693147,10**6)*L*2**50
    c=F(99,100)*C
    K=F(167,500)*H3**2+F(49,100)*H5**2
    assert C/2-F(1001,1000)*Z-K-230*u2>2168792254022
    assert F(1001,1000)*zm+F(167,500)*10**16-C/2>3273761619630588
    assert c>=2**55 and F(621,1000)*c>Z
    assert F(L*2**50,2**13)>4*60011+400
    assert min(H3,H5)>=10**6 and 0<K/((Z-1)*z)<F(1,100)
    assert ln(F(60,50))[1]/2+F(4,100000)+K/(Z*z)<F(47,500)
    assert ln(F(3))[0]-u2/H3>F(2197,2000)
    tags=tuple((n**32).bit_length()-1 for n in ((Z-1)//2,H3,H5))
    assert tags==(1814,753,692)
    assert all(a<=b for a,b in zip(tags,(1887,960,904)))
    for b,a in ((3,F(91,100)*c),(5,F(621,1000)*c)):
        assert ln(F(b))[1]*(a+4)+ln(F(4))[1]<c
    for p,e,axes in ((5,24,(3,)),(17,14,(3,5))):
        assert p**e<=Z<p**(e+1) and (p-1)*p**e>max(H3,H5)
        for b in axes:
            assert pow(b,(p-1)//2,p)==p-1 and pow(b,p-1,p*p)!=1
    for X in (F(401,4),F(403,4)):
        for s in (3**2+5**3,3**3+5**2):
            assert (2*X-s)//1-(X-s)//1==(2*X)//1-X//1
    q=W/"sources/updates/wave-292/window_family.py"
    ns={"__file__":str(q),"__name__":"audit"}
    exec(pin(q,"e0554461d2ae9f709543a3c8f5cd8ae65e32e2b260c52bef70091f9567039dc3"),ns)
    ns["controls"]()
    receipt=W/"sources/updates/wave-295/receipts/physical-moment.raw.json"
    r=json.loads(pin(receipt,"2bdf23681fde3d4805a538ed9c4ef1cb568b1aef3033a04414f74cb7690f6db8"))
    assert F(r["K42_upper_num"],r["K42_upper_den"])==F(276048209661,10**12)<F(277,1000)
    assert 16*F(31,100)**2*F(19,100)<F(2,3)**3
    t=F(41600,45074619)
    assert 10*(1+F(1,10**18))*F(1,2**220)*(1/t**2+128/t)<F(1,10**18)
    assert 2*128**2*F(1,2**357)+F(2,2**256)<F(1,10**18)
    print("604 physical guards PASS",flush=True)

def tails():
    p=P/"two_clock_tail.py"
    s=pin(p,"a1d786b3641cb2f73a21b4a838578d0f18f76662748697712a866d502ea7c2e0")
    s=edit(s,'L in (1700, 1750)','L == 604')
    s=edit(s,'LZ>40 and H3>=10**8','LZ>40 and H3>=10**6')
    s=edit(s,'Z=(35 if L==1750 else 34)*2**54','Z=26761*2**43')
    s=edit(s,'H3,H5=17500**2,12500**2','H3,H5=3500**2,1800**2')
    s=edit(s,'alpha=F(891,500)/E0',
           'alpha=F(891,500)/E0\n'
           'loghi=(lambda x:ns["ln"](x)[1]) if kind=="a" else ns["logup"]\n'
           'C=26619*loghi(F(2))\n'
           'def eta(j):\n'
           '    return loghi(loghi(F(3))+(1+C/j)/H3)\n')
    s=edit(s,'alpha/10+F(251,100)/(E0*loglo(F(2197*H3*j,2000)))',
           'alpha*eta(j)+F(251,100)/(E0*loglo(F(2197*H3*j,2000)))')
    s=edit(s,'assert 27000*F(7,10)+1<F(H3,1000)',
           'assert min(H3,H5)>=10**6 and eta(256)<=eta(1)')
    s=edit(s,'sub=24 if L==1750 else 48','sub=32')
    s=s.split("\nexpect=")[0]+(
        "\nassert result[-1]==(9564071723 if kind=='a' else 9565409937)\n"
        "assert result[-1]<9565409938\nprint(L,kind,result,flush=True)\n")
    for kind in ("a","p"):
        run(s,p,kind,L,W)

def low_scan():
    p=P/"low_degree.py"
    s=pin(p,"c9a3e557e1e47dd35969d317b4c0cb3557897abe183a4baea3035395f24819d6")
    s=edit(s,"else (2048,1850,1750,1700))","else (604,))")
    s=edit(s,"assert tuple(result)==expected[cutoff,L]",
           "assert tuple(result)==((304836763,196502086) if L==604 else expected[cutoff,L])")
    run(s,p)

def scalers():
    p=P/"invoice.py"
    s=pin(p,"5c1b9da0372b56ab5c3283761f4e2a58ae7b616c705ee3f02431d804611c62d7")
    s=s.split("\nfor L,Z,j5,T,I,lows,totals,ea,ep in ")[0]
    s+=f"\nL,Z,T,lows,totals={L,Z,PAID,LOW,TOTAL!r}\n"
    s+=r'''
for ix,low in enumerate(lows):
    sys.argv=[str(P),str(U)]
    mark="    line='data = json.loads(read(posterior,"
    filt=("    src=swap(src,'    table = {int(j)',"
          "'    if col.startswith(\"caps_safe\")!="+str(ix==0)
          +": continue'+chr(10)+'    table = {int(j)')\n")
    ss=edit(s,mark,filt+mark)
    ns=dict(__name__="audit",I=17,LOW=low,EXACT61=False,SAFE=ix==0)
    exec(compile(ss,str(P),"exec"),ns)
    ns["window"](L,Z,3500,1800,T,*totals)
'''
    run(s,p,W)

for stage,fn in (("guards",guards),("tail",tails),("low",low_scan),("scalars",scalers)):
    if STAGE in ("full",stage):
        fn()
