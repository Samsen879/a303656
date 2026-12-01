from itertools import product
from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

def mul(a,b,m):
    x,z=a
    y,w=b
    return (x*y+250*z*w)%m,(x*w+y*z)%m

def pell(n,m):
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g,m)
        g=mul(g,g,m)
        n//=2
    return a

def W(z):
    return 100*z**4+36*z*z+5

def read(t,m):
    return W(pell(E+S*t,m)[1])%m

r,p,q=5039,10079,161263
L=811*1621
A,B,C=(3043,9014),(305383,33850938),(3013,5656)
M=(229*r,r*p,p)
assert pell(S,r)!=(1,0) and pell(229*S,r*r)==(1,1404*r)
a0,a1=[pell(E+S*t,r*r) for t in A]
assert a0!=a1 and mul(a0,a1,r*r)==(1,0)

for prime,d,hits in [(p,r,[3043,3975]),(q,p,list(C))]:
    start=state=pell(E,prime)
    step=pell(S,prime)
    found=[]
    for t in range(d):
        if W(state[1])%prime==0:
            found.append(t)
        state=mul(state,step,prime)
        assert (state==start)==(t==d-1)
    assert found==hits
    x,z=pell(S*d,prime**2)
    assert x==1 and z%prime==0 and z!=0

for t in B:
    a=t%r
    assert read(t,p*p)==2760*p
    assert (read(a+r,p*p)-read(a,p*p))%(p*p)!=0
assert [t%p for t in B]==list(C)

def truth(rows,ms):
    return [s for s in product((0,1),repeat=3)
            if all((rows[i][s[i]]-rows[j][s[j]])%gcd(ms[i],ms[j])==0
                   for i,j in ((0,1),(0,2),(1,2)))]

assert truth((A,B,C),M)==[(0,0,0),(1,1,1)]
assert truth(((A[0],)*2,B,(C[1],)*2),M)==[]
assert (A[0]-B[0])%r==(B[1]-C[1])%p==0 and gcd(M[0],M[2])==1

X=(24457310,9699011)
assert all(read(t,p*p)==9473*p for t in X)
assert truth((A,X,C),M)==[(0,0,1),(1,1,0)]
for t,rows,lead,qlead in [
    (176683916979441981423023745,(A[0],B[0],C[0]),2760,73016),
    (27764278416237162637963998,(A[1],B[1],C[1]),2760,77696),
    (181414477044092081903259303,(A[0],X[0],C[1]),9473,77696),
]:
    assert t%L==43494 and tuple(t%m for m in M)==rows
    assert read(t,p*p)==lead*p and read(t,q**3)==qlead*q*q
from math import lcm
period=lcm(L,*M,p*q*q)
assert period==397622200587208609104453811
assert pell(S*period,r*r)==pell(S*period,p*p)==pell(S*period,q**3)==(1,0)
assert truth(((1,-1),(1,-1),(1126,-1126)),(9*25,9*49,25*49))==[]
for i,j in ((0,1),(0,2),(1,2)):
    rr=((1,-1),(1,-1),(1126,-1126))
    mm=(9*25,9*49,25*49)
    assert any((a-b)%gcd(mm[i],mm[j])==0 for a in rr[i] for b in rr[j])
print("PASS")
