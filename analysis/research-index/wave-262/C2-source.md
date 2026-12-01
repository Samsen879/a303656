The standalone replay certifies the **\(s=68\)** and **\(s=69\)** arithmetic and their signed-clipping transfer. **The independent full audit of M1’s weighted AP and raw-square theorems remains a prerequisite** for the corresponding exception bounds.

| \(s\) | Fixed parameters \((Z,\sqrt{H_3},\sqrt{H_5})\) | Total payment in \(10^{-18}\) ticks | Strict cap in ppm, if the M1 inputs pass |
|---:|---|---:|---:|
| 68 | \((21\cdot2^{62},45000,49000)\) | 755,763,977 | **224.202340770387** |
| 69 | \((19\cdot2^{63},80000,74000)\) | 450,267,178 | **224.202035273588** |
| 67 | \((19\cdot2^{61},38000,35000)\) | 1,334,117,364 | Above the comparison cap |

The \(s=67\) test uses a proved lower log-\(Z\) domain and a first-power-only filter. The modulus-size inequality passes by \(5.8586\cdot10^{18}\) natural-log units. Its weighted high-conductor payment alone is **1,095,916,506 ticks**, so that allocation fails even with the signed charge set to zero.

The workspace is read-only, so the proof and standalone source are inline. The prerequisite sources are already staged. [M1 weighted AP theorem](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_raw/WEIGHTED_AP_BRIDGE_CANDIDATE.md) · [Longer shift range](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/EPSTEIN_HEIGHT_AP_AUDIT.md) · [Weighted raw bridge](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_raw/WEIGHTED_RAW_BRIDGE_CANDIDATE.md) · [Low marked powers](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/LOW_PRIME_DEEP_TAIL.md)

### Tail derivation replacing the missing file

Write \(P\) for \(2\) and the inert primes through 35801. The following derivation supplies the inputs from `REFINED_COMPLETE_TAIL.md` needed by these three filtered gates.

1. **Order packing.** For integral \(h\),
   \[
   \sum_{r\le h}\phi(r)\le \frac{3h^2}{\pi^2}+h\log h+\frac32h+\frac12,\qquad
   \log\Phi_r(b)\le \phi(r)\log b+\frac{b}{(b-1)^2}.
   \]
   The first follows by expanding the coprime-pair count with Möbius inversion and bounding the floor errors and reciprocal-square tail. The second follows from the cyclotomic product and \(\sum_{d\ge1}-\log(1-b^{-d})\le b/(b-1)^2\). The LCM of \(b^r-1\) for \(r\le h\) divides the product of those cyclotomic factors. At \(h=10^6\), the resulting quadratic coefficients are below \(167/500\) for base 3 and \(49/100\) for base 5. The error ratios decrease thereafter.

2. **Excluded-low cofactor.** Let \(n\) be six times the odd part of the base-3 LCM through \(\lfloor t\rfloor\). The same calculation gives \(\log n<(9/25)t^2\) for \(t\ge1000\). For \(t\ge35801\), every low prime divides \(n\). All eligible \(m\) of order at most \(t\) divide \(n\), and removing \(P\) from the divisor Euler product divides the bound \(n/\phi(n)\) by \(E_P>37/5\). Rosser–Schoenfeld’s bound, applied at \(\log\log n<2\log t-1\), gives \(n/(3\phi(n))<(297/250)\log t-1/2\). The upper-bound function is increasing on the interval used here, where \(\log\log n>\log4\). Partial summation therefore gives
   \[
   I_P(K)\le\frac{15}{37}\frac{(297/250)\log K+86/125}{K}
   \qquad(K\ge35801).
   \]
   [Rosser–Schoenfeld, Theorem 15](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf) · [Excluded-low Euler product certificate](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/verify_high_complement_tail.py)

