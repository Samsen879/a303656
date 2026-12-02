import ast
from math import gcd,isqrt
from pathlib import Path

root=Path(__file__).resolve().parent
tree=ast.parse((root/'sources/1908/h91_crossphase.py').read_text())
c={}
for n in tree.body:
    if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name):
        k=n.targets[0].id
        if k in ('E','S','BASE'):
            c[k]=ast.literal_eval(n.value)
E,S,BASE=(c[k] for k in ('E','S','BASE'))

def mul(a,b,m):
    x,y=a; z,w=b
    u,v=x*z+250*y*w,x*w+y*z
    return (u%m,v%m) if m else (u,v)
def power(a,e,m):
    v=(1,0)
    for bit in bin(e)[2:]:
        v=mul(v,v,m)
        if bit=='1':v=mul(v,a,m)
    return v
def pell(n,m=None): return power(BASE,n,m)
def inv(v,m): return v[0],-v[1]%m
def W(z): return 100*z**4+36*z*z+5
def raw(t,m): return W(pell(E+S*t,m)[1])%m
def C(x): return x**4-12322*x*x+7921
for p,z in ((2,1),(3,2),(5,4),(11,5),(23,5),(89,5)):
    assert pell(S,p)==(1,0) and raw(0,p)==z
assert pell(2*E,89)==(1,0)
for t,d in ((0,1),(208,563),(1400105,1763149),(17777,9913)):
    x,z=pell(S*d,200)
    y,v=pell(2*E+S*(2*t+d),200)
    assert x%8==y%8==1 and x%25==y%25==1
    assert gcd(gcd(C(x),x*y+89),200)==10
for n,d in ((0,1),(2,7),(5,9),(9,1),(8,8)):
    x,z=pell(d)
    y,v=pell(2*n+d)
    assert 5*(W(pell(n+d)[1])-W(pell(n)[1]))==2*z*v*(x*y+89)
print('all-prime exclusions, divisor 10 and unmodded identity controls pass')

p=3061
assert all(p%d for d in range(2,isqrt(p)+1))
def logs(a,b,T,m,targets):
    width=isqrt(T-1)+1
    table={}
    v=(1,0)
    for i in range(width):
        table[v]=i
        v=mul(v,b,m)
    jump=inv(v,m)
    ia=inv(a,m)
    ans=[]
    for actual in targets:
        v=mul(actual,ia,m)
        for j in range((T+width-1)//width):
            if v in table:
                t=j*width+table[v]
                if t<T:
                    assert mul(a,power(b,t,m),m)==actual
                    ans.append(t)
                break
            v=mul(v,jump,m)
    return sorted(ans)
def cross(k,d):
    m=p**k
    T=1531*p**(k-1)
    b=pell(2*S,m)
    a=pell(2*E+S*d,m)
    assert power(b,T,m)==(1,0) and power(b,T//1531,m)!=(1,0)
    if k>1: assert power(b,T//p,m)!=(1,0)
    assert all(1531%j for j in range(2,isqrt(1531)+1))
    x,z=pell(S*d,m)
    assert z%p and C(x)%m==0
    y=-89*pow(x,-1,m)%m
    f=lambda z: 250*z*z+1-y*y
    targets=[z for z in range(p) if f(z)%p==0]
    assert len(targets)==2
    step=p
    while step<m:
        targets=[z+step*((-f(z)//step)*pow(500*z,-1,p)%p) for z in targets]
        step*=p
        assert all(f(z)%step==0 for z in targets)
    ts=logs(a,b,T,m,[(y,z) for z in targets])
    assert all(raw(t,m)==raw(t+d,m)==0 for t in ts)
    return ts
assert cross(1,563)==[208,1445]
ts=cross(2,1763149)
assert ts==[1400105,1525353]
assert [raw(t,p**3)//p**2 for t in (ts[0],ts[0]+1763149,ts[1],ts[1]+1763149)]==[2048,1174,1913,230]
assert C(pell(S*563,p*p)[0])%(p*p)==7707598
assert C(pell(S*1763149,p**3)[0])%p**3==7420819032
assert C(pell(S*563,p)[0])%p==0 and raw(0,p)!=0
for d,which in ((1531,0),(269,1),(563,2)):
    x,z=pell(S*d,p)
    y,w=pell(2*E+S*(416+d),p)
    assert [i for i,h in enumerate((z,w,(x*y+89)%p)) if h==0]==[which]
print('complete cross addresses',208,1445,ts,'all depth-two pairs exact; next-depth obstructions')
