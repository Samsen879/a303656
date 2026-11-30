from hashlib import sha256

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def val(a,x):
    out=0
    for y in reversed(a):
        out=out*x+y
    return out

def det(rows):
    a=[r[:] for r in rows]
    n=len(a)
    last=sign=1
    for k in range(n-1):
        r=next((i for i in range(k,n) if a[i][k]),None)
        if r is None:
            return 0
        if r!=k:
            a[k],a[r]=a[r],a[k]
            sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                a[i][j],r=divmod(
                    pivot*a[i][j]-a[i][k]*a[k][j],last)
                assert r==0
            a[i][k]=0
        last=pivot
    return sign*a[-1][-1]

def matrix(polys,k):
    return [[0]*i+f+[0]*(k-i) for f in polys for i in range(k+1)]

def auxiliary(U,V,W,Z):
    U,V,W,Z=[mul(f,f) for f in (U,V,W,Z)]
    return [U[i]+V[i]+(W[i-1]+Z[i-1] if 1<=i<=5 else 0)
            -(t*(W[i]+Z[i]) if i<=4 else 0) for i in range(7)]

def residual(P,Q,D,J):
    pp,qq,dd=[mul(f,f)+[0] for f in (P,Q,D)]
    return [pp[i]+qq[i]-t*dd[i]+(dd[i-1] if i else 0)-v
            for i,v in enumerate(mul(J,G))]

t=5**10
A=3**540-3**113+7986363
G=[A]+[0]*26+[1]
G[20]=-1
C,r=divmod(val(G,t),441*39929)
assert r==0 and C.bit_length()==832

P=[485,168,1007,102,646,960,462,15,817,524,511,621,343,542,218,681,156]
Q=[935,516,479,258,306,636,202,543,89,1002,153,411,995,522,924,300,997]
D=[308,608,781,300,452,484,888,992,792,684,40,976,113,72,80,877,316]
aux2=[[437,617,814,160],[65,483,786,956],[184,239,615],[692,921,124]]
assert det(matrix((P,Q),15))%8==4 and D[-1]%8==4 and Q[-1]%2
assert det(matrix((D,P,Q),7))%2
assert tuple(sum((z&1)<<i for i,z in enumerate(f))
             for f in (D,P,Q))==(36868,40325,73093)

P3=[0,2,0,1,2,1,2,2,1,2,0,2,1,1,0,0,1]
Q3=[2,2,1,1,1,1,1,0,2,0,2,2,1,1,2,2,0]
D3=[1,0,0,1]+[0]*10+[2,0,1]
aux3=[[0,2,0,1],[0,1,0,0],[0]*3,[0]*3]
assert D3[-1]%3==1 and val(D3,1)%3==2
assert det(matrix((D3,P3,Q3),7))%3

def divide_xminus1(f):
    q=[sum(f[i+1:])%3 for i in range(len(f)-1)]
    assert all((u-v)%3==0 for u,v in zip(f,mul(q,[-1,1])))
    return q

p,q=map(divide_xminus1,(P3,Q3))
assert p[-1]%3 and det(matrix((p,q),14))%3
assert t%27==22 and val(G,13)%27==0
assert sum(i*x*13**(i-1) for i,x in enumerate(G) if i)%3==1

M=3*2048
L=1+M*(1<<24)
base=[[0,0,0,1],[1,0,0,0],[0]*3,[0]*3]
def crt(a,b):
    return (a+2048*((b-a)*pow(2048,-1,3)%3))%M

aux=[]
for R,S,T in zip(aux2,aux3,base):
    aux.append([L*y+(crt(u,v)-y+M//2)%M-M//2
                for u,v,y in zip(R,S,T)])
J=auxiliary(*aux)

assert all(x%2048==0 for x in residual(P,Q,D,J))
assert all(x%3==0 for x in residual(P3,Q3,D3,J))
assert all(32*abs(x-L*L*y)<L*L
           for x,y in zip(J,[1,0,0,0,0,0,1]))
assert val(J,t)==sum(val(f,t)**2 for f in aux[:2])>0
digest=sha256(",".join(map(str,J)).encode()).hexdigest()
assert digest=="bb8cbda808165ae9ff6b9e850fba52507243b8d973f50e0e33b242e8e9625119"
print("L =",L)
print("J =",J)
print("J coefficient SHA-256:",digest)
assert 39929 == 100**2+173**2
