import sys
from pathlib import Path
from hashlib import sha256

stack=Path(sys.argv[1]).resolve()
src=(stack/"rankzero_sixth.py").read_bytes()
assert sha256(src).hexdigest()==(
    "ef5cd09985222458e0cb8cb6aa5ddddafd1b5224bfaf475ca5697396773c7ad5")
sys.argv[1]=str(stack/"base205")
exec(src.decode().split("\n    C = {}",1)[0]+"\n    return raw,F\n")
raw,F=build(14)
env=dict(zip(raw.__code__.co_freevars,
             (c.cell_contents for c in raw.__closure__)))
pi,fc,rs,U,D,x1=(env[x] for x in ("pi","fc","rs","U","D","x1"))
a=(1,47,9,0)
_,basepoint=raw(a,(0,)*5,2)
slots=(7,15,23,31)
exps=(11,11,11,10)
weights=(705,-571,-189,55)
adj=((100,-120,20),(-728,648,80),(-18100,-6480,2020))
assert pi==list(range(27)) and fc==list(range(27,32))
maps={j:tuple((row,c) for row,c in zip(rs,U.ops[pi.index(j)]) if c)
      for j in pi}
last=sorted({row for j in slots[:3] for row,c in maps[j]})
assert set(rs)-set(last)=={24}
assert sum(len(maps[j]) for j in pi)==639
assert sum(len(maps[j]) for j in slots[:3])==71

def selected(x,m,want):
    count=0

    def mul(a,b):
        nonlocal count
        count+=1
        return a*b

    def coeff(u,v,j):
        lo=max(0,j-len(v)+1)
        hi=min(j,len(u)-1)
        return sum(mul(u[i],v[j-i]) for i in range(lo,hi+1))

    labels=(1740,1722,1688,1362)
    u=[(c,)+tuple(x[8*i:8*i+8]) for i,c in enumerate(labels)]
    yy=[[0]+[coeff(u[0],u[0],j) for j in range(1,15)]]
    yy += [[coeff(z,z,j) for j in range(17)] for z in u[1:]]
    rows={j-1:sum(mul(c,y[j]) for c,y in zip(weights,yy))%m
          for j in range(1,15)}
    for i,c in enumerate((405,25,91125),1):
        yy[i][0]-=c
    inv=pow(-22560,-1,m)

    def mix(row,start):
        return [0]*start+[mul(inv,sum(mul(c,yy[i+1][j])
                for i,c in enumerate(row)))%m for j in range(start,17)]

    A,B,K=(mix(row,int(i==2)) for i,row in enumerate(adj))
    high=[j+1 for j in want if 16<=j<=27]
    H={j:coeff(A,B,j)-(K[j] if j<=16 else 0)
       for j in list(range(1,17))+high}
    C=[609%m]
    inv=pow(1218,-1,m)
    for j in range(1,17):
        c=sum(mul(C[i],C[j-i]) for i in range(1,j))
        C.append(mul(H[j]-c,inv)%m)
    rows.update((j-1,(H[j]-coeff(C,C,j))%m) for j in high)
    rows[32]=(x[0]-1)%m
    assert set(rows)==set(want)
    return rows,count

def norm(z):
    return sum(c*t*t for c,t in zip(weights,z))

def read15(v,cache=None):
    # A supplied cache is an already certified unit-chart solution.
    depth,start=cache if cache is not None else (2,basepoint)
    assert 2<=depth<=11
    u,*s=a
    ac=r.shift((u,2*u,0,0,0),D.right,s)
    y=[t%p**depth for t in start]
    for j,c,w in zip(fc,ac,v):
        head=x1[j]+p*c+p*p*w
        assert (head-y[j])%p**depth==0
        y[j]=head%p**12
    stats=[]

    def lift(e,want,ids):
        q=p**e
        data,muls=selected(y,p*q,want)
        assert all(f%q==0 for f in data.values())
        digit={i:-sum(c*(data[j]//q) for j,c in maps[i])%p
               for i in ids}
        stats.append((muls,sum(len(maps[i]) for i in ids)))
        return digit

    for e in range(depth,11):
        for j,d in lift(e,rs,pi).items():
            y[j]+=p**e*d
    end=lift(11,last,slots[:3])
    z=tuple((y[j]+p**11*end.get(j,0))%p**(e+1)
            for j,e in zip(slots,exps))
    assert tuple(t%p**3 for t in z)==tuple(p**2*c for c in (1,10,10,9))
    low=tuple(t%p**e for t,e in zip(z,exps))
    digits=tuple(t//p**e for t,e in zip(z,exps))
    assert norm(low)%p**13==0
    carry=norm(low)//p**13%p
    value=(carry+sum(c*t for c,t in zip((2,9,4,2),digits)))%p
    assert value==norm(z)//p**13%p
    assert stats==[(1116,639)]*(11-depth)+[(1100,71)]
    return z,carry,digits,value

def check(v):
    z,c,d,h=read15(v)
    f,x=raw(a,v,14)
    full=F(x,p**14)
    assert len(full)==33 and not any(F(x,p**13))
    assert z==tuple(x[j]%p**(e+1) for j,e in zip(slots,exps))
    assert h==f[1]//p**13
    return z,c,d,h,[(j,w//p**13) for j,w in enumerate(full) if w],x

line0=(6067649,2099130,711970,93012,32096)
step=(62749995,21684652,7399029,970299,336743)
values=[]
for t in range(p):
    v=r.add(line0,step,t)
    z,c,d,h,bad,x=check(v)
    values.append(h)
    if t in (0,3):
        assert bad==([(14,1),(15,5)] if t==0 else [(14,7)])
        print("CONTROL",t,v,z,c,d,h,bad,r.digest(x))
assert values[:3]==[5,1,3]
assert values==[3*(t-3)**2%p for t in range(p)]

v=r.add(r.add(line0,step,3),(161051,0,0,0,0))
z,c,d,h,bad,x=check(v)
assert h==0 and not bad
print("FULL",v,c,d,h,r.digest(x))

v=r.add(v,(0,0,0,0,p**8),2)
z,c,d,h,bad,x=check(v)
assert (c,d,h)==(7,(1,3,1,2),0) and not bad
omitted=[]
for j,e in enumerate(exps):
    w=list(z)
    w[j]%=p**e
    assert norm(w)%p**13==0
    omitted.append(norm(w)//p**13%p)
assert omitted==[9,6,7,7]
_,low11=raw(a,v,11)
assert read15(v,(11,low11))==(z,c,d,h)
print("SHARP",v,z,c,d,h,omitted,r.digest(x))
print("LINE",tuple(values))
print("COST",10,9*1116+1100,9*639+71)

