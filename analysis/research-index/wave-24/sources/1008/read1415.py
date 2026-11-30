import sys
from pathlib import Path

source=Path(sys.argv[1]).read_text()
sys.argv=sys.argv[1:]
assert "\ndef read15(" in source
exec(compile(source.split("\ndef read15(",1)[0],"<read15 setup>","exec"))

HEAD=(5,13,21,29)
MID=(6,14,22,30)
TOP=(7,15,23,31)

def key(i):
    return i,(5-i)%p,(4-4*i)%p,(-3*i)%p,9

for i in range(p):
    _,x=raw(a,key(i),3)
    c=7*(i+1)%p
    assert tuple(x[j]%p for j in HEAD)==(1,10,10,9)
    for h,l,t in zip(HEAD,MID,TOP):
        assert (x[l]-(p+p*p*c)*x[h])%p**3==0
        assert (x[t]-p*p*x[h])%p**3==0
        assert (x[t]-p*x[l])%p**3==0

def rows13to15(y):
    f13=f14=f15=0
    for h,l,t,w in zip(HEAD,MID,TOP,weights):
        A,L,T=y[h],y[l],y[t]
        at,lt,ll,tt=A*T,L*T,L*L,T*T
        f13+=w*(at+at+ll)
        f14+=w*(lt+lt)
        f15+=w*tt
    return f13,f14,f15

def corrected(y,c):
    f,g,h=rows13to15(y)
    g,h=g-(p+p*p*c)*f,h-p*p*f
    assert g%p**13==h%p**13==0
    return g//p**13%p,h//p**13%p

def read1415(v,cache=None,trace=False):
    i=v[0]%p
    assert tuple(t%p for t in v)==key(i)
    c=7*(i+1)%p
    # A supplied cache is a certified unit-chart solution for this head.
    depth,start=cache if cache is not None else (2,basepoint)
    assert 2<=depth<=11
    u,*s=a
    ac=r.shift((u,2*u,0,0,0),D.right,s)
    y=[t%p**depth for t in start]
    for j,b,t in zip(fc,ac,v):
        head=x1[j]+p*b+p*p*t
        assert (head-y[j])%p**depth==0
        y[j]=head%p**11
    nprod=ndot=0
    for e in range(depth,11):
        q=p**e
        data,mult=selected(y,p*q,rs)
        assert all(f%q==0 for f in data.values())
        for j in pi:
            digit=-sum(b*(data[l]//q) for l,b in maps[j])%p
            y[j]+=q*digit
        nprod+=mult
        ndot+=sum(len(maps[j]) for j in pi)
    assert (nprod,ndot)==((11-depth)*1116,(11-depth)*639)
    ans=corrected(y,c)
    return (ans,tuple(y)) if trace else ans

line=(25538562,8808140,3018043,387537,145594)
step=(62749995,21684652,7399029,970299,336743)
_,cache5=raw(a,line,5)
assert all(t%p**3==0 for t in step)
seen=[]
for t in range(p):
    v=r.add(line,step,t)
    ans,y=read1415(v,trace=True)
    assert read1415(v,(5,cache5))==read1415(v,(11,y))==ans
    assert ans==((7*t*t+7*t+2)%p,3*(t-2)**2%p)
    tail,x=raw(a,v,14)
    assert not any(F(x,p**13))
    assert tuple(z%p**11 for z in x)==y
    assert ans==tuple(z//p**13 for z in tail[:2])
    seen.append(ans)
    if t in (0,2):
        bad=[(j,z//p**13) for j,z in enumerate(F(x,p**14)) if z]
        assert bad==([(14,2),(15,1)] if t==0 else [])
        print("PAIR",t,v,ans,bad,r.digest(x),x)
        if t==2:
            assert rows13to15(y)[2]//p**13%p==7
            thin=list(y)
            thin[5]%=p**10
            assert corrected(thin,7*6%p)==(3,0)
            print("LOWERED",(3,0))
print("LINE",seen)
print("COST",9,10044,5751,30)

