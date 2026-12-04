from fractions import Fraction as F
from math import gcd, isqrt

M=216*13**2
X=6*10**16
rows=((3139345,4489993,15007762084537,1024,8923000859254),
      (3540889,6461209,27142558326001,1377,48856158856734))
for c,q,p,h,D in rows:
    Q=2*p
    assert c*c+q*q==Q and c%M==q%M==1 and gcd(c,q)==1 and q<2*c and 4*c<3*q
    assert p%2 and all(p%i for i in range(3,isqrt(p)+1,2))
    assert (-24*q*pow(c,-1,Q))%Q==D
    for phase,a0,b0 in ((73,223,199),(181,61,37)):
        assert (a0*q-b0*c-24)%M==0
        seeded=(a0-q)**2+(b0+c)**2
        assert seeded%(4*216)==4*phase and seeded%13==0 and seeded%169!=0
    residue_b=(-24*pow(c,-1,q))%q
    residue_a=(24+residue_b*c)//q
    for k,phase in ((-72,73),(-82,181)) if c==3139345 else ((-52,73),(-62,181)):
        a,b=residue_a+k*c,residue_b+k*q
        fourm=(a-q)**2+(b+c)**2
        assert a*q-b*c==24 and fourm%(4*216)==4*phase and 4*X<=3*fourm<12*X

Q,Q2=(2*t[2] for t in rows)
h,h2=(t[3] for t in rows)
A=F(h*h*(Q2*Q2+576)-h2*h2*(Q*Q+576),h*h*Q2-h2*h2*Q)
Z=(A-48)/4
assert X/2<Z<3*X/4
cQ=Q+F(576,Q); cQ2=Q2+F(576,Q2)
W=A-cQ; W2=A-cQ2
assert W>W2>0 and F(h*h,Q)/W==F(h2*h2,Q2)/W2
assert F(h*h,Q)/W**3 < F(h2*h2,Q2)/W2**3

def arc_clear(lo,hi,rad=F(1,32)):
    # Distance from every zero of cos(2*pi*x), including wrap.
    for n in range(lo//1-1,hi//1+2):
        for z in (n+F(1,4),n+F(3,4)):
            if not (hi<z-rad or lo>z+rad):return False
    return True

# At the crossing the radial phase difference is h*(cQ2-cQ)/sqrt(Q*W)
scale=10**12; u=Q*W*scale**2; root=isqrt(u.numerator//u.denominator)
lo=F(h*scale,root+1)*(cQ2-cQ)
hi=F(h*scale,root)*(cQ2-cQ)
good=[]
for d in (1,2,4,8):
    vals=[F(d*t[3]*t[4],2*t[2]) for t in rows]
    if all(arc_clear(v,v) for v in vals) and arc_clear(d*lo+F(1,8),d*hi+F(1,8)):good.append(d)
assert good==[1,2,4,8]
B=F(2,5); f=B-F(1,6); coeff=f+B-F(1,2)
assert f<F(1,4) and f+2*B-1==F(1,30) and coeff==F(2,15)
assert 6*B-1-coeff/2==F(4,3)
print('Exact native crossings and both physical CRT phases; good multipliers:',good)
print('Principal absolute Gram exponent = 4/3, with two prime-density logarithms')
