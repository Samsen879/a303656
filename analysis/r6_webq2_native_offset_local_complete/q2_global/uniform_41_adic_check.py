"""Exact negative local certificate, universal in e and every original index.
No candidate is accepted from modular passage.
"""
p=41;N=p*p

def coeff(e):
    return [11*e*e+36*e-16,22*e+36,8011-17800*e-5500*e*e,-5500*e-8800,687500*e*e+2200000*e-1000000]
def value(cs,x):
    out=0
    for c in cs:out=out*x+c
    return out
c=coeff(4)
# Expand 17*(x-13)^2*(x-34)^2 exactly modulo41.
g=[1,-2*13,13*13];h=[1,-2*34,34*34]
prod=[0]*5
for i,a in enumerate(g):
    for j,b in enumerate(h):prod[i+j]+=17*a*b
assert [(a-b)%p for a,b in zip(c,prod)]==[0]*5
assert pow(17,(p-1)//2,p)==p-1
for r,constant in [(13,39),(34,38)]:
    assert value(c,r)%N==p*constant
    # df/de=(22e+36)x^4+22x^3+(-17800-11000e)x^2-5500x+(1375000e+2200000).
    ce=[22*4+36,22,-17800-11000*4,-5500,1375000*4+2200000]
    assert value(ce,r)%p==-5%p
    dx=[4*c[0],3*c[1],2*c[2],c[3]]
    assert value(dx,r)%p==0
# Quadratic dependence on e makes all omitted terms multiples of41^2.
assert 39*pow(5,-1,p)%p==16
assert 38*pow(5,-1,p)%p==24
assert 4+p*16==660 and 4+p*24==988
literal=145136801226917022041956472894336429954
assert literal%p!=4
print('PASS f_4 mod41 =17(x-13)^2(x-34)^2; 17 is a nonsquare.')
print('PASS node lift residues 41*(39-5k),41*(38-5k) for e=4+41k.')
print('PROVED: all integer e==4 mod41 except e==660 or988 mod1681 have C_e(Q_41)=empty.')
print('Actual negative control e=4; exact literal w1 is outside this exclusion.')

def discriminant(e):
    A,B,C,D,H=coeff(e)
    I=12*A*H-3*B*D+C*C
    J=72*A*C*H+9*B*C*D-27*A*D*D-27*B*B*H-2*C**3
    n=4*I**3-J*J
    assert n%27==0
    return n//27

def valuation(n,p):
    assert n
    v=0
    while n%p==0:n//=p;v+=1
    return v
assert valuation(discriminant(4),41)==2
for ev,xev,yev in [(660,13,14),(988,198,18)]:
    assert valuation(discriminant(ev),41)==3
    fx=value(coeff(ev),xev)
    assert fx%1681==0 and (fx//1681)%41==yev*yev%41
    assert yev%41!=0
print('PASS complete local criterion controls: e4 v_41(Delta)=2 negative; e660/e988 v=3 with explicit Hensel points.')

# Frozen physical corollary: exact residue mapping and count in a full period.
assert 10*37%41==1
assert 16*37%41==18 and 24*37%41==27
assert 9*17**2==2601<5000
for limit in range(82):
    explicit=sum(h%41 not in [18,27] for h in range(limit+1))
    closed=limit+1-(limit+23)//41-(limit+14)//41
    assert explicit==closed
# Modulo10, beta=(9,6) in Z[k]/(k^2=250); frozen n==2mod10.
a,b=1,0
for n in range(1,13):
    a,b=(9*a+250*6*b)%10,(6*a+9*b)%10
    if n==10:assert (a,b)==(1,0)
    if n%10==2:assert (a,b)==(1,8)
print('PASS growing physical exclusion: e=4+410h<=Z_n^2, h not18/27 mod41; exact count and budget.')
