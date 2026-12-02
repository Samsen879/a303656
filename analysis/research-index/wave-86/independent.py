from math import comb
from itertools import product
from collections import Counter

def indices(dim,degree):
    if dim==0:
        yield ()
    else:
        for i in range(degree+1):
            for more in indices(dim-1,degree-i):
                yield (i,*more)

def valuations(matrix,p,k):
    n=len(matrix)
    vals=[]
    level=0
    mod=p**k
    for i in range(n):
        while True:
            pivot=next(((j,t) for j in range(i,n) for t in range(i,n) if matrix[j][t]%p),None)
            if pivot:
                break
            assert level<k-1
            level+=1
            mod//=p
            for j in range(i,n):
                for t in range(i,n):
                    matrix[j][t]//=p
        j,t=pivot
        matrix[i],matrix[j]=matrix[j],matrix[i]
        for row in matrix[i:]:
            row[i],row[t]=row[t],row[i]
        invert=pow(matrix[i][i],-1,mod)
        for j in range(i+1,n):
            multiple=matrix[j][i]*invert%mod
            if multiple:
                for t in range(i,n):
                    matrix[j][t]=(matrix[j][t]-multiple*matrix[i][t])%mod
        vals.append(level)
    return Counter(vals)

def smith_formula(p,radii):
    d=len(radii)
    axes=range(d)
    data=[]
    W=E=0
    for alpha in indices(d,p+1):
        if max(alpha)>=p:
            continue
        weight=sum(a*r for a,r in zip(alpha,radii))
        order=sum(alpha)
        W+=weight<=p+1
        E+=order in (1,2) and weight==p+2
        data.append(weight-1 if order in (1,2) else weight)
    for i,r in enumerate(radii):
        data.extend((p*r+1,(p+1)*r+1))
        for t in axes:
            if i<t:
                q=radii[t]
                b,c=p*r+q,r+p*q
                data.extend((min(b,c),max(b,c)+1))
    h=radii.count(1)
    count=W+E+h+h*(h-1)//2
    assert sum(v<p+2 for v in data)==count
    return Counter(data),count,W,E

def grid(p,radii,expected=None):
    d=len(radii)
    center=tuple(range(1,d+1))
    ix=list(indices(d,p+1))
    k=2+(p+1)*max(radii)
    mod=p**k
    matrix=[]
    for a in ix:
        coords=[c+p**r*t for c,r,t in zip(center,radii,a)]
        row=[]
        for beta in ix:
            val=1
            for n,b in zip(coords,beta):
                val=val*comb(n,b)%mod
            row.append(val)
        matrix.append(row)
    actually=valuations(matrix,p,k)
    formula,active,W,E=smith_formula(p,radii)
    assert actually==formula and sum(actually.values())==comb(p+1+d,d)
    if expected is not None:
        assert active==expected
    print("nonzero-center Smith",p,radii,active,"W",W,"E",E,"histogram",sorted(actually.items()))
    if all(r==1 for r in radii):
        assert active==comb(p+1+d,d)-comb(d+1,2)

def norm(a):
    return a[0]**2+a[1]**2

def multiply(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])

def original(x,u,v,y,z,w):
    s=y+z
    g=u*u-v*v+z*z-w*w
    b=2*z+w
    Q=2*(u*u-x*x-z*z-b*b)-g
    imag=g*b+s*Q+4*z*s*s
    rows=((g*z-4*z*s*b,imag+4*z*z*s),
          (g*z-4*z*s*s,imag),(g*z+4*z*s*s,imag))
    return rows,4*z*s

def controls():
    for x,u,v,y,z,w in product(range(-3,4),repeat=6):
        labels=x*x+y*y,u*u+z*z,v*v+w*w
        rows,root=original(x,u,v,y,z,w)
        assert [norm(f)-norm(rows[0]) for f in rows[1:]]==[root*root*(labels[0]-t) for t in labels[1:]]
        base=x*x-z*z
        rows=[multiply((z,w),val) for val in ((base+2*y*y,0),(base,2*y*u),(base,2*y*v))]
        changed=(labels[0],labels[1],v*v+z*z)
        R=-4*y*y*(z*z+w*w)
        assert [norm(f)-norm(rows[0]) for f in rows[1:]]==[R*(changed[0]-t) for t in changed[1:]]
        assert norm(rows[2])-norm(rows[0])-R*(labels[0]-labels[2])==R*(w*w-z*z)
    f,d=original(1,1,9,25,1,5)
    assert all(a%d==b%d==0 for a,b in f)
    coords=[(a//d,b//d) for a,b in f]
    assert [h+norm(r) for h,r in zip((626,2,106),coords)]==[1131]*3
    print("degree-six identity grid",7**6,"original target",1131,coords,"changed-label correction R*(w*w-z*z)")
    for d,k1,k2 in ((1,1,2),(-1,-1,2),(3,2,-5)):
        diagonal=[d*(k2-k1),-d*k2,d*k1,-d*k2,d*k1]
        assert len([x for x in diagonal if x])==5
    print("rank-five controls passed")

if __name__=="__main__":
    for p,radii,expected in ((5,(1,1,1),78),(5,(1,1,2),47),
                             (5,(1,2,3),22),(11,(1,1),88),
                             (5,(1,6),None),(5,(7,1),None),(5,(1,1,1,1),200)):
        grid(p,radii,expected)
    controls()
