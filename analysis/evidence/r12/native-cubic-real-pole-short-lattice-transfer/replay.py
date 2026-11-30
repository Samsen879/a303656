from math import comb

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def transform(b):
    T=[[int(i==j) for j in range(3)] for i in range(3)]
    k=1
    while k<3:
        for j in range(k-1,-1,-1):
            n=dot(b[0],b[0])
            if j==0:
                p,q=dot(b[k],b[0]),n
            else:
                d=dot(b[0],b[1])
                p=dot(b[k],b[1])*n-dot(b[k],b[0])*d
                q=n*dot(b[1],b[1])-d*d
            assert q>0
            z=(2*p+q)//(2*q)
            if z:
                for A in (b,T):
                    A[k]=[a-z*c for a,c in zip(A[k],A[j])]
        n=dot(b[0],b[0])
        if k==1:
            ok=4*dot(b[1],b[1])>=3*n
        else:
            ok=(4*(n*dot(b[2],b[2])-dot(b[0],b[2])**2)
                >=3*(n*dot(b[1],b[1])-dot(b[0],b[1])**2))
        if ok:
            k+=1
        else:
            for A in (b,T):
                A[k],A[k-1]=A[k-1],A[k]
            k=max(1,k-1)
    return T

B=18000
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
assert max(K+U,U+W)<=C-8
assert 8*comb(9,6)**2<2**16 and 2*B+26<38000
assert 12*2*4<2**7

depth=150000
assert depth<=U//2 and depth<=(U+W)//2 and depth<C//2
M=5**depth
h=[(pow(3,a,M)+pow(5,b,M))%M
   for a,b in ((C,C),(K+U,U),(K,U+W))]
q1,q2=(h[0]-h[1])%M,(h[0]-h[2])%M

A=[[int(i==j) for j in range(3)] for i in range(3)]
r=[1,q1,q2]
rem=M
for s in range(0,depth,48):
    p=5**min(48,depth-s)
    rem//=p
    i=next(i for i in range(3) if r[i]%5)
    inv=pow(r[i],-1,p)
    for j in range(3):
        if i!=j:
            t=(r[j]*inv+p//2)%p-p//2
            A[j]=[a-t*b for a,b in zip(A[j],A[i])]
            r[j]=((r[j]-t*r[i])//p)%rem
    A[i]=[p*x for x in A[i]]
    r[i]%=rem
    cut=max(0,max(abs(x).bit_length() for row in A for x in row)-512)
    T=transform([[x>>cut for x in row] for row in A])
    A=[[dot(t,col) for col in zip(*A)] for t in T]
    r=[dot(t,r)%rem for t in T]

(a,b,c),(d,e,f),(g,h,i)=A
assert abs(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))==M
assert all((a+b*q1+c*q2)%M==0 for a,b,c in A)
n=dot(A[0],A[0])
d=n*dot(A[1],A[1])-dot(A[0],A[1])**2
limit=3*2**(2*(6*B+7))
assert n>limit and d>limit*n and M*M>limit*d
bits=(n.bit_length()-1,(d//n).bit_length()-1,
      (M*M//d).bit_length()-1)
assert bits==(232190,232194,232193)

# 独立实际整数正控：F_i=R^3+iYV+i*d_iY^3，分母 5Y²。
labels=[3**a+5**b for a,b in ((10,2),(2,6),(6,4))]
Y,R,V=5,3**5-238,3025+(3-3)**2
coords=[]
for t in (0,120,-390):
    x,y=R**3,Y*V+t*Y**3
    den=5*Y**2
    assert x%den==y%den==0
    coords.append((x//den,y//den))
assert labels[0]<73716<=2*labels[0]
assert [h+x*x+y*y for h,(x,y) in zip(labels,coords)]==[73716]*3
print("PASS",bits,labels,73716,coords)
