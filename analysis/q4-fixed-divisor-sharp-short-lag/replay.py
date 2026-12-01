from fractions import Fraction as F

p,a,g,r=13,5,6,2
i1,i2=5,8
assert i1*i1%p==i2*i2%p==p-1
assert r==(i2-i1)*a%p
def c(b,i):
    return -(g*a*a+4+i*g*a*b)*pow(b-i*a,-1,p)%p
phase=[]
for b in range(p):
    if (b-i1*a)%p==0: continue
    c0,c1=c(b,i1),c(b+r,i2)
    for bb,cc in ((b,c0),(b+r,c1)):
        e=(4+bb*cc)*pow(a,-1,p)%p
        assert (a*e-bb*cc-4)%p==0
        m=(g*g*(a*a+bb*bb)+cc*cc+e*e-48)*pow(4,-1,p)%p
        assert m*(m+24)%p==0
    phase.append(4*(c1-c0)%p)
assert phase==[4]*12
qualified=[]
for c0 in range(25):
    if (c0+4)%5: continue
    e=(c0+4)//5
    assert 5*e-c0==4
    m=(36*26+c0*c0+e*e-48)*pow(4,-1,5)%5
    if m*(m+24)%5==0: qualified.append(c0)
assert qualified==[1,16,21]
N,P=F(9,20),F(7,40)
assert N-P==F(11,40)
assert F(3,4)+F(1,5)+N-P==F(49,40)
outer=(F(1,2)+F(1,5))/2
assert -F(39,40)+outer+F(23,40)==-F(1,20)
assert -F(39,40)+outer+F(49,80)==-F(1,80)
print("native split double-pole phases, shared modulus 25, and all power budgets verified")
