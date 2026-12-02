"""Exact place-value reconstruction separate from the native join code."""
from hashlib import sha256
from itertools import product
from math import gcd,prod
from pathlib import Path

stock={}
exec(Path("sources/2027/five.py").read_text().split("for p in (*F,*I):")[0],stock)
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

K,left,right=chamber(32,6)
a=K*decode(left,37613)*decode(right,81648)
d=from_plus(34662954333)
assert d*from_plus(36465101474)==S
U,L,R,rows,bad=value(a,d)
assert (U%2**32,L,R,rows,bad)==(318189851,5,9,(1181,29,5501,53,P0),(11,))
assert tuple(j for j,e in enumerate(E,1) if (U*U-pow(3,e,121))%121==55)==(1,5)
def trace(q):
    return sorted({(x*x+(q*pow(x,-1,11))**2)%11 for x in range(1,11)})
ls,rs=trace(A),trace(S)
bad11={pow(3,e,11) for e in E}
assert ls==[5,7,8] and rs==[6,9,10] and bad11=={1,3,5}
assert [[int((6*(l+r))**2%11 not in bad11) for r in rs] for l in ls]==[
    [1,0,1],[0,1,1],[0,1,1]]
atoms=stock["active"][:36]
G=prod(q**e for q,e in atoms)
K=a//gcd(a,G)
K//=gcd(K,P0*P1)
goal=(73,1181,5501,P0)
controls=(
    (0,34275,335672,30179941721,821490395,12879,(5,10),goal,()),
    (0,202425,77859,33690027440,956629147,16067,(5,6),goal,()),
    (1,197024,303770,30799414210,444167003,11086,(8,10),goal,()),
    (2,123609,38988,34833123930,2399319451,13665,(7,10),goal,()),
    (0,42249,186201,35561490786,378435099,11892,(7,6),goal,(11,)),
    (0,2360,386318,30904984583,1038281819,17400,(7,10),
        (73,1181,5501,53,P0),(19,)),
)
for i,l,r,dc,tag,ht,tr,want,wrong in controls:
    aa=K*(1,P0,P1,P0*P1)[i]*decode(atoms[::2],l)*decode(atoms[1::2],r)
    dd=from_plus(dc)
    assert aa not in (a,A//a) and dd not in (d,S//d)
    U,L,R,actual,bad=value(aa,dd)
    assert (U%2**32,10000*(25+U*U)//H,(L,R),actual,bad)==(tag,ht,tr,want,wrong)
    print(tag,ht,actual,bad,tuple(U%(p*p) for p in goal),sha256(hex(U).encode()).hexdigest())

for p,n in ((5501,22),(1181,10),(P0,34)):
    s,t=A//a,S//d
    w=[pow(9,j,p) for j in range(n)]
    assert len(set(w))==n and pow(9,n,p)==1
    assert [j for j,k in enumerate(w)
            if (a*a+s*s+d*d*k+t*t*pow(k,-1,p))%p in (2,p-2)]==[0]
    print("clock",p,n)