3. **Complete filtered tail.** One can use either M1’s modulus or the first-power modulus
   \[
   Q'=q_Z\prod_{\substack{p>Z\\ \operatorname{ord}_p3\le H_3\ {\rm or}\ 
                                    \operatorname{ord}_p5\le H_5}}p.
   \]
   Both retain every required \(d\le Z\) and every selected first power. The high-complement prime union follows by reducing the same collision modulo \(p^\nu\) and its whole cofactor. Its \(p\)-term is bounded by \(I_P(1/\rho(p))/((p-1)p^{v_p(Q')})\). Applying the inherited two-axis energy bound and the subadditivity of \(I_P(1/x)\) gives the two order integrals. An unretained \(p>Z\) has both orders above the chosen cutoffs. A retained \(p>Z\) can still contribute higher powers, charged by \(T_{\rm old}(Z)/Z\). The old \(p\le Z\) omitted powers and the \(3/Z\) energy term are paid separately.

   For \(a=297/250,\ b=86/125,\ \alpha=3/2\), use
   \(g(t)=c_jt^{-\alpha}(a\alpha\log t+b-a\log c_j)\) and \(D=A_j/(0.9999Z)\). The full integral against \(\log(1+Dt^2)\) follows by differentiating \(\pi D^{\alpha/2}/\sin(\pi\alpha/2)\). The piece through \(H_j\) is subtracted using the even alternating lower sum in the replay. Its terms decrease because \(DH_j^2<1/10\) and \(A>4B\) for the coefficient \(A/r-B/r^2\), \(r=2m-3/2\). This retains the signed small-\(t\) portion. [Inherited energy and deep-power bounds](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/source2138/agent_tail/ENERGY_COMPLETE_TAIL.md)

For the lower-domain test, impose \(44\le\log Z<52\) and \(Z>2^{64}\). BMOR gives the required ordinary prime estimate \(0.9999y<\theta(y)<1.0001y\) for every \(y\ge Z\), since \(1/(420\cdot44)+2^{-64}<10^{-4}\). The higher prime powers cost at most \((51/50)(2^{-32}+76\cdot2^{-42})Z\), so \(\psi(Z)<1.001Z\) still holds. The derivative bound for the M1 smooth high error also holds on this domain. Thus the \(s=67\) row uses an admissible modulus and a valid tail expression, with the same M1 prerequisites as the passing rows. [BMOR, Theorem 1.2](https://arxiv.org/pdf/1802.00085)

### Signed clipping and the whole window

On the frozen low history, \(F=a(1-a\lambda\kappa S_A)_+\) is \(a^2\lambda\kappa\)-Lipschitz as a function of \(S_A\). The conditional two-copy variance identity consequently gives, for \(B\ge2^{20}\),
\[
\|F-P_BF\|_2^2
\le \mathbb E[a^4\lambda^2\kappa^2\operatorname{Var}(S_A\mid\mathcal F_B)]
\le \frac{31}{100}\lambda^{-2}\frac{217}{100\sqrt{B\log B}}.
\]
For this last step, the row posterior mass at any residue is at most \(U_{p^-}/\operatorname{ord}_p9\). The local inert Euler bound gives \(U_{p^-}\le(2/3)\sqrt{(27/20)\log p}\). Packing with the inert prime count and the literal base-3 order LCM bound \(0.39h^2\) gives \(217/100\). The replay checks orders \(13\) through \(199\) directly and the totient bound thereafter. The positive prime majorant covers the extra selected primes beyond \(Z\).

Each band through \(2^{50}<Z\) uses the actual prefix projected onto its inert target modulus. Its orders are bounded using \(\prod_{p\mid m}(p-1)/2\), the shared dyadic factor, and the appropriate \(3\)-adic clock. The envelope for the cyclic remainder is
\[
h(v)=\max\{\min(v/4,171573/10^6),\,1-1/v\}.
\]
The \(3\)-axis transient contributes \(40/9\) times the reciprocal odd-core mass divided by the squared length lower bound. The last band pays the entire generic inert norm, including every added target. If \(d_i\) are these band bounds and \(R_i\) the weighted tail caps, pool adjacent bands by maximizing \((R_i-R_{j+1})/\sum_{k=i}^j d_k\) from the current start \(i\). Weighted AM–GM and summation by parts give \(2\sum_{\rm pools}\sqrt{(R_i-R_{j+1})\sum_{k=i}^j d_k}\).

All thresholds and moduli remain fixed as \(X\) grows. The raw and prefix payments decrease with the literal length lower bounds, and the endpoint allowances follow from the strict modulus and AP gates. The clipped head has \(0\le g^2\le1\), and the original two ticks cover periodic-head averaging and conversion to \(\lfloor2X\rfloor-\lfloor X\rfloor\). [Frozen head and inverse-moment interface](/workspace/shared/a303656_web3/M1/evidence/A303656_round3/agent_tail_new/ORDER_FILTERED_WEIGHTED_INTERFACE.md)

A limit on the alternative raw idea emerged. For an inert prime, the limiting local norm density is \((1+1/p)\mathbf1_{\{v_p(n)\text{ even}\}}\). At 2 it is \(2\) times the indicator that the odd part is \(1\bmod4\). Thus the marginal third moment of the full low kernel reaches its supremum-squared bound in the infinite-depth limit. For abstract shifts coinciding modulo the low modulus, Hölder can saturate with a weight supported on the common active set. A material improvement to the \(s=67\) raw payment needs information about the **actual pair differences or the actual adaptive weight** beyond these marginal moments.

### Standalone exact replay

This standard-library script imports no package files. It checks the three receipts and the numerical bounds above. The analytic prerequisites are the linked M1 results and the inherited energy and deep-power estimates.

```python
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, isqrt, lcm

G = 10**27
TICKS = 10**18
BASE = 224201585006408

def up(x):
    return -(-x.numerator // x.denominator)

def root(x, grid=10**30, lower=False):
    k = isqrt(x.numerator * grid**2 // x.denominator)
    return F(k + (not lower), grid)

def log_core(x):
    y = 1 - 1/x
    value = sum((y**j/j for j in range(1,91)), F())
    return value, value + y**91/(91*(1-y))

l2,u2 = log_core(F(2))

@lru_cache(None)
def ln(x):
    x = F(x)
    j = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**j:
        j -= 1
    a,b = log_core(x/F(2)**j)
    a += j*(l2 if j >= 0 else u2)
    b += j*(u2 if j >= 0 else l2)
    return F(-up(-G*a),G), F(up(G*b),G)

def atan_box(x):
    a = sum((((-1)**j)*x**(2*j+1)/(2*j+1) for j in range(54)), F())
    return a,a+x**109/109

p,q = atan_box(F(1,2)),atan_box(F(1,3))
pi0,pi1 = (4*(p[i]+q[i]) for i in range(2))
assert F(314159,10**5) < pi0 < pi1 < F(22,7)
assert F(693147,10**6) < l2 < u2 < F(693148,10**6)
assert F(1,420*44)+F(1,2**64) < F(1,10**4)
assert F(10001,10000)+F(51,50)*(F(1,2**32)+F(76,2**42)) < F(1001,1000)
assert F(891,1850)*(F(17,10)-44)+F(89,375)*44 < 0

def lcm_coefficient(b,h):
    return ((3/pi0**2+(ln(h)[1]+F(3,2))/h+F(1,2*h*h))*ln(b)[1]
            + F(b,(b-1)**2*h))

assert lcm_coefficient(3,10**6) < F(167,500)
assert lcm_coefficient(5,10**6) < F(49,100)
assert lcm_coefficient(3,1000)+ln(6)[1]/10**6 < F(9,25)
assert 2*ln(1000)[0]-1 > 12 and F(250637,3600000) < F(47,500)
order_lcm = 1
for h in range(1,200):
    order_lcm = lcm(order_lcm,3**h-1)
    if h >= 13:
        assert order_lcm.bit_length()*u2 < F(39,100)*h*h
assert lcm_coefficient(3,200) < F(39,100)

B0,J = 2**20,180
assert 3**12 < B0 and ln(B0)[0] > 12
assert F(B0,B0-1) < F(1000001,1000000)
euler = F(891,500)*F(11,14)
for p in (5,13,17):
    euler *= 1-F(1,p*p)
L0 = ln(B0)[0]
assert euler/(1-F(6,125)*(1/L0+F(3,2)/L0**2)) < F(27,20)
assert ((F(4,3)*F(1000001,1000000)**2*F(251,500)*F(22,7))**2
        * F(27,20)*F(39,100)/F(249,500) < F(217,100)**2)

def shifted_add(out,row,j,z):
    n,d = z.numerator,z.denominator
    stop = max(0,J-j)
    for i in range(stop):
        out[i+j] += (row[i]*n+d-1)//d
    out[J] += (sum(row[stop:])*n+d-1)//d

ok = bytearray(b'\1')*(B0+1)
ok[:2] = b'\0\0'
for p in range(2,isqrt(B0)+1):
    if ok[p]:
        ok[p*p::p] = bytes((B0-p*p)//p+1)
start = [G]+[0]*J
for p in range(7,B0+1,4):
    if ok[p]:
        shifted_add(start,start[:],(((p-1)//2)**2-1).bit_length(),F(1,p))

k0 = F(8,225)
def signed(c,cs,Dtest,PhiI):
    a,b = F(9,10)*c,F(3,5)*c
    K = [root(F(2**i)) for i in range(J)]
    def h(x):
        return max(min(x/4,F(171573,10**6)),1-1/x)
    H3 = [h(2*k/(a-3)) for k in K]+[F(1)]
    H5 = [[h(2*3**max(e-1,0)*k/b) for k in K]+[F(1)] for e in range(4)]
    def norm(row):
        d3 = (F(100,27)*sum(x*y for x,y in zip(row,H3))/(G*a)
              +F(40,9)*sum(row)/(G*a*a))
        d5 = F(5,2)*sum(sum(x*y for x,y in zip(row,hh))/3**e
                        for e,hh in enumerate(H5))/(G*b)
        return (root(d3)+root(d5))**2
    def tail(x):
        return min(Dtest,F(31,100)*F(217,100)*(cs/k0)**2
                   /root(x*ln(x)[0],lower=True))
    row = start[:]
    R,d,x = [Dtest],[norm(row)],B0
    for j in range(41,101):
        y = isqrt(2**j)
        l,_ = ln(x)
        m,n = ln(y)
        err = F(1,840) if x >= 8*10**9 else F(3,125)
        P = F(up(G*(ln(n/l)[1]/2
                  +err*(F(3,2)/l**2+F(1,2)/m**2+1/l-1/n))),G)
        assert 0 < P < 1 and 9*(j-2) >= J
        block = [0]*(J+1)
        for r in range(1,9):
            shifted_add(block,row,r*(j-2),P**r/factorial(r))
        block[J] += up(2*P**9/factorial(9)*sum(row))
        R.append(tail(x))
        d.append(norm(block))
        row = [u+v for u,v in zip(row,block)]
        x = y
    R.extend((tail(x),F()))
    d.append(PhiI)
    assert all(a>=b for a,b in zip(R,R[1:]))
    P = [F()]
    for v in d:
        P.append(P[-1]+v)
    i,out = 0,F()
    while i < len(d):
        _,j = max(((R[i]-R[j+1])/(P[j+1]-P[i]),j) for j in range(i,len(d)))
        out += 2*root((R[i]-R[j+1])*(P[j+1]-P[i]))
        i = j+1
    return out

def gate(s,Z,j3,j5):
    C = F(693147,10**6)*2**s
    c = F(99,100)*C
    L,U = ln(Z)
    l,u = ln(c)
    assert 44 < L < U < 52 and Z > 2**64
    assert c > Z/2 and c > 2*U+140 and c*c > 9*Z and U/l2 < 76
    assert 2**(s-13)>4*60001+400
    assert F(3,4)+F(1003,4004)*F(99,100)+F(2,4096)+F(2,16384)<F(8191,8192)
    BH = (F(3,Z)+F(168,isqrt(isqrt(isqrt(Z**7))))+(6016+10*U)/Z
          +(F(12,isqrt(isqrt(Z**3)))+(3+37/L)/Z)/Z)
    aa,bb,K = F(297,250),F(86,125),F()
    for A0,b,j in ((F(167,500),F(28,9),j3),(F(49,100),F(16,7),j5)):
        H = j*j
        K += A0*H**2
        D = A0/(F(9999,10000)*Z)
        x = D*H**2
        assert 0 < x < F(1,10) and H >= 10**6 and F(H*j)/b > 35801
        hl,hu = ln(H)
        bl,bu = ln(b)
        B = 9*aa/4
        A1 = B*hl+F(3,2)*(bb-aa*bu-aa)
        A2 = B*hu+F(3,2)*(bb-aa*bl-aa)
        assert A1 > 4*B
        low = F()
        for m in range(1,17):
            r = 2*m-F(3,2)
            term = x**m/m*((A1 if m%2 else A2)/r-B/r**2)
            low += term if m%2 else -term
        full = b*pi1*root(F(2))*root(root(D**3))*(
            3*aa*ln(1/D)[1]/4+bb-aa*bl-3*aa*pi0/4)
        assert full > b*low/(H*j)
        BH += F(15,37)*F(Z,Z-1)*F(10001,10000)/L*(full-b*low/(H*j))

    slack = C/2-F(1001,1000)*Z-K-230*u2
    assert slack > 0
    infl = K/((Z-1)*L)
    assert 0 < infl < F(1,100)
    p2 = F(2500,24649)
    Gs = F(891,500)*(2*u+1/(4*l))
    Sm = F(89,50)*(L-1/(2*L))*(1-F(3,isqrt(Z)))
    EH = F(50,9)*(5*Gs/37-2*Sm/15)/c+F(125,444)*Gs/c**2
    EL = F(50*8*1917,9)*p2*Gs/(Z*c)+F(1915*2950,81)*p2*Gs/c**2
    TL = (360000*U+4500000)*p2/Z**2
    high = (root(BH)+root(EH))**2+26*(1+2*u)/c
    low = (root(TL)+root(EL))**2+F(208*1915,3)*(1+2*u)/(Z*c)
    S = F(891,500)*(U+1/(2*L))/(1-infl)
    WI = root(F(761,100)*U,10**12)/(1-infl)
    Phi = F(50,9)*(F(3,2)*(S-L)+F(8,5))/c+F(325,108)*Z/c**2+F(775,72)*S/c**2
    PhiI = F(50,9)*WI/c+F(80,27)*WI/c**2
    assert 0 < Phi < F(1,16)

    A = 1/(1-F(291803558458345998,10**24))
    beta = A*F(271772074279126736580-759407019371064967,10**24)
    cs = root(F(301,500)*U/(1-2*infl),10**6)
    w = F(53,500)
    t = k0*w/cs
    delta = F(1123,200)*F(4*11**11,13**13)*(w-beta)**13/(A**12*w**2)
    Dtest = (cs/k0)**2/A**3*(F(7,20)*(A-1)+F(31,100)*beta)+delta/t**2
    V = F(137,20)*(cs/(k0*A))**2
    assert F(137,20)**3 > F(19,100)*41**2
    f,eps = 1+F(1,TICKS),F(1,2**220)
    costs = [delta,f*V*high,2*f*low/t**2,f*512*C/(c*c*t*t),
             f*Phi/t**2,f*signed(c,cs,Dtest,PhiI),10*f*eps*(1/t**2+1/t)]
    payment = up(TICKS*sum(costs,F()))
    print(s, [up(TICKS*x) for x in costs], payment, BASE+payment+2)
    return payment

assert gate(68,21*2**62,45000,49000) == 755763977
assert gate(69,19*2**63,80000,74000) == 450267178
assert gate(67,19*2**61,38000,35000) == 1334117364
```
