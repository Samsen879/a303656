from fractions import Fraction

def conv(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]+=x*y
    return z

def original(x,M):
    labels=(1740,1722,1688,1362)
    polys=[(k,)+x[8*i:8*i+8] for i,k in enumerate(labels)]
    v=[conv(t,t) for t in polys]
    f=[sum(c*w[j] for c,w in zip((705,-571,-189,55),v)) for j in range(1,17)]
    for i,c in enumerate((405,25,91125),1):
        v[i][0]-=c
    def mix(r):
        return [Fraction(sum(c*v[i+1][j] for i,c in enumerate(r)),-22560)
                for j in range(17)]
    a,b,k=map(mix,((100,-120,20),(-728,648,80),(-18100,-6480,2020)))
    h=conv(a,b)
    h[:17]=[x-y for x,y in zip(h,k)]
    c=[609]
    for j in range(1,17):
        c.append((h[j]-sum(c[i]*c[j-i] for i in range(1,j)))/1218)
    d=conv(c,c)
    f += [h[j]-d[j] for j in range(17,33)]+[x[0]-1]
    return [q.numerator*pow(q.denominator,-1,M)%M for q in f]



from pathlib import Path
from runpy import run_path
w=run_path(str(Path(__file__).with_name("read15.py")))
P,M=11**13,11**14
rows=[
    ((6067649,2099130,711970,93012,32096), ((14,1),(15,5))),
    ((194317634,67153086,22909057,3003909,1042325), ((14,7),)),
    ((194478685,67153086,22909057,3003909,1042325), ()),
    ((194478685,67153086,22909057,3003909,429760087), ())
]
for v,expected in rows:
    _,x=w["raw"](w["a"],v,14)
    f=original(tuple(x),M)
    assert len(f)==33 and all(t%P==0 for t in f)
    assert tuple((i,t//P) for i,t in enumerate(f) if t)==expected
print("Independent original 33 rows: two positives and two exact negative controls")
