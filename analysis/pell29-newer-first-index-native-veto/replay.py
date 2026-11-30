from math import isqrt

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def mul(a,b,q):
    y,w=a
    u,z=b
    return (y*u+29*w*z)%q,(y*z+w*u)%q

def pell(n,q):
    a,g=(1,0),(9801,1820)
    while n:
        if n&1:
            a=mul(a,g,q)
        g=mul(g,g,q)
        n//=2
    return a

def factors(k,q):
    w=pell(R+M*k,q)[1]
    return (1+90*w*w)%q,(13+450*w*w)%q

p=19207
q=p*p
assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
assert pell(R,q)==(142151833,46140948)
assert factors(0,q)==(9122*p,138213580)
assert 138213580%p==8
assert (9122*p*138213580)%q==294923485

T=291
assert pell(M*T,q)==(1,4551*p)
assert all(pell(M*(T//d),p)!=(1,0) for d in (3,97))
a,step=pell(R,p),pell(M,p)
roots=[]
for k in range(T):
    y,w=a
    assert (13+450*w*w)%p
    if (1+90*w*w)%p==0:
        b=factors(k,q)[0]//p
        s=180*y*w*4551%p
        j=-b*pow(s,-1,p)%p
        assert factors(k+T*j,q)[0]==0
        roots.append((k,b,s,j))
    a=mul(a,step,p)
assert roots==[(0,9122,3030,3775),(159,12583,16177,13766)]
assert factors(T*3775,p**3)[0]==5241*p*p
print("k=0 veto:",p,9122,8)
print("tame branches and first Hensel lifts:",roots)

rows=((2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
 (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
 (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
 (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
 (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
 (2,65,223),(2,81,2459),(1,41,419))
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
assigned={(c,e) for c,e,_ in rows}
assert len(forms)==47 and len(assigned)==27 and assigned<=forms
for c,e,p in rows:
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    q=p*p
    assert pell(M,q)==(1,0)
    w=pell(R,q)[1]
    v=(c*(40500*w**4+1620*w*w)+e)%q
    assert v and v%p==0
    if e==73:
        assert v==4259*4017
assert pell(R,4)[1]==0 and pell(M,4)==(1,0)
assert 40500*4**4%64==1620*4**2%64==0
assert 40500%81==1620%81==0
for p in (7,11):
    assert pell(R,p*p)==pell(M,p*p)==(1,0)
for c,e in forms-assigned:
    j=(abs(e)&-abs(e)).bit_length()-1
    assert (j<=4 and e//2**j%4==3 or
            e%3==0 and e%9!=0 or e%27==0 and e%81!=0 or
            any(e%p==0 and e%(p*p)!=0 for p in (7,11)))
print("47 negatives and exact e=73 verified")
