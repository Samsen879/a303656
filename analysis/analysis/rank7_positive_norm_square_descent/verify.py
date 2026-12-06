from math import gcd,isqrt

def add(u,v,t=1):
    return tuple(x+t*y for x,y in zip(u,v))

def mul(t,u):
    return tuple(t*x for x in u)

def val(F,u):
    A,R,B=F
    x,y=u
    return A*x*x+2*R*x*y+B*y*y

def reduce(C,F,u,v):
    A,R,B=F
    n=0
    while True:
        t=(2*R+A)//(2*A)
        R,B=R-t*A,B-2*t*R+t*t*A
        v=add(v,u,-t)
        n+=1
        if B>=A:
            assert A*B-R*R==C and 2*abs(R)<=A
            return (A,R,B),u,v,n
        A,R,B=B,-R,A
        u,v=v,mul(-1,u)

def twists(C,F,u,v,p):
    A,R,B=F
    good=[]
    for side,j in [(0,j) for j in range(p)]+[(1,0)]:
        x=(j,1) if side==0 else (1,j)
        q=val(F,x)
        if q%p:
            continue
        deriv=2*(A*j+R) if side==0 else 2*R
        t=(j-p*(q//p)*pow(deriv,-1,p))%(p*p)
        if side==0:
            k,r=divmod(val(F,(t,1)),p*p)
            assert r==0
            G=(p*p*A,A*t+R,k)
            s,w=mul(p*p,u),add(v,u,t)
        else:
            k,r=divmod(val(F,(1,t)),p*p)
            assert r==0
            G=(k,R+B*t,p*p*B)
            s,w=add(u,v,t),mul(p*p,v)
        g,s,w,_=reduce(C,G,s,w)
        good.append((side,t,g,s,w))
    assert len(good)==2
    return good

def tree(C,c,primes):
    N=C-c*c
    i=pow(2,(N-1)//4,N)
    assert (i*i+1)%N==0
    r=c*i%N
    b,rem=divmod(r*r+C,N)
    assert rem==0
    F0=(N,r,b)
    F,u,v,steps=reduce(C,F0,(1,0),(0,1))
    states=[(F,u,v,1,())]
    counts=[]
    for p in primes:
        assert gcd(2*C,p)==1 and pow(-C%p,(p-1)//2,p)==1
        new=[]
        for f,u,v,d,path in states:
            for side,t,g,s,w in twists(C,f,u,v,p):
                new.append((g,s,w,d*p,path+((p,side,t),)))
        states+=new
        counts.append(len(states))
    for f,u,v,d,path in states:
        assert u[0]*v[1]-u[1]*v[0]==d*d
        assert val(F0,u)==d*d*f[0]
        assert val(F0,v)==d*d*f[2]
        assert val(F0,add(u,v))==d*d*(f[0]+2*f[1]+f[2])
    return F0,F,steps,counts,states

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
assert rem==0 and C.bit_length()==832
P=(3,5,13,79,179)
assert all(p%j for p in P for j in range(2,isqrt(p)+1))
F0,F,steps,counts,states=tree(C,c,P)
assert steps==85 and F[0].bit_length()==416
assert F[0]%(5*13*179)==0 and c%(3*79)==0
assert counts==[3,9,27,81,243] and len({f for f,*_ in states})==243
G,u,v,d,path=min(states,key=lambda row:row[0][0])
A=2979395468255876492938319729942123538165555581191383323552796474776609497248937816923729318437274019728906724390161967202410
assert G[0]==A and A.bit_length()==411 and d==34905
assert path==((3,0,7),(5,0,15),(13,0,13),(179,0,12811))
assert all(gcd(C,x)==1 for f,*_ in states for x in f)
assert all(isqrt(f[0])**2!=f[0] for f,*_ in states)
X=N*u[0]+F0[1]*u[1]
Y=u[1]
assert X*X+C*Y*Y==N*d*d*A
print("literal",steps,counts,F[0].bit_length(),A.bit_length(),d,path)

for M,c0,ps,expected in [(41,6,(3,),1),(161,2,(5,),None)]:
    H0,H,steps,counts,S=tree(M,c0,ps)
    best=min(f[0] for f,*_ in S)
    if expected is not None:
        assert best==expected and (2*2+M)==(M-c0*c0)*3*3
    else:
        assert best>1 and M%7==0 and M%49!=0
print("strict positive and negative controls passed")
