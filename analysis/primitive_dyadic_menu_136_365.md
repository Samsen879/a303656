# A shorter uniform dyadic menu bound via A/B completion

For every fixed positive \(\varepsilon\), there is a uniform \(O_\varepsilon(Q^{136/365+\varepsilon})\) displacement bound for the complete primitive menu modulo \(Q=27\,2^k\) in [#119](https://github.com/Samsen879/a303656/pull/119). The bound permits actual adjacent labels to vary; it yields generated common targets in each compatible class, not every prescribed integer. It does not assert an epsilon-free endpoint. The genuinely new input is the analytic completion phase bound; the original positive gcd tail suffices.

Use the circle radius exponent \(\rho\), low-frequency scale \(N=27m/S\) for a box of radius \(S\) and dyadic circle modulus \(m\), and the smooth cutoff \(M/N=m^{e/100}\) as in #119. The following reconstructs the changed phase and exponent ledger; no stronger estimate for the separate tail is required.

## Dyadic phase and completion

For the public circle phase \(2\lambda(x)\), with \(\lambda^2=C(x^2+b^2)/2\), put \(f(t)=[2\lambda(x_0+16t)-2\lambda(x_0)]/16\) on an admissible branch. The derivative recurrence gives
\[
f^{(j)}=2^{3(j-1)}U_j,\qquad
U_j\text{ odd},\qquad U_{j+2}\equiv U_j\pmod4.
\]
The last congruence follows from \(P_{2i}\equiv b^{2i}\) and \(P_{2i+1}\equiv xb^{2i}\pmod4\), directly by the recurrence. Normalized differencing \((\Delta_\delta f(t)-\Delta_\delta f(0))/(8\delta)\) preserves this class. Its normalized derivative units are \(U_{j+1}\bmod4\), because every later Taylor term gains at least two bits. [Public circle phase and kernel, #119](https://github.com/Samsen879/a303656/blob/f424b13/analysis/primitive_dyadic_menu_139_372.md)

For the exact B step use \(y=(f'(t)-f'(0))/8\), an analytic bijection since it has odd linear coefficient and all higher coefficients are even. Write \(g=f''/8\) and \(H(y)=f(t)-(f'(0)+8y)t\). Then \(H''=-8/g\) and \(d/dy=g^{-1}d/dt\). Differentiation gives \(v_2(H^{(j)})\ge3(j-1)\) for \(j\ge2\). At orders \(2,3,4,5\) the exact valuations are \(3,6,10,13\). In orders \(4,5\), the extra bit comes respectively from
\[
U_2U_4-3U_3^2\equiv2,\qquad
U_2^2U_5-10U_2U_3U_4+15U_3^3\equiv2\pmod4.
\]
At the critical point the centered phase is \(4g\,z^2(1+8R(z))\) with integral analytic \(R\). The change \(z\mapsto z\sqrt{1+8R(z)}\) is a bijection. Since \(g\bmod8\) is constant, the exact Gauss amplitude is constant on the compatible frequency class. Other frequencies vanish by translation by \(q/8\).

For the inner three A steps the total normalizing powers of two apart from the shifts are \(2^3,2^6,2^{10}\). The resulting phases have odd first derivative, and the final second derivative has valuation \(3\). The final derivative divided-difference is an isometry up to the factor \(8\). Splitting a complete sum at \(2^{\lceil n/2\rceil}\) for \(q=2^n\) then gives \(O(\sqrt q)\) uniformly in the integral Fourier frequency. Completion handles a real twist at logarithmic cost. Each untwisted normalized correlation phase is a permutation modulo every positive power of two, so a shortened modulus can be used even if the correlation interval is longer than a period. The modulus-one shifts number \(O(1)\) and are charged to the diagonal.

For an input \(q^\alpha L^\beta\), van der Corput with dyadic shift spacing \(P\) gives \(S^2\ll LP+L(q/P)^\alpha L^\beta\) up to logarithms. Balancing maps \((\alpha,\beta)\) to \((\alpha/(2+2\alpha),\,1/2+\beta/(2+2\alpha))\), using the trivial bound when the balancing spacing exceeds \(L\). Three inner steps take \((1/2,0)\) to \((1/30,5/6)\). The B completion kernel has central width \(q/L\) and variation \(O(L)\) there after removing a linear phase. On a shell at distance \(D\), split the geometric numerator into its two linear phases. The remaining denominator has supremum and variation \(O(q/D)\). Since \(5/6<1\), summing the shells gives \((11/30,1/6)\). Three more A steps give \((11/394,168/197)\). This argument allows arbitrary real linear twists at the top. Complete-period cancellation is used only after the twist has canceled in a correlation. [Primary A/B framework, Milićević](https://arxiv.org/abs/1407.4100)

In the circle completion, the common binary factor contributes \(d^{-272/197}\), and the error is \(m^{104/197}M^{365/197}N^{-2}\) up to logarithms. At coordinate scale \(m^\rho\), its raw exponent is \((75+29\rho)/197\), which crosses the main exponent \(2\rho-1\) at \(\rho=272/365\). The public #119 tail already suffices here: \(2(272/365)-1-0.49=3/7300>0\). For \(\rho=272/365+e,\ 0<e\le10^{-3}\), use \(G=m^{e/10}\), \(M/N=m^{e/100}\) and divisor exponent \(e/100\). All margins are strict. This verifies the menu exponent \(136/365+\varepsilon\) without P1’s stronger tail. The endpoint without \(\varepsilon\) remains open by this ledger. [Public positive tail, #119](https://github.com/Samsen879/a303656/blob/f424b13/analysis/primitive_dyadic_menu_139_372.md#L557-L595)

### Offline replay

The exact standard-library replay below checks finite controls. It checks the small global maxima, a height-valid native lower-bound control, and the exact Fourier–Morse identity on a genuine circle branch. The complete sum at frequency zero vanishes on that branch, while frequency \(3\) has the nonzero Gauss amplitude.

```python
from math import gcd, isqrt

P = sorted({u*u+v*v for u in range(1, 24, 2) for v in range(1, u+1, 2)
            if gcd(u,v)==1 and u*u+v*v<=554})
mn = lambda q,a: next(A for A in P if A%q==a%q)
assert [mn(144,a) for a in (2,34,50,82,98,130)] == [2,34,50,82,386,130]

def F(k,D):
    r = (k+1)//2
    E = [(a%9,) for a in (-D,D)] + [((a-3)%9,(a+3)%9) for a in (-D,D)]
    T = [(1<<(j+1),1<<(j+2)) for j in range(2,r)] + [(0,1<<(r+1))]
    return max(next(A for A in P if (A+D)%q==b and A%9 in e)
               for b,q in T for e in E)

for k,z,w in [(5,122,386),(6,122,386),(7,554,554),(8,554,554)]:
    m = 1 << ((k+1)//2+1)
    a = {x for x in range(10,9*m,16) if x%3}
    ds = {(2*pow(3,c,9*m)+4*pow(5,d,9*m))%(9*m)
          for c in range(2,m//8+1,2) for d in range(6)}
    assert {(-D)%(9*m) for D in ds} == a
    assert max(mn(9*m,x) for x in a)==z and max(F(k,D) for D in ds)==w
assert F(7,118)==442 and mn(288,-118)==170

# h=8, m=256. The first blocked term is 42; the next is 3^2+17^2.
c,d,Q,A = 32,53,27*2**13,298
assert 42%3==0 and mn(256,42)==A==3**2+17**2
L,U = 3**c+5**d,3**(c+1)+5**(d+1)
assert (A+U-L)%(9*256)==0
H,X = (A+U-L)//2,5**(2*d+2)
t = (isqrt(A*(X-L)-H*H)+105*H)//(A*Q)+1
x,y = 6*H-17*Q*t,-H+3*Q*t
N = L+x*x+y*y
assert N==U+(x-3)**2+(y-17)**2 and (N-L)%Q==0 and X<N<2*X
for e,f in ((c,d),(c+1,d+1)):
    assert 3**(4*e)<=X<=3**(8*e) and 5**(2*f)<=X<=5**(3*f)

def cyclo(values,q):
    out = [0]*(q//2)
    for v in values:
        v %= q
        out[v%(q//2)] += 1 if v<q//2 else -1
    return out

for q in (32,64,128,256):
    roots = {u*u%(16*q):u for u in range(1,16*q,4)}
    x = [3+16*t for t in range(q)]
    lam = [roots[(5*(a*a+1)//2)%(16*q)] for a in x]
    f = [((u-5)//8)%q for u in lam]
    fp = [5*a*pow(u,-1,q)%q for a,u in zip(x,lam)]
    g = 25*pow(5,-3,q)%q
    for k in range(q):
        lhs = cyclo((f[t]-k*t for t in range(q)),q)
        if (k-fp[0])%8:
            assert not any(lhs)
        else:
            t = fp.index(k)
            rhs = cyclo((f[t]-k*t+4*g*j*j for j in range(q)),q)
            assert lhs==rhs and any(rhs)
```
