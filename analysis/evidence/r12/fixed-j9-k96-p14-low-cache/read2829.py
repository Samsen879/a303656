import sys
from pathlib import Path

source=Path(sys.argv[1]).read_text()
sys.argv=sys.argv[1:]
assert "\ndef read15(" in source
exec(compile(source.split("\ndef read15(",1)[0],"<unit chart>","exec"))

def Kstar(i):
    return i,5-i,4-4*i,-3*i,9

def mu(i,u):
    x,y,z,s,t=u
    c=7*x+6*z+9*s+6*t
    return ((9,1+2*i+c,10+9*i+9*x+4*y+7*z+6*s+4*t),
            (0,7,2+3*i+c))

def corr(i,f,u=None):
    b=[0,-p*p,2*p+3*p*p*(i+1)]
    c=[0,0,3*p*p]
    if u is not None:
        db,dc=mu(i,u)
        b=[v+p**3*w for v,w in zip(b,db)]
        c=[v+p**3*w for v,w in zip(c,dc)]
    return (f[28]-sum(v*f[j] for j,v in zip((25,26,27),b) if v),
            f[29]-sum(v*f[j] for j,v in zip((25,26,27),c) if v))

O=(0,)*5
nodes=[(0,O),(1,O)]+[(0,r.unit(5,j)) for j in range(5)]
for i,u in nodes:
    _,x=raw(a,r.add(Kstar(i),u,p),4)
    M=p**4
    f=F(x,M*M)
    for j in range(32):
        z=F(r.add(x,r.unit(32,j),M),M*M)
        jet=tuple((v-w)%(M*M)//M for v,w in zip(z,f))
        assert all(t%M==0 for t in corr(i,jet,u)),(i,u,j)
        if u==O:
            assert all(t%p**3==0 for t in corr(i,jet)),(i,j)
print("JET",len(nodes),32)

u0,*w=a
ac=r.shift((u0,2*u0,0,0,0),D.right,w)
heads=tuple(x1[j]+p*c for j,c in zip(fc,ac))

def prefix(y):
    dv=tuple(y[j]-h for j,h in zip(fc,heads))
    assert all(t%p**2==0 for t in dv)
    v=tuple(t//p**2%p**2 for t in dv)
    i=v[0]%p
    assert tuple(t%p for t in v)==tuple(t%p for t in Kstar(i))
    return i,tuple((t-s)//p%p for t,s in zip(v,Kstar(i)))

def short_tail(x,m,depth):
    count=0
    def mul(a,b):
        nonlocal count
        count+=1
        return a*b
    def coef(u,v,j):
        return sum(mul(u[i],v[j-i]) for i in
                   range(max(0,j-len(v)+1),min(j,len(u)-1)+1))
    u=[(c,)+tuple(x[8*i:8*i+8])
       for i,c in enumerate((1722,1688,1362),1)]
    yy=[[coef(z,z,j) for j in range(17)] for z in u]
    for j,c in enumerate((405,25,91125)):
        yy[j][0]-=c
    inv=pow(-22560,-1,m)
    def mix(row,start):
        return [0]*start+[mul(inv,sum(mul(c,y[j])
                           for c,y in zip(row,yy)))%m
                         for j in range(start,17)]
    A,B,K=(mix(row,int(i==2)) for i,row in enumerate(adj))
    inv=pow(1218,-1,m)
    C=[609%m]
    for j in range(1,17):
        C.append(mul(coef(A,B,j)-K[j]-
                     sum(mul(C[k],C[j-k]) for k in range(1,j)),inv)%m)
    first=26 if depth==10 else 27
    ans={j-1:(coef(A,B,j)-coef(C,C,j))%m for j in range(first,31)}
    assert count==(781 if depth==10 else 767)
    return ans

def read2829(y,depth):
    assert depth in (10,11)
    i,u=prefix(y)
    f=short_tail(y,p**14,depth)
    z=corr(i,f,u if depth==10 else None)
    assert all(t%p**13==0 for t in z)
    return tuple(t//p**13%p for t in z)

fixtures=[
    ((96668644,33584704,11075209,1557406,418350),[(14,4)],(1,10),(2,6)),
    ((96990746,33584704,11075209,1557406,418350),[],(6,1),(0,3)),
]
for v,bad,naive,cut9 in fixtures:
    _,x=raw(a,v,14)
    f=F(x,p**14)
    assert len(f)==33 and not any(t%p**13 for t in f)
    assert [(j,t//p**13) for j,t in enumerate(f) if t]==bad
    y11=tuple(t%p**11 for t in x)
    y10=tuple(t%p**10 for t in x)
    r11=short_tail(y11,p**14,11)
    full11=F(y11,p**14)
    assert all(full11[j]==t for j,t in r11.items())
    assert read2829(y10,10)==read2829(y11,11)==tuple(
        t//p**13 for t in f[28:30])==(0,0)
    wrong=corr(v[0]%p,short_tail(y10,p**14,11))
    assert tuple(t//p**13%p for t in wrong)==naive
    assert read2829(tuple(t%p**9 for t in x),10)==cut9
    _,cache10=raw(a,v,10)
    assert read2829(cache10,10)==(0,0)
    if bad:
        assert (r11[28],r11[29])==(p**13+p**12,7*p**13)
    print("CONTROL",v,bad,naive,cut9,r.digest(x),x)

