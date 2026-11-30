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


from math import log
assert R>10**110
q=79;k=47
C=((-7,5),(6,7))
P=((1,-2),(2,1))
F=tuple(tuple(sum((q*P[h][i]+C[h][i])*(q*P[h][j]+C[h][j])-q*q*P[h][i]*P[h][j] for h in range(2)) for j in range(2)) for i in range(2))
assert F==((875,3088),(3088,-400))
a,b=F[0];c=F[1][1]
T=a+c;D=b*b-a*c
assert D==11*(12*79)**2 and (13**2-11)%79==0
assert A(k,q**3)==8*q**2
for p,x,y in ((3,0,1),(31,14,24),(79,7,65)):
    if p==3:
        av=1
    elif p==79:
        av=A(k,p**3)//(q*q)
    else:
        av=A(k,p)*pow(q*q,-1,p)%p
    assert (x*x+y*y-av)%p==0
    assert (a*x*x+2*b*x*y+c*y*y+4)%p==0
    assert (4*(x*(b*x+c*y)-y*(a*x+b*y)))%p
for x,y in ((1,0),(0,1),(2,4),(7,14)):
    V=a*x*x+2*b*x*y+c*y*y
    norm=x*x+y*y
    assert (x*(b*x+c*y)-y*(a*x+b*y))**2==D*norm**2+T*V*norm-V*V
constant=1.4*30**6*3**4.5*16*(1+log(4))
assert constant*10**75<10**89
assert 10**93/2>10**89*(1+log(200*10**93))
print("arithmetic identities, three native joint roots, and numerical comparison: PASS")
