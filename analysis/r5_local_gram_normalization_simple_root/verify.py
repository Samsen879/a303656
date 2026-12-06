from itertools import product
import rank8_poly as f

p=11
di=lambda x,a:f.scale(x,pow(a,-1,p))
sub=lambda x,y:f.add(x,y,-1)
sq=lambda x:f.mul(x,x)
size=lambda x:len(x)-1
r=(705,-571,-189,55)
K0=(1740,1722,1688,1362)
a=(1,5,25,125)
b=(9,81,1,729)
adj=((100,-120,20),(-728,648,80),(-18100,-6480,2020))

def divisors(h,c0):
    fac=f.factor(h)
    for ex in product(*(range(e+1) for _,e in fac)):
        d=[1]
        for (q,_),e in zip(fac,ex):
            for _ in range(e):d=f.mul(d,q)
        yield f.scale(d,c0*pow(d[0],-1,p))

cases=0
hit=[]
const=[c%p for c in K0]
for tail in product(range(p),repeat=2):
    if tail!=min(tuple(z*t**(i+1)%p for i,z in enumerate(tail)) for t in range(1,p)):
        continue
    w=f.trim([7,*tail])
    prod_uv=sub([2],sq(w))
    for u in divisors(prod_uv,9):
        v=f.div(prod_uv,u)
        if max(size(u),size(v))>2:continue
        S=di(f.add(u,v),2)
        y0,y1,y2=di(f.add(S,w),2),di(sub(S,w),2),di(sub(v,u),4)
        cases+=1
        for q in product(range(p),repeat=3):
            y3=f.trim([const[3],*q])
            y=(y0,y1,y2,y3)
            H=[sq(z) for z in y]
            lhs=[]
            for c,h in zip(r,H):lhs=f.add(lhs,f.scale(h,c))
            if size(lhs)>0:continue
            T=[sub(H[i],[a[i]*b[i]]) for i in range(1,4)]
            ABK=[]
            for row in adj:
                item=[]
                for c,h in zip(row,T):item=f.add(item,f.scale(h,c))
                ABK.append(di(item,-22560))
            A,B,K=ABK
            c2=sub(f.mul(A,B),K)
            lead=609%p
            C=[lead]
            for j in range(1,7):
                z=(c2[j] if j<len(c2) else 0)-sum(C[x]*C[j-x] for x in range(1,j))
                C.append(z*pow(2*lead,-1,p)%p)
            if sq(f.trim(C))!=c2:continue
            hit.append(y)
assert cases==15 and hit==[tuple([k] for k in const)],(cases,hit)

tails = [
    (1,4483,2658,13896,12771,3025),
    (1608,2420,9716,10783,4906,5687),
    (13956,11561,5374,6443,13244,14278),
    (851,2778,1,863,561,242),
]
assert all(row[4]%p == row[5]%(p*p) == 0 for row in tails)
q = [(r[3]%p,r[4]//p%p,r[5]//(p*p)%p) for r in tails]
G = [0]*5
for c,row in zip((-5,6,-1),q[1:]):
    for i,u in enumerate(row):
        for j,v in enumerate(row):
            G[i+j] += c*u*v
G = [x*pow(1128,-1,p)%p for x in G]
assert G == [1,9,3,5,10]
for x in (2,5):
    assert sum(c*x**j for j,c in enumerate(G))%p == 0
    assert sum(j*c*x**(j-1) for j,c in enumerate(G) if j)%p != 0
for i,j in enumerate((1,0,0,2)):
    value=-(a[i]-a[j])*(b[i]-b[j])%p
    assert value in {x*x%p for x in range(1,p)}
print('PASS: 15 finite tuples, only constant completion; cross constants; IV simple-root profile')
