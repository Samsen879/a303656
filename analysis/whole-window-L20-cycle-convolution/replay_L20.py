import sys
from pathlib import Path
from hashlib import sha256
ROOT=Path(sys.argv[1]).resolve()
STAGE=sys.argv[2] if len(sys.argv)>2 else "full"
p=ROOT/"wave-314/sources/2478/replay.py"
b=p.read_bytes()
assert sha256(b).hexdigest()=="af096063b5f6b6ca8d46a9abd70fe632d3ac76a67fef7fbe844e5cd7b51626ae"
s=b.decode()
def edit(a,c):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,c,1)

edit("L=int(sys.argv[2])","L=F(sys.argv[2])")
edit("CASES={","CASES={\n  F(1,1048576):(2**26,165,100,1161265482257150324,(0,0),(56100970643092,36166707939866),(0,0),8234311),")
edit('assert 40<zl<zu<60*l2 and 74*u2<52','''assert 18<zl<zu<19 and 74*u2<52
    assert Z==2**26 and Z>=10**6
    assert ln(F(4800162889))[0]>22
    assert ln(F(105))[1]<5 and u2<1
    assert F(1152,840)/zu>F(1,30)
    assert F(6,125*18)+F(5,Z)<F(27,10000)
    tu=ln(F(4800162889))[1]
    u=2*(F(3,125)*(F(3,2)/zl**2+1/zl)-(F(3,125)-F(1,2000))*(1/tu+F(1,2)/tu**2))
    assert 0<u<F(1,1250)
    ip=F(891,500)*F(11,14)*prod(1-F(1,p*p) for p in (5,13,17))
    sp=F(891,500)*F(22,56)*prod(1-F(1,p*p) for p in (3,7,11,19,23,31,43,47))
    p5=F(88473600,102932291)
    assert sp/(1-u)<F(301,500)
    assert ip/(1-u)<F(4,3)
    assert (F(25,9)*p5)**2*ip/(1-u)<F(38,5)
    assert H3==27225 and H5==10000
    assert ln(F(3))[1]<F(1099,1000) and ln(F(5))[1]<F(161,100)
    H=H3
    phi=list(range(H+1))
    for r in range(2,H+1):
        if phi[r]==r:
            for n in range(r,H+1,r):
                phi[n]-=phi[n]//r
    S=[sum(phi[1:t+1]) for t in (H3,H5)]
    SI=[sum(phi[n] for n in range(1,t+1) if n%4) for t in (H3,H5)]
    def cyclo(terms):
        return F(1099,1000)*terms[0]+F(161,100)*terms[1]+H3+H5
    K0,KI=cyclo(S),cyclo(SI)
    assert (K0,KI)==(F(29658580089,100),F(61788970301,250))
    assert C/2-F(1003,1000)*Z-K0-230*u2>SLACK
    def packing(K,d,e):
        u=d+e
        return F(Z,Z-1)*(2*e+u*ln(1+K/(u*Z))[1])/zl
    e=F(3,125)/zl
    assert packing(K0,F(1),F(27,10000))<F(943,10000)
    assert packing(K0,F(1,2),e)<F(637,10000)
    assert packing(KI,F(1,2),e)<F(592,10000)
    assert isqrt(Z)>=7481
    assert F(10027,10000)+F(51,50)*(F(1,2**13)+F(1,2**17)+23*F(1,2**19))<F(1003,1000)
    assert F(891,1850)*(2-18)+F(89,375)*18<0
    d7=(1+F(20*37**2,9*2**29))*(32+F(240,2**29))*F(50,27)/F(157,50)**2
    assert d7<F(61,10)
    m0=216*prod(p for p in range(7,35802,4) if all(p%d for d in range(2,isqrt(p)+1)))
    assert (2*680*m0).bit_length()==25820 and F(L*2**50,2**13)>4*25820+400
    assert c*c>9*Z and c>2*zu+140 and c>Z/2
    assert F(592,10000)<F(47,500) and Z==2**26''')
edit('assert ln(F(11,10))[1]<F(1,10) and (213993*u2+1)*1000<H3',
     'assert H3>=27225')
edit('((5,25,(3,)),(17,14,(3,5)))','((5,11,(3,)),(17,6,(3,5)))')
edit('NEWPAY={1500:', 'NEWPAY={F(1,1048576):(184274259825611038,184242142102972007),1500:')
edit('"full","tail","guards","scalar")','"full","tail","guards","scalar","low")')

