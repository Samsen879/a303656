# Handle the two exceptional cubic phases of the marked cofactor block sieve

Follows [#809](https://github.com/Samsen879/a303656/pull/809). The exact local tests and at-most-three count apply per clipped block of the two cubic phases for r=2,12. They do not process all native blocks or prove existence/nonexistence of an ordinary-height triple. The finite controls use the original modular labels at small precisions.

The exceptional blocks can be handled without scanning their lattice lines. **For \(r=2,12\), each formerly exceptional phase can be divided into shorter real intervals and residue blocks, with at most three pairs per block surviving the full \(5\)-adic product test.** The test is an exact cubic congruence. Its root classes can be recovered by valuation jumps and Newton doubling. The six physical reads and the two-coordinate height check then apply to those same pairs.

The exceptional part needs \(O(g^{317/1000})\) such blocks as a symbolic bound, where \(g=5^\nu\). This removes the exceptional line-enumeration step. It does not exhaust that many blocks, rule out either cofactor, or give a new ordinary-height witness.

### Keeping the cubic term visible

Use the original chart \(D(k,s)=\delta+Tk+k(k-1)(1+s^2)=pq\), with \(p=rg,\ b=\sqrt\delta,\ \lambda=T/b\). The verified native bounds give
\[
7\lambda/20<|s|<51\lambda/100,\quad |k|<12b/\lambda,\quad
b<77g,\quad g^{9/25}<\lambda<g^{37/100}.
\]
Choose
\[
j=\lceil13\nu/40\rceil,\quad Q=5^j,\quad
m=\lfloor41\nu/125\rfloor,\quad w=5^m.
\]
Clip each signed real direction strip into half-open intervals of width \(w\). Inside one interval fix \(s=s_0+Qt\) and one root phase. Write \(k=k_0+Qz\), where \(k_0\) is the lifted root at \(s_0\). If \(a,c,h\) are the linear, quadratic, and cubic coefficients of the integral root at \(s_0\), set
\[
F(t,z)=z-at-Qct^2-Q^2ht^3.
\]
Since \(4j\ge\nu+1\) and \(D_k\) is a unit, **the actual product has valuation \(\nu\) exactly when**
\[
5^{\nu-j}\mid F(t,z),\qquad 5^{\nu-j+1}\nmid F(t,z).
\]

The first divisibility implies \(z\equiv at\bmod Q\). The clipped rectangle has \(\Delta t\le w/Q,\ \Delta z\le24b/(\lambda Q)<Q\). Two difference vectors of this lattice have determinant divisible by \(Q\), while the real determinant bound is
\[
2\Delta t\Delta z\le \frac{48bw}{\lambda Q^2}<Q.
\]
The exponents in the last comparison are \(0.968<0.975\) before division by \(Q^2\). All low-digit points therefore lie on a single line. The previous floor-sum rank procedure recovers its first two points and its full lattice step. An empty or singleton rectangle needs no line computation.

### At most three pairs, including at the exceptional centre

In the two cubic phases \(s\equiv2,3\bmod5,\ k\equiv0\bmod5\), the normalized coordinate \(k/625\) has cubic coefficient \(2,3\bmod5\), respectively. Thus \(v_5(h)=4\), including where the quadratic coefficient vanishes to high depth.

Parameterize the lattice line by \((t,z)=(t_0,z_0)+i(u,v)\), with \(0<u\le w/Q\). After substitution in \(F\), the cubic coefficient is \(-Q^2hu^3\). Its valuation is at most \(3m-j+4\). Dividing out the common valuation of the four coefficients leaves a primitive polynomial modulo \(5^E\), where
\[
E\ge\nu-3m-4.
\]
A primitive polynomial of degree at most three can occupy at most three root classes modulo \(5^{\lceil E/3\rceil}\). If four roots occupied distinct classes, Lagrange interpolation at those roots would express every coefficient as a sum of terms divisible by \(5\). Each denominator is a product of three differences, with valuation at most \(3(\lceil E/3\rceil-1)<E\). This contradicts primitivity.

Here \(m-j<\lceil E/3\rceil\), so the line-parameter interval contains at most one integer per root class. The next-digit test can only remove pairs. For the previously exceptional progressions of depth \(d=\lfloor\nu/20\rfloor-4\), the number of blocks is
\[
O\bigl(5^{j-d}(1+\lambda/w)\bigr)=O(g^{317/1000}).
\]

### Exact quotient, physical reads, and height

For each surviving pair, the \(5\)-adic test gives \(v_5(D)=\nu\). At the other physical primes, recover \(D/p\) by first computing \(D\) at the extra input depth needed for division. The dyadic input moduli are \(256,512\) for \(r=2,12\), the ternary input moduli are \(27,81\), and the four inert input moduli are \(103,127,131,151\). These checks enforce \(p\mid D\) in the remaining factors, parity of \(q-p\), and the six original reads on the same \((X+k)^2+V^2\).

With \(q=D/p\), put \(Y_2=D+p^2-2pks\) and \(X_2=p(T-1-s^2)-sY_2\). The final exact height test is
\[
4p^2\delta<X_2^2+Y_2^2\le
4p^2\left\lfloor(2H-h_1)/G\right\rfloor.
\]
This tests both coordinates of the reconstructed norm. The block reduction leaves this inequality in force and does not assert native-size arithmetic is cheap.

### Standalone cubic replay

The cubic solver uses a unit linear root or a completed square in the lower-degree cases. For a unit leading cubic with a simple root, it lifts that root and factors off the linear term. The remaining repeated case is a triple root modulo \(5\). After depressing the cubic to \(x^3+Px+Q\), all roots are divisible by \(5^r\), where \(r=\min(\lfloor v_5(P)/2\rfloor,\lfloor v_5(Q)/3\rfloor,\lfloor E/3\rfloor)\). Substitution performs that jump in one step. If the reduced polynomial still has a triple root and precision is greater than two, either \(v_5(P)=1\) gives a unit linear derivative after one more scaling, or \(v_5(Q)\in\{1,2\}\) forces failure. The code checks this solver against direct small-modulus oracles and then uses the original labels for both native cubic phases.

```python
from math import prod

def vp(x,e):
    l,h = 0,e
    while l<h:
        j = (l+h+1)//2
        if x%5**j:
            h = j-1
        else:
            l = j
    return l

def lift(f,df,r,e):
    j = 1
    assert f(r)%5 == 0
    while j<e:
        j = min(2*j,e)
        m = 5**j
        r = (r-f(r)*pow(df(r),-1,m))%m
    return r

def quad(a,b,c,e):  # a is a unit
    D = b*b-4*a*c
    j = vp(D,e)
    if j==e:
        m = 5**((e+1)//2)
        return [(-b*pow(2*a,-1,m)%m,m)]
    if j%2:
        return []
    D //= 5**j
    m = 5**(e-j//2)
    return [((5**(j//2)*lift(lambda x:x*x-D,lambda x:2*x,r,e-j)-b)
             *pow(2*a,-1,m)%m,m)
            for r in range(1,5) if (r*r-D)%5==0]

def roots(A,B,C,D,e):
    v = min(vp(a,e) for a in (A,B,C,D))
    if v==e:
        return [(0,1)]
    A,B,C,D = (a//5**v for a in (A,B,C,D))
    e -= v
    m = 5**e
    f = lambda x: ((A*x+B)*x+C)*x+D
    df = lambda x: (3*A*x+2*B)*x+C
    if A%5==0:
        if B%5:
            # Reverse polynomial root. The factor 1-h*x is a unit.
            h = lift(lambda x:((D*x+C)*x+B)*x+A,
                     lambda x:(3*D*x+2*C)*x+B,0,e)
            return quad(B+h*C+h*h*D,C+h*D,D,e)
        if C%5:
            return [(lift(f,df,-D*pow(C,-1,5)%5,e),m)]
        return []
    rr = [r for r in range(5) if f(r)%5==0]
    if not rr:
        return []
    for r in rr:
        if df(r)%5:
            x = lift(f,df,r,e)
            return [(x,m)]+quad(A,B+A*x,C+B*x+A*x*x,e)
    assert len(rr)==1
    h = B*pow(3*A,-1,m)%m
    b = C*pow(A,-1,m)%m
    c = D*pow(A,-1,m)%m
    P,Q = (b-3*h*h)%m,(c-b*h+2*h**3)%m
    j = min(vp(P,e)//2,vp(Q,e)//3,e//3)
    P //= 5**(2*j)
    Q //= 5**(3*j)
    n = e-3*j
    if not n:
        ans = [(0,1)]
    elif n<=2:
        ans = []
        for z in range(5):
            t = z**3+P*z+Q
            if t%5:
                continue
            if n==1:
                ans.append((z,5))
            elif (3*z*z+P)%5:
                ans.append((lift(lambda x:x**3+P*x+Q,
                                 lambda x:3*x*x+P,z,2),25))
            elif t%25==0:
                ans.append((z,5))
    elif P%5 or Q%5:
        ans = roots(1,0,P,Q,n)
    elif P%25 and Q%25==0:
        ans = [(5*r,5*M) for r,M in roots(5,0,P//5,Q//25,n-2)]
    else:
        ans = []
    return [((5**j*r-h)%(5**j*M),5**j*M) for r,M in ans]

for A,B,C,D,e in ((1,0,0,0,7),(1,0,5,25,7),
                   (1,0,25,25,6),(1,0,625,15625,8),(5,1,2,3,6)):
    rr = roots(A,B,C,D,e)
    assert len(rr)<=3
    for x in range(5**e):
        assert any(x%m==r for r,m in rr) == (
            (((A*x+B)*x+C)*x+D)%5**e==0)

P = prod((103,127,131,151))
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
jn,wn = (13*nu+39)//40,41*nu//125
assert 4*jn>=nu+1 and 2*jn<=nu and jn<wn
assert 3*(wn-jn+1)<nu-3*wn-4

j,e = 3,11
Q,m = 5**j,5**e
M = 625*G*m
H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M
           for a,b in ((C,C),(K+U,U),(K,U+W))]
d,T = (H-h1)%M,(h1-h2)%M
assert d%(625*G)==T%G==0
d,T = d//(625*G),T//G

def F(s,z):
    A = 1+s*s
    return d+(T-A)*z+625*A*z*z  # D(k,s)/625 with k=625*z

def jet(s):
    A = [1+s*s,2*s,1]
    df = lambda z:T+A[0]*(1250*z-1)
    z = lift(lambda z:F(s,z),df,-3*pow(3-s*s,-1,5)%5,e)
    f = [z]+[0]*3
    for i in range(1,4):
        r = [625*sum(f[k]*f[l-k] for k in range(l+1))-f[l]
             for l in range(i+1)]
        f[i] = -pow(df(z),-1,m)*sum(
            A[k]*r[i-k] for k in range(min(i,2)+1))%m
    return f

for s,unit in ((82,2),(43,3)):
    z,a,c,h = jet(s)
    assert c%Q==0 and h%5==unit
    v = (a+Q//2)%Q-Q//2
    assert abs(v)==17 and 2*abs(v)<Q
    for mode in (0,1,2):
        y0=(a+Q*c+bool(mode)*Q*Q*h+(mode==2)*5**(e-j-1))%(m//Q)
        pts = [(t,y) for t in (1,2)
               for y in range(min(y0,y0+v),max(y0,y0+v)+1)
               if (y-a*t)%Q==0]
        assert pts==[(1,y0),(2,y0+v)]
        f = (-Q*Q*h,-Q*c,v-a,y0-v)
        high,low = roots(*f,e-j),roots(*f,e-j-1)
        hits,one_short = [],[]
        for t,y in pts:
            x = F(s+Q*t,z+Q*y)
            H0,L0 = x%m==0,x%(m//5)==0
            assert H0==any(t%M==r for r,M in high)
            assert L0==any(t%M==r for r,M in low)
            if H0:
                hits.append(t)
            if L0 and not H0:
                one_short.append(t)
        assert (1 in hits)==(mode==1)
        assert (1 in one_short)==(mode==2)
        print(s,h%5,mode,hits,one_short)
```

Verified output:
```text
82 2 0 [] []
82 2 1 [1] []
82 2 2 [] [1]
43 3 0 [] []
43 3 1 [1] []
43 3 2 [] [1]
```

Mode 0 omits the cubic correction, mode 1 satisfies the full control precision, and mode 2 has exactly one fewer digit. These are finite native modular controls. They verify the exceptional-block mechanism without expanding the native height or representing an ordinary-height target.
