from itertools import product

def cases():
    J,zeta=78013467072450,348075
    B,C=2**18981,2**21130
    assert 5**10000>C and 5**20000>8*B*B
    assert 2*(zeta-9999)-19999==656153>656150
    assert 2*(zeta-9999)>676150 and 2*(zeta+9999)<716150
    E=20186395111860173428050
    assert E-2*J-19999>656150
    # The leading block in M1 is present unless both constants vanish.
    # r=3 exactly when epsilon=1. Test both ends and all allowed cases,
    # with the exact inclusive envelopes for split residual valuations.
    highest=-10**30
    for j,k,r,shift in product((0,1),range(3),(0,1,3),(-9999,9999)):
        eps=int(r==3)
        G={0:0,1:J,3:2*J}[r]
        tau=zeta+j*J+shift
        for d0,a1,a2,b1,b2 in product((0,19999),(0,39999),(0,39999),(0,119999),(0,119999)):
            d=k*J+d0
            v=[d+eps*J+a for a in (a1,a2)]
            w=[2*tau+r*J+b for b in (b1,b2)]
            expected=(k<=2*j or k+eps<=r)
            assert all((n<m)==expected and n!=m for n,m in zip(v,w))
            bound=sum(min(n,m) for n,m in zip(v,w))-2*G-2*tau-d
            assert bound<-570000
            highest=max(highest,bound)
    print("exact corner valuations maximum envelope",highest)
    assert highest==19999-2*(zeta-9999)+2*39999==-576155

def norm(r):
    return sum(a*a for a in r)

def control():
    for x,u,v,y,z,w in product(range(-3,4),repeat=6):
        T=5*y-21*z
        a=x*x+y*y-u*u-z*z
        b=x*x+y*y-v*v-w*w
        f=(z*(a-T*T),z*(b-T*T))
        g,h=(f[0]+2*z*T*T,f[1]),(f[0],f[1]+2*z*T*T)
        assert (norm(g)-norm(f),norm(h)-norm(f))==((2*z*T)**2*a,(2*z*T)**2*b)
    x,u,v,y,z,w=9,1,1,25,5,25
    T=5*y-21*z
    a,b=706-26,706-626
    coords=((a//(2*T)-T//2,b//(2*T)-T//2),(a//(2*T)+T//2,b//(2*T)-T//2),(a//(2*T)-T//2,b//(2*T)+T//2))
    assert T==20 and coords==((7,-8),(27,-8),(7,12))
    assert [label+norm(xy) for label,xy in zip((706,26,626),coords)]==[819]*3
    E,U,W=20186395111860173428050,696150,156026934144900
    K=E-U*(127*103*131*151+1)//2
    assert E//2+1>U//2
    assert (pow(3,E,3125)-pow(3,K+U,3125))%3125==625
    assert (pow(3,E,5)-pow(3,K,5))%5!=0
    print("degree-six grid",7**6,"t=5 point",819,"native valuation",-U)

if __name__=="__main__":
    cases()
    control()