edit('assert c>=2**55 and F(621,1000)*c>Z','assert c>=2**29 and F(621,1000)*c>Z')
edit('raw=pin(P,"3686a5b169fb06871664b2330dd983adf3eed3f7f34af6cebf322e5c5fc18430")',
     '''raw=pin(P,"3686a5b169fb06871664b2330dd983adf3eed3f7f34af6cebf322e5c5fc18430")
    raw=edit(raw,'"assert c>=2**55 and a>b>Z"','"assert c>=2**29 and a>b>Z"')''')
edit("R,d=R[17:],d[17:]","R,d=R[13:],d[13:]")
edit('B, Y, J, V = 2**28','B, Y, J, V = 2**26')
edit('count == 7313707','count == 1977401')
edit("""    b=edit(b,"    pools=[]","    Rs,ds=Rs[17:],ds[17:]\\n    pools=[]")""",
     """    b=edit(b,"    pools=[]","    Rs,ds=Rs[13:],ds[13:]\\n    pools=[]")
    a=edit(a,"38 < L < U < 52 and Z >= 2**55","18 < L < U < 52 and Z >= 27225")
    b=edit(b,"38<L<U<52 and Z>=2**55","18<L<U<52 and Z>=27225")
    a=edit(a,"range(41,101)","range(41,53)")
    b=edit(b,"range(41,101)","range(41,53)")""")
