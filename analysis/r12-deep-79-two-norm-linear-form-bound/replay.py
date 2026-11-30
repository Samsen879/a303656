R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p=79

def pell(n,m):
    def mul(a,b):
        y,z=a
        w,v=b
        return (y*w+250*z*v)%m,(y*v+z*w)%m
    a,b=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,b)
        b=mul(b,b)
        n//=2
    return a

def A(k,m):
    _,z=pell(2*(R+M*k),m)
    u=z*pow(3,-1,m)%m
    return (1+30*u*u)%m


from math import isqrt,log
C=((-18,-10),(-4,-11));P=((1,-2),(2,1))
h=5;q=79**h;k=5988788457229889800
c=C[0][0]*C[1][1]-C[0][1]*C[1][0]
r=sum(P[i][j]*C[i][j] for i in range(2) for j in range(2))
S=tuple(tuple(sum(P[k][i]*C[k][j]+C[k][i]*P[k][j] for k in range(2)) for j in range(2)) for i in range(2))
F=tuple(tuple(q*S[i][j]+sum(C[k][i]*C[k][j] for k in range(2)) for j in range(2)) for i in range(2))
delta=S[0][1]**2-S[0][0]*S[1][1];D=14200138487211466
Delta=F[0][1]**2-F[0][0]*F[1][1]
assert delta==936 and Delta==delta*q*q-2*c*r*q-c*c
assert Delta%D==0 and isqrt(Delta//D)**2==Delta//D
A79=A(k,79*q*q);assert A79%(q*q)==0 and A79//(q*q)
for p,x,y in ((3,0,1),(31,4,12),(79,0,39)):
    av=1 if p==3 else A79//(q*q) if p==79 else A(k,p)*pow(q*q,-1,p)%p
    a,b=F[0];d=F[1][1]
    assert (x*x+y*y-av)%p==0
    assert (a*x*x+2*b*x*y+d*y*y+4)%p==0
    assert 4*(x*(b*x+d*y)-y*(a*x+b*y))%p
assert 10**67/2>10**63*(1+log(200*10**67))
assert 10**106/2>10**102*(1+log(200*10**106))
assert R>10**110
print("native depth five, two-norm identity and both endpoint numerical bounds: PASS")
