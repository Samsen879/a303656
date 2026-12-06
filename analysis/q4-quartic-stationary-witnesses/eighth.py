# eighth.py — verify the primitive-eighth packets in the four original reflections
from itertools import product
from math import comb, prod

p = 1009
A = (0,1,681,545,869,391,607,689,126,884,900,981,991,686,169,759,557,911)
G = {(u+439*v)%p:(u,v) for u,v in product(range(-4,5,2),repeat=2)}
assert len(G)==25 and 439**2%p==2 and pow(11,504,p)==p-1
S = {
 1: [(0,743,230,761),(1,880,108,294),(2,135,311,446),
     (3,127,262,152),(4,131,304,131),(12,264,459,544),
     (13,882,158,367),(15,135,157,48),(17,258,30,453)],
-1: [(0,266,93,277),(1,878,202,662),(2,880,446,698),
     (3,876,220,351),(13,880,445,593),(15,878,24,695),(17,743,56,442)]}
R = [(5,1,0),(6,361,95),(7,283,142),(8,10,994),(9,21,84),
     (10,74,344),(11,407,638),(14,456,391),(16,396,171)]
N = {1:[260,1007,260,882,258,131,743,264,876],
    -1:[747,135,878,747,127,876,2,266,745]}
metadata = {1:((529,946),(69,833),(593,309),(431,820),684),
           -1:((480,63),(876,597),(913,552),(893,357),910)}

def sm(n,x): return n*x[0]%p,n*x[1]%p
def norm(x): return (x[0]**2-11*x[1]**2)%p
def mul(x,y):
    a,b=x
    c,d=y
    return (a*c+11*b*d)%p,(a*d+b*c)%p
def inv(x): return sm(pow(norm(x),-1,p),(x[0],-x[1]))
def total(xs): return tuple(sum(v)%p for v in zip(*xs))

out=[]
for d in (1,11):
    for sign,(nu,hs,hn,rho,norm0) in metadata.items():
        w=sign*16*303*d%p
        beta=303*pow(w,-1,p)%p
        assert pow(norm(nu),504,p)==p-1
        labels,curv={},[]
        nonsplit=[(i,g,a,b) for (i,a,b),g in zip(R,N[sign])]
        for data,scale,target in ((S[sign],(1,0),(p-1,0)),
                                  (nonsplit,nu,(0,0))):
            value,slope,hess=[],[],[]
            for i,g,a,b in data:
                r,X=(a,b),(d*(1+A[i])%p,d)
                assert mul(scale,mul(r,r))==sm(beta,X) and g in G and g
                assert i not in labels
                labels[i]=g
                value.append(sm(g,r))
                slope.append(mul(value[-1],inv(X)))
                hess.append(mul(slope[-1],inv(X)))
            assert sm(2,total(value))==target and total(slope)==(0,0)
            curv.append(total(hess))
        factor=pow(d,-2,p)
        assert curv==[sm(factor,hs),sm(factor,hn)]
        T=total([mul(curv[0],curv[0]),sm(-1,mul(nu,mul(curv[1],curv[1])))])
        assert T==sm(factor*factor,rho) and norm(rho)==norm0
        assert pow(norm(T),504,p)==p-1
        M=prod(comb(4,(4+u)//2)*comb(4,(4+v)//2)
               for u,v in (G[labels.get(i,0)] for i in range(18)))
        out.append((w,len(labels),norm0,M))
assert out==[(812,18,684,927712935936),(197,16,910,64925062108545024),
             (860,18,684,927712935936),(149,16,910,64925062108545024)]
print(out)
