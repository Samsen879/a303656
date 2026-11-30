from fractions import Fraction as F

C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*(127*103*131*151+1)//2
depth, shift, B = 60000,41000,18981
p = 5**depth
s1 = (pow(3,C,p)-pow(3,K+U,p)) % p
s2 = (pow(3,C,p)-pow(3,K,p)) % p
g = [s1*s1%p,s1*s2%p,s2*s2%p]
assert g[2]%5
assert 2*B+2 < shift and depth < U//2 < C//2

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def reduce(A,S):
    base=max(0,max(abs(x).bit_length() for row in A for x in row)-48)
    k=1
    while k<3:
        O,D,M=[],[],[]
        for row in A:
            x=[float(z>>base) for z in row]
            mu=[dot(x,y)/d for y,d in zip(O,D)]
            v=[z-sum(a*y[j] for a,y in zip(mu,O)) for j,z in enumerate(x)]
            O.append(v)
            D.append(dot(v,v))
            M.append(mu)
        assert min(D)>0
        for j in range(k-1,-1,-1):
            t=round(M[k][j])
            if t:
                A[k]=[x-t*y for x,y in zip(A[k],A[j])]
                S[k]-=t*S[j]
                M[k][j]-=t
                for i in range(j):
                    M[k][i]-=t*M[j][i]
        if D[k]>=(0.75-M[k][k-1]**2)*D[k-1]:
            k+=1
        else:
            A[k],A[k-1]=A[k-1],A[k]
            S[k],S[k-1]=S[k-1],S[k]
            k=max(1,k-1)

A=[[int(i==j) for j in range(3)] for i in range(3)]
S=g[:]
for d in range(0,depth,8):
    m=5**min(8,depth-d)
    k=next(i for i in range(3) if S[i]%5)
    inv=pow(S[k],-1,m)
    for j in range(3):
        if j!=k:
            t=(S[j]%m)*inv%m
            A[j]=[x-t*y for x,y in zip(A[j],A[k])]
            S[j],rem=divmod(S[j]-t*S[k],m)
            assert rem==0
    A[k]=[m*x for x in A[k]]
    reduce(A,S)

assert all(dot(row,g)%p==0 for row in A)
x,y,z=A
det=dot(x,[y[1]*z[2]-y[2]*z[1],
           y[2]*z[0]-y[0]*z[2],
           y[0]*z[1]-y[1]*z[0]])
assert abs(det)==p
M=[[F(x>>shift) for x in row]+[F(i==j) for j in range(3)]
   for i,row in enumerate(zip(*A))]
for k in range(3):
    j=next(j for j in range(k,3) if M[j][k])
    M[k],M[j]=M[j],M[k]
    M[k]=[x/M[k][k] for x in M[k]]
    for j in range(3):
        if j!=k:
            M[j]=[x-M[j][k]*y for x,y in zip(M[j],M[k])]
bound=max(sum(map(abs,row[3:])) for row in M)
assert bound < F(1,2**1000)
assert bound/(1-3*bound)<1
print("PASS pencil",depth,shift,
      [max(abs(x).bit_length() for x in row) for row in A])

c=40
u,v=(100,0),(-75,25)
D=((33,9),(41,33),(33,41))
for i in (1,2):
    w=[x-y for x,y in zip(D[i],D[0])]
    assert (2*dot(u,w),2*dot(v,w))==((c*c,0) if i==1 else (0,c*c))
    assert dot(D[i],D[i])-dot(D[0],D[0])==c*c

def check(Y):
    labels=(1+Y**2,3**2+1,1+1)
    q1,q2=(labels[0]-h-Y**2 for h in labels[1:])
    lead=[q1*x+q2*y for x,y in zip(u,v)]
    coords=[tuple(F(x+Y*Y*y,c*Y) for x,y in zip(lead,w)) for w in D]
    ns=[h+dot(w,w) for h,w in zip(labels,coords)]
    assert ns[0]==ns[1]==ns[2] and labels[0]<ns[0]<=2*labels[0]
    return coords,ns[0]

coords,n=check(5)
assert coords==[(0,1),(1,4),(0,5)] and n==27
assert check(25)[1]==F(5247,5)
print("PASS small",n,check(25)[1])
