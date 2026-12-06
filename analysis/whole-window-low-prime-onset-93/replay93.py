import sys
from pathlib import Path
from hashlib import sha256

ROOT=Path(sys.argv[1]).resolve()
STAGE=sys.argv[2] if len(sys.argv)>2 else "full"
p=ROOT/"wave-314/sources/2478/replay.py"
if not p.is_file():
    p=Path(__file__).with_name("base_replay.py")
b=p.read_bytes()
assert sha256(b).hexdigest()==(
    "af096063b5f6b6ca8d46a9abd70fe632d3ac76a67fef7fbe844e5cd7b51626ae")
s=b.decode()

def edit(a,c):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,c,1)

edit("CASES={",
     "CASES={\n"
     "  93:(2**55,4850,2700,31405524962,(31405524961,31326436893),"
     "(985105320,635014928),(10242783609,9124434791),13586337792767),")
edit('assert 40<zl<zu<60*l2 and 74*u2<52', '''assert 38<zl<zu<39 and 74*u2<52
    assert Z==2**55 and Z>=8*10**9
    assert ln(F(8*10**9))[0]>22
    assert ln(F(105))[1]<5 and u2<1
    assert F(1152,840)/zu>F(1,30)
    c4=F(1,2000)
    assert 2*c4/22+F(5,8*10**9)<F(1,10**4)
    assert F(15,37)*F(8*10**9,8*10**9-1)*(F(297,250)+F(86,125)/22)*F(10003,10000)<F(1,2)
    assert F(10001,10000)+F(51,50)*(F(1,2**27)+F(60,2**36))<F(1001,1000)
    assert F(891,1850)*(2-38)+F(89,375)*38<0
    assert F(9999,10000)*Z-92*2**49*u2>126134222311256
    el,er,erhi=50*l2,55*l2,55*u2
    err=(F(3,2)/el**2+F(1,2)/er**2+1/el-1/erhi)/840
    assert err<F(4,100000)''')
edit('assert ln(F(11,10))[1]<F(1,10) and (213993*u2+1)*1000<H3',
     'assert H3>=10**6')
edit('((5,25,(3,)),(17,14,(3,5)))',
     '((5,23,(3,)),(17,13,(3,5)))')
edit('","assert LZ>40 and H3>=10**8")',
     '","assert LZ>22 and H3>=10**6")')
edit("return A/10+F(251,100)/(E0*lo(F(2197*H3*n,2000)))",
     "return A*hi(hi(F(3))+(1+213993*hi(F(2))/n)/H3)"
     "+F(251,100)/(E0*lo(F(2197*H3*n,2000)))")
edit('assert lo(F(Z))>40 and hi(F(2**74))<52',
     'assert lo(F(Z))>22 and Z>=8*10**9 and hi(F(2**74))<52')
edit('assert (213993*hi(F(2))+1)*1000<H3','assert H3>=10**6')
edit('assert lo(F(q))>40','assert q>=8*10**9 and lo(F(q))>22')
edit('NEWTAIL={1500:', 'NEWTAIL={93:(31405524961,31326436893),1500:')
edit('NEWPAY={1500:', 'NEWPAY={93:(10242783609,9124434791),1500:')
edit('"full","tail","guards","scalar")','"full","tail","guards","scalar","low")')
s+="\nif STAGE=='low': low_scan()\n"
sys.argv=[str(p),str(ROOT),"93","joint",STAGE]
exec(compile(s,str(p),"exec"),{"__name__":"audit"})
