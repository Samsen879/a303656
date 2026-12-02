#!/usr/bin/env python3
"""Two original D=13 SEVEN-row integers; standard library, no inputs/search.

The 168 actual factors are reconstructed from cyclotomic/Aurifeuillian gcds
and 97 explicit proper divisors. No primality of any large factor is assumed.
Frozen main: 21ca85cc4eb2058ea165ceedabeb60425532a54d.
"""
from functools import cache
from math import gcd, isqrt, prod
from hashlib import sha256
import json

F=(73,1181,29,5501,53,956353,5301533)
E=(20748,45220,13260,184756,15708,20020,12540)
I=(7,11,19,23,31,101399)
assert all(all(p%r for r in range(2,isqrt(p)+1))for p in F+I+(13,))
B,C=3**92378,3**22610;A,S=(B-C)//2,(B+C)//2
def divisors(n):
    return sorted({d for r in range(1,isqrt(n)+1)if n%r==0 for d in(r,n//r)})
@cache
def phi(g,n):
    q=3**(g*n)-1
    for d in divisors(n)[:-1]:
        q,r=divmod(q,phi(g,d));assert r==0
    return q
def vp(x,p):
    assert x>0
    e=0
    while x%p==0:x//=p;e+=1
    return e
def refine(values):
    values=set(values)-{1}
    while True:
        order=sorted(values)
        hit=next(((x,y,gcd(x,y))for i,x in enumerate(order)
                  for y in order[:i]if gcd(x,y)>1),None)
        if hit is None:return order
        x,y,g=hit;values.difference_update((x,y))
        values.update({g,x//g,y//g}-{1})

base_word=(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672)
base,r=divmod(2*prod(v//(v&-v)for n in base_word for v in(phi(19,n),)),7)
assert r==0 and A%base==0
words=[phi(1,n)for n in divisors(69768)]
for n in divisors(69768):
    if n%12==6:
        j=n//6
        words.extend(gcd(phi(1,n),3**j+1+e*3**((j+1)//2))for e in(-1,1))
drop={2,13,73,956353,5301533}
old=[(q,vp(A,q))for q in refine(words+[base,A//C//base,*drop])if q not in drop]
assert len(old)==71 and sorted(c for q,c in old)==[1]*70+[2]

# Each row replaces old[index] by these proper factors and their exact quotient.
SPLITS={
10:[613],11:[103,307],12:[1871],14:[3079],15:[2851],16:[109,433],
17:[1597],22:[12853],23:[229,248749],25:[436357],26:[919],
27:[42509373931],28:[25309],29:[137,6458150122561],30:[409,49637281],
31:[761,31769,3302353],32:[2161,15121,10512289,16569793],
33:[457,2281,7753],34:[6213394261,35106034213],35:[119701],
36:[53958784909638588059956801],37:[889321681],38:[2842147681],
39:[54163,78031,1309455397],40:[13339,2370225727729,18922857792733],
41:[2053,796177,36441469,366009862219342685069818843],42:[1138519513],
43:[108541352593,1508513413743631110686752766593],44:[3877,475441789],
45:[647,1600789,39039719,29134285181591],
46:[3673,230736771829,889501314241,11786772814775877294179029,122217754676326531200106433310349],
47:[122985481,371973907,521988673,7838445147111847,228305540799690255462485437,1848212935645687272656073991399],
50:[883139339233,129518276313630399553,211063205771765084788013164175857],
51:[27361,2440513,554918257,16623820924559970193,4423467837534931894322017,65728693546627445845131812634758774881],
53:[68477,779415797],55:[28729,61561,595081,738721,12283273],
56:[87211,1116289,1261639],57:[133723],58:[379849,11240401],
59:[26423713],63:[6790753],64:[139537],65:[17443],
66:[302329,334793377],68:[2697697,129349873],70:[279073]}
atoms=[]
for i,(q,c)in enumerate(old):
    pieces=SPLITS.get(i,[]);last,r=divmod(q,prod(pieces));assert r==0
    atoms.extend((v,c)for v in pieces+[last])
atoms.sort()
assert len(atoms)==168 and all(q>1 for q,c in atoms)
assert sorted(c for q,c in atoms)==[1]*167+[2]
assert all(gcd(q,r)==1 for i,(q,c)in enumerate(atoms)for r,k in atoms[:i])
assert C*16*13*73*956353*5301533*prod(q**c for q,c in atoms)==A

# h,k,b73,b956353,b5301533; seven little-endian group codes; actual plus word.
CASES=[
((3,0,0,1,0),(13265393,14699238,13777760,1753529,6242336,14948540,10374696),
 2523089,19486,(144,304,2736,5168,7344,8208,15504,46512),
 1694572635,1975165424043182580,'484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf'),
((1,22610,1,0,0),(6381200,490855,5235742,13893999,14630719,5494999,7244860),
 1,21179,(272,304,816,912,2736,5168,8208,15504,46512),
 337744603,1962447964874440035,'5c52d5d29f916e42b0380f4663e05027505869de21eb0dc2dd2f8259081ede3f')]
def mul(z,w):return(z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
seen=set()
for anchor,codes,q,ell,js,low32,height,digest in CASES:
    h,k,b73,bP,bQ=anchor
    a=13*2**h*3**k*73**b73*956353**bP*5301533**bQ
    for g,code in enumerate(codes):
        for v,c in atoms[g::7]:
            width=2 if c==2 else 1;e=code&((1<<width)-1);code>>=width
            assert e<=c;a*=v**e
        assert code==0
    d=q*3**ell*prod(phi(1,j)for j in js)
    assert A%a==S%d==0
    assert(vp(a,3),vp(d,3))==(k,ell) and 0<ell<22610
    s,t=A//a,S//d
    x,rx=divmod(3*(s-13*a)+2*(t-13*d),26)
    y,ry=divmod(-2*(s-13*a)+3*(t-13*d),26)
    U,ru=divmod(169*(a*a+d*d)+s*s+t*t,26)
    assert rx==ry==ru==0 and U==B+2*(x*x+y*y)
    # Literal z=3-2i, iz=2+3i, both ORIGINAL Gaussian norm targets.
    minus=tuple(2*v for v in mul((x,y),(x+3*a+2*d,y-2*a+3*d)))
    plus=tuple(2*v for v in mul((x+3*a,y-2*a),(x+2*d,y+3*d)))
    assert sum(v*v for v in minus)==U*U-B*B
    assert sum(v*v for v in plus)==U*U-C*C
    assert(plus[0]-minus[0],plus[1]-minus[1])==(24*a*d,10*a*d)
    n,H=25+U*U,25+B*B
    assert H<n<=2*H and(U%64,U%3)==(27,2)
    values=[U*U-3**e for e in E]
    matrix=[[vp(v,p)for p in F]for v in values]
    assert matrix==[[(i&j).bit_count()%2 for j in range(1,8)]for i in range(1,8)]
    assert all(v%p for v in values for p in I)
    assert U%2**32==low32 and 10**18*n//H==height and U not in seen
    assert sha256(format(U,'x').encode()).hexdigest()==digest
    seen.add(U)
    print(json.dumps({'status':'PROVED_ORIGINAL_D13_SEVEN','minus_phase':k,'plus_phase':ell,
        'all_49_exact_valuations':matrix,'all_42_inert':True,'z':[3,-2],
        'both_original_norms':True,'heads':[27,2],'ordinary_height':True,
        'U_mod_2_32':low32,'floor_1e18_n_over_H':height,'U_hex_sha256':digest}))