edit('assert ln(F(60,50))[1]/2+F(4,100000)+K/(Z*zl)<F(47,500)','assert F(592,10000)<F(47,500)')
edit("assert C/2-F(1001,1000)*Z-K-230*u2>SLACK","assert C/2-F(1003,1000)*Z-K-230*u2>0")
edit("assert 0<K/((Z-1)*zl)<F(1,100)","assert 0<K/((Z-1)*zl)<F(1,2)")
extra=r'''    a=edit(a,"4*60011+400","4*25820+400")
    b=edit(b,"4*60011+400","4*25820+400")
    a=edit(a,"slack = C/2-F(1001,1000)*Z-K-230*u2","slack = C/2-F(1003,1000)*Z-K-230*u2")
    b=edit(b,"assert C/2-Q(1001,1000)*Z-K-230*U2","assert C/2-Q(1003,1000)*Z-K-230*U2")
    b=edit(b,"float(C/2-Q(1001,1000)*Z-K-230*U2)","float(C/2-Q(1003,1000)*Z-K-230*U2)")
    a=edit(a,"K=F(167,500)*H3**2+F(49,100)*H5**2","K=F(29658580089,100)")
    b=edit(b,"K=Q(167,500)*H3**2+Q(49,100)*H5**2","K=Q(29658580089,100)")
    a=edit(a,"infl = K/((Z-1)*L)","infl = F(943,10000)")
    b=edit(b,"omega=K/((Z-1)*L)","omega=Q(943,10000)")
    a=edit(a,"assert 0 < infl < F(1,100)","assert 0 < infl < F(1,2)")
    b=edit(b,"assert 0<omega<Q(1,100)","assert 0<omega<Q(1,2)")
    a=edit(a,"F(761,100)*U,10**12)/(1-infl)","F(761,100)*U,10**12)/(1-F(592,10000))")
    b=edit(b,"Q(761,100)*U,grid=10**12)/(1-omega)","Q(761,100)*U,grid=10**12)/(1-Q(592,10000))")
    a=edit(a,"U/(1-2*infl)","U/(1-2*F(637,10000))")
    b=edit(b,"U/(1-2*omega)","U/(1-2*Q(637,10000))")
'''
k='    a=edit(a,"range(41,101)","range(41,53)")'
edit(k,extra+k)
edit("F(L*2**50,2**13)>4*60011+400 and min(H3,H5)>=10**6","F(L*2**50,2**13)>4*25820+400 and H3>=27225 and H5>=10000")
edit(k,'    a=edit(a,"min(H3,H5)>=10**6","H3>=27225 and H5>=10000")\n    b=edit(b,"min(H3,H5)>=10**6","H3>=27225 and H5>=10000")\n'+k)
asymmetric=r'''def asymmetric_tail():
    g={}
    exec(pin(W/"sources/2458/guards.py","93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"),g)
    ln=g["ln"]
    zl=ln(F(Z))[0]
    hlow,hup=ln(F(H3))
    l2=ln(F(2))[1]
    assert H3==27225 and H5==10000 and 10<hlow<hup<11
    assert ln(F(3))[0]>F(109,100) and F(9,100)*H3>l2
    assert ln(F(3))[1]<F(1099,1000) and ln(F(5))[1]<F(161,100)
    alpha,beta=F(4,5),F(8,5)
    assert F(8,5)*alpha>1/beta
    for k,cost in ((30,F(2407,1000)),(40,F(12,5))):
        A,M=alpha-F(1,k*k),beta-F(1,k*k)
        assert 1/A+alpha/(k*k)<F(4,3)
        assert 1/(A*M)+alpha/(M*k*k)+(alpha+beta/2)/(1-alpha/k)-1/(k*beta)<cost
    assert H3>=30**3
    low=[p for p in range(3,35802,4) if all(p%d for d in range(2,isqrt(p)+1))]
    assert len(low)==1914 and 2*prod(F(p,p-1) for p in low)>F(37,5)
    assert ln(F(35801))[1]<11 and l2<1
    assert F(1099,1000)+(1+21055)/F(H3)<2
    assert l2+2+F(251,1000)/F(891,500)<3
    assert F(1099,1000)*(3/F(157,50)**2+F(25,2*H3)+F(1,2*H3**2))+F(1,H3)<F(17,50)
    assert F(5,2)*F(1099,1000)+F(6,5)*F(161,100)+F(2709,165000)<F(47,10)
    ep=F(27,10000)
    u=1+ep
    norm=F(891,3700)*F(Z,Z-1)/zl
    L0=hup+3
    D=F(17,50)*4*H3**2/(u*Z)
    B0=2*ep+u*ln(1+D)[1]
    B1=2*u*l2
    diag=norm*(B0*L0+B1*(L0+2*l2))/(H3*H5)
    lo,hi=F(6299605249,10**10),F(6299605250,10**10)
    assert lo**3<F(1,4)<hi**3 and F(99,70)**2>2
    y=F(13,10**7)
    assert y**3*H3**4>1 and H3*isqrt(H3)==4492125
    def hj(j):
        t=3*(j+1)
        w=F(47,10)*4492125*2**(t//2)*(F(99,70) if t%2 else 1)/(u*Z)
        return 2*ep+u*ln(1+w)[1]
    J=32
    S=sum((1-lo)*hi**j*hj(j) for j in range(J))
    slope=F(3,2)*u*l2
    S+=hi**J*(hj(0)+slope*(J+hi/(1-hi)))
    off=norm*F(2407,1000)*y*L0*S
    power=F(53,10)/isqrt(Z)/zl*F(15,37)*((F(297,250)*ln(F(35801))[1]-F(1,2))/H3+F(297,250*35801))
    pterm=3*F(15,37)*F(Z,Z-1)*(F(297,250)+F(86,125)/zl)*(1+3*ep)/Z
    v=tuple(ceil(x*10**24) for x in (diag,off,power,pterm,diag+off+power+pterm))
    assert v==(2801378708131500,1129187190585705197,6874886269932490,22402026693381137,1161265482257150323)
    assert v[-1]+1==NEWPAID[L]
    print("lower-order directed tail",v,flush=True)
'''
h,rest=s.split('def tail(kind):\n',1)
_,rest=rest.split('def low_scan():\n',1)
s=h+asymmetric+'\ndef low_scan():\n'+rest
edit('if STAGE in ("full","guards"):', 'NEWPAID[L]=PAID\nif STAGE in ("full","guards"):')
old_tail='    got=tuple(tail(k) for k in ("a","p"))\n    assert got==(OLDTAIL if MODE=="capacity" else NEWTAIL[L])\n    assert max(got)<(PAID if MODE=="capacity" else NEWPAID[L])'
edit(old_tail,"    asymmetric_tail()")
s+="\nif STAGE=='low': low_scan()\n"
sys.argv=[str(p),str(ROOT),"1/1048576","joint",STAGE]
exec(compile(s,"<configured asymmetric L1/1048576>","exec"),{"__name__":"audit"})
