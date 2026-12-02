"""Exact place-value reconstruction separate from the native join code."""
from hashlib import sha256
from itertools import product
from math import gcd,prod
from pathlib import Path

stock={}
exec(Path("sources/2036/five.py").read_text().split("for p in (*F,*I):")[0],stock)
A,S,B,C,H,E,F,I=(stock[k] for k in ("A","S","B","C","H","E","F","I"))
P0,P1=956353,5301533
def decode(menu,code):
    place=1
    result=1
    for q,e in menu:
        result*=q**(code//place%(e+1))
        place*=e+1
    assert 0<=code<place
    return result
def from_plus(code):
    a,k=divmod(code,22611)
    menu,fixed=stock["right"]
    return fixed*decode(menu,a)*3**k
z=from_plus(35424943221)//3**18189
plus=[0]+[q for q,e in stock["right"][0]]
old=[]
for i,j,k,left,right in ((13,16,20205,3294714,17702807),
                         (3,17,20488,2383320,19545621),
                         (3,17,20488,3734748,2972934),
                         (3,17,20488,6650278,9522086)):
    a=stock["K"]*decode(stock["half"][0],left)*decode(stock["half"][1],right)
    d=z//plus[j]*plus[i]*3**k
    assert A%a==S%d==0
    old.append((a,d))
old_a={v for a,d in old for v in (a,A//a)}
old_d={v for a,d in old for v in (d,S//d)}
abase=[a for a,d in old]
K0=stock["K"]//gcd(stock["K"],P0*P1)
for j,left,right in ((4,8864762,4286858),(1,9240582,9921798),(5,12651520,5927212)):
    K=K0*(P0 if j&1 else 1)*(P1 if j&2 else 1)
    abase.append(K*decode(stock["half"][0],left)*decode(stock["half"][1],right))

def chamber(width,index):
    atoms=stock["active"][:width]
    G=prod(q**e for q,e in atoms)
    a=abase[index//4]
    K=a//gcd(a,G)
    K//=gcd(K,P0*P1)
    K*= (P0 if index&1 else 1)*(P1 if index&2 else 1)
    assert A%(K*G)==0
    return K,atoms[::2],atoms[1::2]

def value(a,d):
    s,ra=divmod(A,a)
    t,rd=divmod(S,d)
    assert ra==rd==0 and a%2==s%2==0 and d%2==t%2==1
    x,y=(s-a)//2,(t-d)//2
    numerator=2*B+4*(x*x+y*y)
    assert numerator==a*a+s*s+d*d+t*t
    U=numerator//2
    assert 4*(x*x+y*y)*((x+a)**2+(y+d)**2)==U**2-B**2
    assert 4*((x+a)**2+y*y)*(x*x+(y+d)**2)==U**2-C**2
    assert (U%64,U%3)==(27,2) and H<25+U*U<=2*H
    rows=[]
    for j,p in enumerate(F,1):
        sq=p*p
        bits=[(U*U-pow(3,e,sq))%sq for e in E]
        if all(bits) and [i for i,b in enumerate(bits,1) if b%p==0]==[
            i for i in range(1,8) if (i&j).bit_count()%2]:
            rows.append(p)
    bad=tuple(p for p in I if any((U*U-pow(3,e,p))%p==0 for e in E))
    return U,(a*a+s*s)%11,(d*d+t*t)%11,tuple(rows),bad
dold=from_plus(34308075221)
dd,rr=divmod(dold,40801)
assert rr==0 and dd*40801==dold and (S//dold)%6529==0
d=dd*6529*3
assert S%d==0 and d%dold
assert dold%3**20534==0 and dold%3**20535!=0
assert d%3**20535==0 and d%3**20536!=0
block=next(q for q,e in stock["right"][0] if q%40801==0)
assert block.bit_length()==394 and d%40801 and d%(block//40801)==0
K=stock["K"]//gcd(stock["K"],P0*P1)
goal=(73,1181,29,53,P1)
for chamber,l,r,tag,height,profile,bad in (
    (0,4946561,2897952,465571739,13016,goal,()),
    (0,9493441,15839996,455738715,13589,goal,(7,23)),
    (2,13772341,1767442,3693759963,13218,(73,1181,53,P1),()),
):
    a=K*(1 if chamber==0 else P1)*decode(stock["half"][0],l)*decode(stock["half"][1],r)
    U,_,_,rows,bad_actual=value(a,d)
    assert (U%2**32,10000*(25+U*U)//H,rows,bad_actual)==(tag,height,profile,bad)
    if tag==465571739:
        assert tuple(U%(p*p) for p in goal)==(4235,1216431,726,425,7743673573383)
    if tag==3693759963:
        assert U%29==1 and (U*U-pow(3,E[5],29**2))%29**2==0
    print(tag,height,rows,bad_actual,sha256(hex(U).encode()).hexdigest())
