import hashlib,pathlib,runpy,sys
from math import gcd,lcm
s=pathlib.Path(sys.argv[1])
assert hashlib.sha256(s.read_bytes()).hexdigest()=="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
r=runpy.run_path(str(s));r["frozen_controls"]()
E,S,pell,W,prime=(r[k] for k in ("E","S","pell","W","prime"))
t0=64631324164245514393583497656027420890866667
T0=280022543739129545452861894442299335787885807
A,B=E+S*t0,S*T0
Q=1621*(10079*1439*90227)**2
p,q=25799,20278919
assert all(prime(x) for x in [p,q,60509,457,2017,41,1889])
assert 41*1889==1+49284+28164 and all(x%4==1 for x in (41,1889))
assert pow(11,(60509-1)//2,60509)==1

def scalar_dickson(k,t,p):
    a,b=2,t
    for bit in bin(k)[2:]:
        aa=(a*a-2)%p; ab=(a*b-t)%p; bb=(b*b-2)%p
        a,b=(aa,ab) if bit=="0" else (ab,bb)
    return a
exc=60509
roots=[v for v in range(exc) if (v*v-49284*v+28164)%exc==0]
assert len(roots)==2
for x in roots:
    assert scalar_dickson(6051,x,exc)==2
    assert all(scalar_dickson(6051//a,x,exc)!=2 for a in (3,2017))

M=p*q
D=lcm(12899,921769)
assert M==523175831281 and gcd(M,2*B*D*Q)==1
for a in [p,q]:assert pell(2*B*D,a)==(1,0)
def quot(D):
    zz=pell(2*B*D,M*M)[1]
    return gcd(M,zz//gcd(M,zz))
assert quot(D)==1 and quot(p*D)==p
for u in [78800094,220514001]:
    assert u%p==9948
    w=W(pell(A+B*u,p*p)[1])%(p*p)
    assert w!=0 and w%p==0
print("paired native support",M,D,"ordinary batch 1, held-digit batch",p)
