from math import gcd, lcm

def det(a,b,k,l):
    return a*a+(l-2*b)*a-b*k

def resultant(b,k,l,D,E):
    j,c = l-2*b,-b*k
    p2 = 5*b-2*l
    A = D//2+b*(4*k+2*l)-2*b*b-j*p2-2*(j*j-c)
    B = l*(D//2)-b*E+b*(k*k+l*l)-2*l*b*b-c*p2-2*j*c
    return B*B-j*A*B+c*A*A

def nums(a,b,k,l,D,E):
    d,f = 2*a+k,a+l
    x,y = D//4-a*a-b*b,E-d*d-f*f
    return 2*f*x-b*y,a*y-2*d*x

def batch(seq,b,k,l,oracle,width,mod=1,accept=lambda a,x,y: True):
    def tree(xs):
        if len(xs)==1:
            a=xs[0]
            j=abs(det(a,b,k,l))
            assert j
            return j,j,a,None
        t=len(xs)//2
        x,y=tree(xs[:t]),tree(xs[t:])
        return lcm(x[0],y[0]),min(x[1],y[1]),x,y

    hit,good=[],[]
    calls,cut=0,0
    for i in range(0,len(seq),width):
        root=tree(seq[i:i+width])
        D,E=oracle(8*root[0]*mod)
        calls+=1
        R=resultant(b,k,l,D,E)

        def walk(node,g):
            nonlocal cut
            L,lower,x,y=node
            g=gcd(g,L)
            if g<lower:
                cut+=1
            elif y is not None:
                walk(x,g)
                walk(y,g)
            else:
                a=x
                hit.append(a)
                d=2*det(a,b,k,l)
                u,v=nums(a,b,k,l,D,E)
                if u%d==v%d==0 and accept(a,u//d%mod,v//d%mod):
                    good.append(a)

        walk(root,R)
    return hit,good,(calls,len(hit),cut)

# 实际 3、5 标签，正控和结果式假阳性。
H,h1,h2=[3**a+5**b for a,b in ((4,3),(0,0),(2,1))]
D,E=H-h1,H-h2
r=batch(list(range(-2000,0)),3,0,4,lambda m:(D%m,E%m),64)
assert r==([-16,-6,-4,-2,-1],[-4],(32,5,45))
assert resultant(3,0,4,D,E)==-6912
assert nums(-6,3,0,4,D,E)==(-156,-120)
assert tuple(k+u*u+v*v for k,(u,v) in
             zip((H,h1,h2),((-8,-2),(-16,4),(-16,-2))))==(274,)*3
assert H<274<=2*H

# 字面原生模幂。
Q=103*131*151
G=72*(127*Q)**2
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*Q+1)//2
def diff(q):
    n=G*q
    h=[(pow(3,a,n)+pow(5,b,n))%n for a,b in
       ((C,C),(K+U,U),(K,U+W))]
    out=[divmod((h[0]-x)%n,G) for x in h[1:]]
    assert all(rem==0 for _,rem in out)
    return tuple(v for v,_ in out)

# 原等差类。用固定小常数重建，避免复制两个长整数。
M=675000972338472822528
x,b=17033587109147580385,35119925101210372724
e1=22011063480136113706765611197317432801834076122012846586861954
e2=12514445729758936004646695162436238884886720526872349541717886
k,l=e1-b,e2+2*b
S=lcm(23*M,b,e1*e1+e2*e2)
h=abs(k-2*l)
while gcd(h,S)>1:
    h//=gcd(h,S)
a0=x%S+S*((1-l-x)*pow(S,-1,h)%h)
S*=h

assert (a0%41,S%41)==(2,37)
assert resultant(b,k,l,*diff(4*41))%41==7
assert [t for t in range(41) if det(a0+S*t,b,k,l)%41==0]==[6,9]
assert S<2**1200 and C>100000

# 有界的字面原生算法核对。这里不声称这些 16 个 a 在普通窗。
xs=[a0+S*t for t in range(16)]
native=batch(xs,b,k,l,diff,8)
direct=[a for a in xs if
        resultant(b,k,l,*diff(4*det(a,b,k,l)))%det(a,b,k,l)==0]
assert native==(direct,[],(2,0,2)) and direct==[]
print("PASS",r,native)
