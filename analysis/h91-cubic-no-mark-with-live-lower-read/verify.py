import hashlib,math,pathlib,runpy,sys
path=pathlib.Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()=="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
s=runpy.run_path(str(path))
s["frozen_controls"]()
E,S,pell,W,prime=(s[k] for k in ("E","S","pell","W","prime"))
t0=64631324164245514393583497656027420890866667
T0=280022543739129545452861894442299335787885807
A,B=E+S*t0,S*T0
l=10531
p=156511723
Q=1621*(10079*1439*90227)**2
assert prime(p) and prime(l) and prime(2477)
assert p==6*l*2477+1 and p%12==7 and p%(l*l)==45609762
assert math.gcd(p,110*Q*B)==1 and A%3==B%3==0
assert B%l==9036 and pow(10,(p-1)//2,p)==1
assert pow(11,(p-1)//2,p)==p-1
assert pow(-11,(p-1)//2,p)==1

def F(y):return (((y+356)*y+49286)*y+356)*y+1
def dF(y):return ((4*y+1068)*y+98572)*y+356
roots=(84606606,139272191,143635112,102020904)
assert len(set(roots))==4
assert all(F(y)%p==0 and dF(y)%p!=0 and y%p for y in roots)
assert tuple(pow(y,(p-1)//3,p) for y in roots)==(39968596,116543126,39968596,116543126)
assert tuple(pow(y,(p-1)//2,p) for y in roots)==(1,1,p-1,p-1)
assert pell((p-1)//l,p)!=(1,0)
d=l*2477
assert pell(B*d,p)==(1,0)
assert pell(B*(d//l),p)==(94560120,82132840)
assert pell(B*(d//2477),p)!=(1,0)
def w(u,m):return W(pell(A+B*u,m)[1])%m
persistence=723296046426301
assert pell(B*persistence,p)==(1,0)
assert pell(B*persistence,l**3)==(1,0)
for u,e,w_p in ((1191,1,4890982),(63365072170248,2,28661272)):
    assert u%2477==1191 and w(u,p)==w_p
    a=w(u,l**(e+1))
    assert a%(l**e)==0 and a
    print("native address",u,u%l,e,w_p)
assert B%81==0
n=A+(B//81)*76667501
assert n%3==1
x,z=pell(n,p*p)
assert W(z)%(p*p)==p*61162065
# Recover sqrt(250) in either split coordinate using y=(x+sqrt(250)z)^2.
xx,zz=x%p,z%p
r=(roots[0]-xx*xx-250*zz*zz)*pow(2*xx*zz,-1,p)%p
assert r*r%p==250 and (xx+r*zz)**2%p==roots[0]
for q,h in ((191,2),(643,3),(134339,2),(25233137,2)):
    assert prime(q)
    ls=pow(250,(q-1)//2,q)
    assert ls in (1,q-1)
    period=q-(1 if ls==1 else -1)
    assert pell(B*period,q**h)==(1,0) and pell(B*period,q**(h+1))!=(1,0)
assert pell(B,191)==pell(B,643)==(1,0) and w(0,191)==5 and w(0,643)==195
assert pow(11,(134339-1)//2,134339)==1
assert pow(-11,(25233137-1)//2,25233137)==25233136
print("PASS: four cubic-excluded roots, live lower digit, raw non-native root, four explicit Pell depth controls")
