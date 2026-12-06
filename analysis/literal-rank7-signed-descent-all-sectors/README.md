# Sector-independent signed-norm descent obstruction for literal T=39929 C

Web Pro M3 with coordinating exact replay. Let C=(3^540+5^270+7986363−3^113−5^200)/(441·39929), T=39929 C, r=(25000²(3^113−7986363)+8·5^70+1)/9, E=2^97 and H=2^40334. For all integers p,q,r',e with 0<|r'|<r and 1≤e≤E, the norm equation p²−Tq²=rr'e² implies |q|≥H. Both signs are included, without primitivity or sector restrictions.

A multiplier p+q√T with this norm would transfer both original signed equations X²−εrY²=T Z² to X'²−εr'Y'²=T Z'² using (X',Y',Z')=(pX+TqZ,reY,qX+pZ). The reverse multiplier sends the new variables to (pX'−TqZ',r'eY',−qX'+pZ'); composition is the nonzero common scalar rr'e².

## Exhaustion argument

Squarefreeness of r excludes q=0, since then rr' would be an integer square, forcing r|r'. For q nonzero let g=gcd(|p|,|q|), a=|p|/g, b=|q|/g, z=a²−Tb², D=gcd(r,|z|). Each prime of r/D divides g: its valuation in g²z is even, while in rr'e² it is positive. Consequently 0<|z|<D²E². The explicit inequalities T−r²>r²E² and 2rE²<floor(√T) give a/b>r and the convergent inequality below. In particular p=0 is excluded.

Since gcd(b,D)=1 there is exactly one R in [0,D) with a≡Rb mod D; it satisfies R²≡T mod D. Write a=Dh+Rb. Then h/b is primitive and positive, and
```
|h/b-(sqrt(T)-R)/D| = |z|/(D b² (a/b+sqrt(T))) < 1/(2 b²).
```
By Legendre this is a convergent. The standard complete quotient recursion starts at m=-R,d=D, uses A=floor((floor sqrt(T)+m)/d), then m'=d A−m and d'=(T−m'²)/d. The convergent norm identity is (D h+R b)²−T b² = (−1)^(j+1) D d' at the j-th step (obtained by the continuant determinant identity). The no-input checker verifies each division and every one of the 729 CRT orientations across 64 squarefree divisors, stopping at the first denominator not below H. Every one of the 17,177,783 relevant denominators satisfies d'≥D E², contradicting the strict bound on |z|.

Run `python3 -I -B A303656_M3_minimal_replay.py` with Python 3.8+ (no -O). Original archive SHA-256 b177b5354c5d21991ab71a4e3403371e493cbd6265fba0acf688009e320610cb. This excludes only the stated one-step multiplier range with this exact T. It is not a two-square verdict on C, a result on C−2370², or a result on a different donor radicand.
