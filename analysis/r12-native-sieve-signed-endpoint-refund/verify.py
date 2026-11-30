from collections import Counter
from fractions import Fraction as F

p,q = 7,11
P = p*p*q*q

def orbit(a,b,m):
    row=[a%m]
    v=row[0]*b%m
    while v!=row[0]:
        row.append(v)
        v=v*b%m
    return row

R,S=orbit(27,9,P),orbit(5,25,P)
C=Counter((x+y)%P for x in R for y in S)
den=(len(R)*len(S))**2

def rho(p,i):
    return (F(2*(p-1),p*p),F(1,p),F(p-1,p*p))[i]

tab={}
for i in range(3):
    for j in range(3):
        rp,rq=rho(p,i),rho(q,j)
        G=1+rp/(1-rp)+rq/(1-rq)
        x,y=1/(G*(1-rp)),1/(G*(1-rq))
        d=1-x-y
        tab[i,j]=(1/G,(d*d,2*d*x+x*x,2*d*y+y*y,2*x*y))

def counts(n=None,mask=0):
    T=[[0]*4 for _ in range(4)]
    for i in range(3):
        for j in range(3):
            H=Counter()
            for s,c in C.items():
                if mask&1 and (n-s)%p==0 and (n-s)%(p*p)!=0:
                    continue
                if mask&2 and (n-s)%q==0 and (n-s)%(q*q)!=0:
                    continue
                H[s%(p**i*q**j)]+=c
            T[i][j]=sum(c*c for c in H.values())
    return [[T[i][j]-T[i+1][j]-T[i][j+1]+T[i+1][j+1]
             for j in range(3)] for i in range(3)]

base=counts()
mean=sum(F(base[i][j],den)*tab[i,j][0]
         for i in range(3) for j in range(3))

def exact(n):
    T=[base]+[counts(n,mask) for mask in (1,2,3)]
    return sum(F(T[k][i][j],den)*tab[i,j][1][k]
               for i in range(3) for j in range(3) for k in range(4))

def E(k):
    return (exact(4+432*k)+exact(220+432*k))/2-mean

r1,r2=E(1),E(2)+E(3)
assert -F(985512,10**7)<r1<-F(985510,10**7)
assert F(203722,10**7)<r2<F(203724,10**7)
print("periods and histogram support",len(R),len(S),len(C))
print("signed limits, floors at 10^8",r1*10**8//1,r2*10**8//1)

for r in (1,2):
    X=432*(P+r)
    rows=[(3**c+5**d,c,d) for c in range(3,45,2)
          for d in range(1,45,2) if 3**c+5**d<=2*X]
    main=delta=F(0)
    pairs=0
    for s,c,d in rows:
        for t,C0,D in rows:
            if s==t or c==C0 or d==D or s%16!=t%16:
                continue
            h=t-s
            i=2 if h%(p*p)==0 else int(h%p==0)
            j=2 if h%(q*q)==0 else int(h%q==0)
            mu=tab[i,j][0]
            a=4 if s%16==0 else 220
            for k in range(r,2*r):
                n=a+432*k
                bp=any((n-z)%p==0 and (n-z)%(p*p)!=0 for z in (s,t))
                bq=any((n-z)%q==0 and (n-z)%(q*q)!=0 for z in (s,t))
                w=1-int(bp)*mu/(1-rho(p,i))-int(bq)*mu/(1-rho(q,j))
                delta+=w*w-mu
            main+=(P+r)*mu
            pairs+=1
    print(r,X,pairs,main//1,(main+delta)//1,delta*10**6//1)
