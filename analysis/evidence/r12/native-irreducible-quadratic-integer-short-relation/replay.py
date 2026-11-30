def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def matmul(a,b):
    return [[dot(r,c) for c in zip(*b)] for r in a]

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
                for x in (b,T):
                    x[k]=[a-z*c for a,c in zip(x[k],x[j])]
        n=dot(b[0],b[0])
        if k==1:
            ok=4*dot(b[1],b[1])>=3*n
        else:
            ok=(4*(n*dot(b[2],b[2])-dot(b[0],b[2])**2)
                >= 3*(n*dot(b[1],b[1])-dot(b[0],b[1])**2))
        if ok:
            k+=1
        else:
            for x in (b,T):
                x[k],x[k-1]=x[k-1],x[k]
            k=max(1,k-1)
    return T

def basis(q1,q2,depth):
    A=[[int(i==j) for j in range(3)] for i in range(3)]
    rem=5**depth
    r=[1,q1,q2]
    for s in range(0,depth,48):
        p=5**min(48,depth-s)
        rem//=p
        i=next(i for i in range(3) if r[i]%5)
        inv=pow(r[i],-1,p)
        for j in range(3):
            if j!=i:
                k=(r[j]*inv+p//2)%p-p//2
                A[j]=[a-k*b for a,b in zip(A[j],A[i])]
                r[j]=((r[j]-k*r[i])//p)%rem
        A[i]=[p*x for x in A[i]]
        r[i]%=rem
        # 截取高位只用于选择换基。最终证书使用完整整数。
        cut=max(0,max(abs(x).bit_length() for row in A for x in row)-512)
        T=transform([[x>>cut for x in row] for row in A])
        A=matmul(T,A)
        r=[dot(t,r)%rem for t in T]
    return A

def det(A):
    (a,b,c),(d,e,f),(g,h,i)=A
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
depth=150000
assert depth<C//2
M=5**depth
h=[(pow(3,a,M)+pow(5,b,M))%M
   for a,b in ((C,C),(K+U,U),(K,U+W))]
q1,q2=(h[0]-h[1])%M,(h[0]-h[2])%M
A=basis(q1,q2,depth)
assert abs(det(A))==M
assert all((a+b*q1+c*q2)%M==0 for a,b,c in A)

n=dot(A[0],A[0])
d=n*dot(A[1],A[1])-dot(A[0],A[1])**2
limit=3*2**(2*(6*18000+7))
assert n>limit and d>limit*n and M*M>limit*d
bounds=(n.bit_length()-1,(d//n).bit_length()-1,
        (M*M//d).bit_length()-1)
assert bounds==(232190,232194,232193)

# 独立普通整数正控，R=625+(X0-3)^2+(X1-1)^2。
labels=[3**a+5**b for a,b in ((2,2),(0,2),(0,0))]
Y,c,R=5,25,625
out=[]
for t,d in ((0,0),(10,8),(20,16)):
    x=R-t*Y**3
    y=Y*R+(-100+t)*Y**2+d*Y**3
    den=c*Y**2
    assert x%den==y%den==0
    out.append((x//den,y//den))
assert [h+x*x+y*y for h,(x,y) in zip(labels,out)]==[36]*3
assert labels[0]<36<=2*labels[0]
print("PASS",bounds,labels,36,out)
