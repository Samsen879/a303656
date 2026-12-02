"""Exact place-value reconstruction separate from the native join code."""
from hashlib import sha256
from itertools import product
from math import gcd,prod
from pathlib import Path

stock={}
exec(Path("sources/2018/five.py").read_text().split("for p in (*F,*I):")[0],stock)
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

T5=(73,1181,29,53,P0)
controls=(
 (2,2462,5459,30968905746,3574642075,T5,(),13264),
 (15,12929,16253,34989976148,2964039003,T5,(),11426),
 (20,353,8100,35436135962,749130907,T5,(),18963),
 (6,4726,12920,34308075221,3249125339,(P0,P1),(),None),
 (15,11914,14275,30801878797,1670766299,(P0,P1),(),None),
 (6,3048,7908,32323034801,1425077851,(73,5501,53,P0),(19,23),None),
 (7,3584,11555,30803710273,1767791131,(73,29,5501,53,P0),(7,11),None),
 (7,14391,1040,30230454599,3716674843,(73,29,5501,53,P0),(7,19,23),None),
 (6,37613,81648,34662954333,318189851,(1181,29,5501,53,P0),(11,),None),
 (6,37613,81648,36465101474,318189851,(1181,29,5501,53,P0),(11,),None))
seen=set()
rep=[]
for i,(ix,l,r,dc,tag,full,bad,height) in enumerate(controls):
    K,left,right=chamber(28 if i<8 else 32,ix)
    a=K*decode(left,l)*decode(right,r)
    d=from_plus(dc)
    s,ra=divmod(A,a)
    t,rd=divmod(S,d)
    assert ra==rd==0 and a%2==s%2==0 and d%2==t%2==1
    x,y=(s-a)//2,(t-d)//2
    U=(a*a+s*s+d*d+t*t)//2
    h=25+U*U
    assert U==B+2*(x*x+y*y) and H<h<=2*H
    assert (U%64,U%3,U%2**32)==(27,2,tag)
    if height is not None:
        assert 10000*h//H==height and a not in old_a and d not in old_d
    assert 4*(x*x+y*y)*((x+a)**2+(y+d)**2)==U**2-B**2
    assert 4*((x+a)**2+y*y)*(x*x+(y+d)**2)==U**2-C**2
    rows=[]
    for j,p in enumerate(F,1):
        bits=[(pow(U,2,p*p)-pow(3,e,p*p))%(p*p) for e in E]
        if all(bits) and {i for i,b in enumerate(bits,1) if b%p==0}=={
                              i for i in range(1,8) if (i&j).bit_count()%2}:
            rows.append(p)
    assert tuple(rows)==full
    assert tuple(p for p in I if any(pow(U,2,p)==pow(3,e,p) for e in E))==bad
    if i<9:
        assert U not in seen
        seen.add(U)
    if i>=8:
        rep.append((U,a,d))
    print("literal",tag,full,bad,sha256(f"{U:x}".encode()).hexdigest())
assert rep[0][:2]==rep[1][:2] and rep[0][2]*rep[1][2]==S
print("three new exact heights and a reciprocal focused near miss")
