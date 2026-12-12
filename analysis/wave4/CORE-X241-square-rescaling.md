# CORE-X241 · Square rescaling at 3 and 5

The public wave4/integration base inspected was 8f548b4f0b8222cc48808a6609aefc6d57b082e7.
This is an obstruction to two descent strategies. A303656 remains open.

Write $S=3^c+5^d$ for a shift, $R=n-S$ for the actual residual, and $N(z)=|z|^2$ on $\mathbb Z[i]$. Exponents include zero. Legality means $R\ge0$. An inert prime is a prime congruent to 3 modulo 4. Such a prime dividing a norm divides both coordinates, so it cannot have exact valuation one. At 2 a positive norm has odd part 1 modulo 4, by removing factors of $1+i$ and reducing odd norms modulo 4. In particular, for odd $n$ one needs $c$ even if $n=3\bmod4$ and odd if $n=1\bmod4$. For even $n$ and $R>0$ one tests the odd part after removing $2^{v_2(R)}$. The residues of $n$ modulo 8 are 2 or 6 for $v_2(n)=1$, 4 for depth 2, and 0 at larger depths. In parity order (even,even), (even,odd), (odd,even), (odd,odd), the shifts modulo 8 are 2, 6, 4, 0. Residue 2 for $R$ passes the dyadic test and 6 fails, while 0 and 4 require more digits.

## 1. A simultaneous upper bound on extractable content

For positive $R$ set
$$
D(R)=3^{v_3(R)}5^{v_5(R)}.
$$
For **every** fixed progression $r\bmod W$, every sufficiently large $X$ has an $n\in[X,2X)$ on it with no legal zero and with an exact valuation-one inert witness on **every legal cell** satisfying
$$
D(R)\ge B=10^5 W L(\log L)^2,\qquad L=\log X.
$$
Thus on these targets a norm cannot admit even a sequence of exact divisions by 9 and 25 whose total divisor reaches $B$. Removing a square preserves norm status in both directions by the two-square criterion. This bound counts the entire 5-part, including any unpaired factor of 5.

### A progression with actual children and many blocked cells

Take $r=311,W=13500$. In each such window we can simultaneously require
$$
T=x^2+y^2\equiv1\pmod {60},\qquad
n=86+225T=3^4+5+(15x)^2+(15y)^2 .
$$
The two strictly smaller, positively represented children are
$$
m_3=1+5+25T,\quad n=9m_3+32,\qquad
m_5=3+1+9T,\quad n=25m_5-14.
$$
Holding the scaled power fixed leaves the parent residuals
$$
R_{2,d}=225T+77-5^d,\qquad R_{c,2}=225T+61-3^c .
$$
For **every** replacement exponent from 0 through $H=\lfloor L/(1000\log L)\rfloor$ both routes have exact valuation-one witnesses. This part requires no restriction on divisibility, identity or output coordinates. In particular it applies when $d=7\bmod18$ or respectively $c=8\bmod100$. The true valuation pairs $(v_3,v_5)$ there are $(2,0)$ and $(0,2)$ by reduction of 311 modulo 27 and 125. Both residuals are 1 modulo 4. The target has $v_2(n)=0$.

Moreover $\gg_W L/(\log L)^2$ legal cells have *both* valuations positive and even, $D(R)\ge B$ and $R=1\bmod4$. Indeed choose $A=3^{2a}, F=5^{2b}$ least of their forms at least $\sqrt B$. In $2a+1\le c\le L/3,\ 2b+1\le d\le L/3$ solve
$$
3^c=n-F\bmod 5F,\qquad 5^d=n-A\bmod 3A .
$$
The respective periods are $4F,2A$ and the bases generate the unit groups. This follows from the initial orders 4 and 2 and $v_5(3^4-1)=v_3(5^2-1)=1$, since raising a principal unit to the corresponding odd prime increases its depth by one by binomial expansion. Thus $c=0\bmod4$, $d$ odd, $v_3(R)=2a$, $v_5(R)=2b$. The rectangle is legal for large $X$, and multiplying the two counts gives the claim since $AF<225B$. These cells can all be divided by $AF$ exactly, but every resulting quotient still has an inert prime of valuation one outside 3 and 5.

The same lower count of blocked, locally admissible cells is available at each fixed positive $v_2(n)$ on a suitable progression, without the two-child assertion. Fix $n$ modulo $2^{\max(3,v_2(n)+1)}$ at that depth. Choose parities $c_0,d_0\in\{0,1\}$ giving shift $n-2\bmod8$, and impose $n=3^{c_0}\bmod5,\ n=5^{d_0}\bmod3$. The two exponent congruences above then give the chosen parities and hence $R=2\bmod8$. The general construction below applies to this fixed progression.

### Proof of the construction

Use the entire box $0\le c,d\le 2L$, which contains every legal cell for large $X$. Put $a_0=\lceil\log_3 B\rceil$, $b_0=\lceil\log_5 B\rceil$ and $M=\mathrm{lcm}(W,3^{a_0}5^{b_0})$. For each $0\le i\le a_0$ take $w_i=3^i5^j$ with $j\ge0$ least making $w_i\ge B$. Divisibility of $R$ by some $w_i$ is exactly the threshold test for nonzero residuals and also flags zero. All $w_i$ divide $M$.

For a uniform residue $n_0\bmod M$ above $r\bmod W$, a fixed cell is flagged with probability at most
$$
\sum_i \gcd(W,w_i)/w_i\le 3 W\log L/B
$$
for large $X$. At most $9L^2$ cells occur. Fix a class with count at most the mean. In the special progression append both pinned lists through $H$. The combined number of distinct shifts to block is below $L/(100\log L)$.

Use a different inert prime $p\in(L,L^2]$ per distinct shift $S$. The supply estimate below suffices. For the general progression impose $n=S+p\bmod p^2$ for each and $n=n_0\bmod M$. The log of the combined period is at most $O_W(\log L)+0.04 L$, so there is a representative in the required window. Flags are unchanged, zero is impossible, and the assigned valuations are exact.

In the special construction no flagged shift equals 86 since $n_0-86=225\bmod13500$ forces both valuations to equal two. Neither pinned list contains 86. Choose the primes also avoiding $S-86$, which excludes at most $O(L/\log L)$ primes per shift. Require $x^2+y^2=(n_0-86)/225\bmod M/225$. The right side is 1 modulo 60. Use $y=0$, and take a square root modulo 4 and the powers of 3 and 5 by unit lifting from 1 at the odd primes. At each assigned $p$ impose
$$
225(x^2+y^2)=S-86+p\bmod p^2 .
$$
Modulo $p$ this is a nonzero residue and is a sum of squares by intersecting two sets of size $(p+1)/2$. A nonzero coordinate lifts to the required next digit. The CRT period per coordinate is $<X^{1/10}$. Choose $x$ in $[\sqrt{1.1X}/15,\sqrt{1.3X}/15]$ and $0\le y<X^{1/10}$ in these classes. This puts $n$ in the window. All appended shifts are legal since their size is $X^{o(1)}$.

### Elementary prime supply

Here are details to avoid assuming distribution estimates. Write $\chi=\chi_4$, $\Lambda(p^j)=\log p$ for $j\ge1$, zero otherwise. One has $\sum_{d\le Y}\Lambda(d)=O(Y)$ since primes in $(u,2u]$ for integer $u$ divide $\binom{2u}u\le4^u$, summation over dyadic intervals bounds the prime terms, and higher powers contribute $O(\sqrt Y\log^2 Y)$. Summing $\log m=\sum_{d\mid m}\Lambda(d)$ gives $\sum_{d\le Y}\Lambda(d)/d=\log Y+O(1)$.

For $f=1*\chi$ the hyperbola split at $\sqrt Y$ gives $F(Y)=\sum_{m\le Y}f(m)=C Y+O(\sqrt Y)$, with $C=\sum_{j\ge1}\chi(j)/j>0$. Indeed the small $j$ part uses $\lfloor Y/j\rfloor$ and bounded character sums control the tail and complementary strip. Expanding $\log m$ on the two convolution factors gives
$$
\sum_{m\le Y} f(m)\log m
=\sum_{d\le Y}(1+\chi(d))\Lambda(d)F(Y/d).
$$
The left side is $CY\log Y+O(Y)$ by partial summation. The accumulated error on the right is $O(\sqrt Y\sum_{d\le Y}\Lambda(d)/\sqrt d)=O(Y)$. Subtracting the earlier estimate gives $\sum_{d\le Y}\chi(d)\Lambda(d)/d=O(1)$. Higher prime powers have bounded weighted sum. Hence $\sum_{p\le Y,\ p\equiv3(4)}(\log p)/p=\tfrac12\log Y+O(1)$. Subtract at $Y=L^2$ and $Y=L$, bounding each weight by $(\log L)/L$, to get $\gg L$ available primes.

## 2. Compensating the other power on an integer line

Let $\{p,q\}=\{3,5\}$, $P=p^h$ with $h\ge1$, and take a genuine child
$$
m=N(z)+p^i+q^e,\qquad n=P^2m+b,\qquad
R=n-p^{i+2h}-q^d=P^2 N(z)+\Delta,\qquad
\Delta=b+P^2q^e-q^d .
$$
The signed carry $b$ and exponent gap are unrestricted in the following test. In particular an unchanged $q$-exponent does not by itself justify scaling. If $P^2\mid R$ one can work on the quotient with correction $\Delta/P^2$. If $\Delta=0$, multiplication by $P$ is already an exact lift.

Allow a child line $z=z_0+tv$, $t\in\mathbb Z$, $v$ a primitive integer vector. The direction may be chosen after seeing the witness. Put
$$
D=N(v),\quad u=\det(v,z_0),\quad y=v\cdot z,\quad
K=P^2u^2+D\Delta,\qquad DR=(Py)^2+K .
$$

**Line criterion.** For fixed data $P,i,e,b,d,z_0,v$ the following are equivalent.

1. On some nonempty arithmetic progression of $t$ of positive step, all sufficiently large $t$ give a parent norm, with arbitrary output coordinates.
2. $K$ is an integer square, including zero.
3. One integral affine formula in $t$ gives a parent norm on the entire line.

If a finite list of possible replacements is allowed on the line, even adaptive choice can guarantee success on such a progression only if at least one member satisfies 2. The list can be arbitrarily large with arbitrarily large positive or negative gaps. For the failure assertion all the bad values can be made simultaneous on a subprogression and can preserve any previously specified finite congruences on $t$.

**Proof.** If $K=k^2$, put $w=Py+ik$ in Gaussian notation (here $i$ denotes the imaginary unit). Since $D\mid N(w(0))$ and $D$ is itself a norm, some Gaussian divisor $\delta$ of $w(0)$ has norm $D$. Indeed, in the Euclidean ring $\mathbb Z[i]$ allocate the required split prime exponents from the two conjugate factors, half the even inert exponents and the required powers of $1+i$. For $w(0)=0$ use $v$. Since $\delta\mid D$ and $y(t)-y(0)=Dt$, the quotient $w(t)/\delta$ is an integral affine formula of norm $R$. This includes legal zero. Conversely, for nonsquare $K$, take an inert prime $\ell\nmid 2PDK$ with $-K$ a square modulo $\ell$, avoiding the progression step and any other prescribed finite set. Existence is proved below. The linear function $Py$ runs over all residues, so $DR$ has a simple root modulo $\ell$. Choose a lift modulo $\ell^2$ other than the unique root lift. This makes $v_\ell(R)=1$. Choose distinct such primes for the different nonsquare members and use CRT. For large $t$ the children and parents are legal and $n>m$, as $P>1$. This proves the criterion. In particular fixing finite exact $2,3,5$ valuations by congruences cannot repair a failed line test.

On an entire two-coordinate residue class there is an even simpler obstruction. Fix any finite list with every $\Delta\ne0$. For each take a fresh inert prime avoiding $2P\Delta$ and the class modulus, solve $P^2N(z)=-\Delta+\ell\bmod\ell^2$ as in Section 1, then combine. No such list works on the class. This argument allows arbitrary methods of producing the parent squares.

### Exact success at unbounded scale and gap

For either ordering, take any $h\ge1$ and any positive multiple $d$ of the order of $q$ modulo $P^2$. Set
$$
x=(q^d-1)/(2P^2),\quad m=2+x^2+t^2,\quad n=P^2m+1 .
$$
Since $q$ is odd and $P^2$ is odd, $x$ is a positive integer. Both child exponents are zero, and
$$
n=P^2+q^d+P^2\big((x-1)^2+t^2\big).
$$
Here $P^2$ is the actual $p$-power. This is a strictly decreasing one-step descent read from $n$ to $m$, with nonzero correction $P^2(1-2x)$ and a genuine terminal witness. Along the free $t$ coordinate the line test gives $K=P^2(x-1)^2$. Membership in the quadratic family is essential.

### Auxiliary prime fact for lines

For completeness we give a proof for either sign of nonsquare $K$. Omit primes dividing $2K$. For $s>1$ write $Z=\log(1/(s-1))$ and use $s\downarrow1$. Euler products and comparison of $\zeta(s)$ with its integral give $\sum_p p^{-s}=Z+O(1)$. Both $\chi_4$ and $\psi(p)=(K/p)$ extend, away from the omitted primes, to nonprincipal real Dirichlet characters. For the latter, remove squares from $K$ and use quadratic reciprocity. Each remaining odd prime factor $r$ contributes $(p/r)$ times a sign depending only on $p\bmod4$, so varying one component by CRT proves nonprincipality. For squarefree part $-1,2,-2$ use the signs modulo 8. Equivalently the reciprocity step follows by reducing $a,2a,\ldots,((p-1)/2)a$ to signed least residues. Multiplying gives $(a/p)=(-1)^{\#\text{negative}}$. For odd positive $a$ summing modulo 2 gives the same exponent parity as $\sum_{j\le(p-1)/2}\lfloor ja/p\rfloor$. For distinct odd primes the two floor sums count the two sides of the diagonal of the half-size rectangle. For $a=2$ count $j>p/4$ directly. Bounded partial sums of either nonprincipal character $\xi$ bound its Dirichlet series from above, hence $\sum_p\xi(p)p^{-s}\le O_K(1)$ by taking the log of the positive Euler product.

Let $G$ consist of the remaining primes modulo which $-K$ is a square. We show $\sum_{p\in G}p^{-s}\ge Z/2-O_K(1)$. For $Y$ large take coprime positive pairs $x,y$ in a rectangle of fixed shape with
$$
\sqrt Y/3<x<\sqrt Y/2,\qquad 0<y<\sqrt Y/(10\sqrt{|K|+1}),\qquad
(x,y)=(1,0)\bmod 2|K|.
$$
There are $\gg_K Y$ such pairs. Excluding common divisors $j\ge2$ coprime to $2K$ costs at most the original area main term times $\sum_{j\ge2}j^{-2}<1$, plus $O_K(\sqrt Y\log Y)$ from endpoint errors. Now $m=x^2+Ky^2$ lies between $Y/11$ and $Y$, is coprime to $2K$, and $x/y\bmod m$ is a root of $-K$. Equal $m$ and root force equal pairs, since their determinant is divisible by $m$ and smaller in magnitude, and the pairs are primitive. Thus summing the number of roots over $m\le Y$ coprime to $2K$ gives $\gg_K Y$. Partial summation gives a lower bound $\gg_K 1/(s-1)$ on its Dirichlet series. Each prime in $G$ has two roots at every positive power by simple lifting, and the others have none. The series is therefore $\prod_{p\in G}(1+p^{-s})/(1-p^{-s})$, proving the bound.

Away from omitted primes $2{\bf1}_G=1+\chi_4\psi$. Hence $\sum_p\chi_4(p)\psi(p)p^{-s}\ge-O_K(1)$. Expand $(1-\chi_4)(1-\psi)/4$ to see that inert primes in $G$ have sum of $p^{-s}$ at least $Z/4-O_K(1)$. In particular infinitely many are available.

## 3. Consequence for full descents, including all legal gaps

Consider finite chains of actual witnesses starting at a certified residual $\le Y$, with strictly increasing targets at most $X$. Each step uses the displayed rescaling of Section 2. The witness may be reoriented arbitrarily at fixed norm. The next step uses the preceding residual. Homogeneous steps ($\Delta=0$) are unlimited. For a nonzero correction require a guarantee on some progression on a line through the actual child, as in the single-replacement criterion, with $|v|\le H_0$, $1\le H_0\le\sqrt X$. Neither a formula nor a bound on the progression step is assumed. Allow at most $J$ candidate carries per fixed scale and exponent data over the window, $J\ge1$. This includes arbitrary $|b|\le C P^2$ with $P^2\mid R$ for fixed $C$ and $J\le 2\lceil C\rceil+1$, since then $b=q^d\bmod P^2$. Any fixed carry works without the divisibility restriction.

The number of possible final targets is
$$
O_\epsilon\bigl(X^\epsilon(1+Y+JH_0\sqrt X)\bigr).
$$
In particular with $J=X^{o(1)},\,Y\le X^{1-\eta},\, H_0\le X^{1/2-\eta}$ for any fixed $0<\eta<1/2$, this misses relative density one of every fixed positive-density progression. The exponent changes and directions can all depend on the target. One may also use the estimate if **only the last** nonzero correction obeys the line and carry requirements.

Indeed for the last nonzero correction fix the scale, shifts, carry and direction. The line criterion requires
$$
(k-Pu)(k+Pu)=D\Delta\ne0.
$$
There are $O_\epsilon(X^\epsilon)$ possible $u$ by signed divisor counting, as $P^2\le X$, $|b|\le X+X^2$ and $D\le X$. The divisor estimate follows by bounding $a+1\le p^{\epsilon a}$ for large primes and absorbing a constant per remaining prime. For each $u$ the lattice line in $|z|\le\sqrt X$ has at most $1+2\sqrt X/|v|$ points by primitivity. Summing over dyadic lengths of $v$ costs $O(H_0^2+H_0\sqrt X)$. Each point fixes one target of that step. All exponent and scale choices cost powers of $\log X$. Any subsequent homogeneous steps simply multiply this residual by $9^j25^k$ and add the final shift, again only polylogarithmically many outcomes, including zero residual separately. With no correction, start directly from the at most $1+\lfloor Y\rfloor$ possible residuals. Absorb logarithms by using a smaller initial epsilon.

The size restriction has arithmetic meaning. Given any one success $N(w)=P^2N(z)+\Delta$ with $\Delta\ne0$, take a primitive perpendicular to $w-Pz$. Then $w+Ptv$ and $z+tv$ already give a line identity, possibly with $|v|$ of order $\sqrt X$ or larger. An unrestricted direction selector need not be easier than finding the output itself.

Section 1 rules out forcing large pure extraction. Sections 2–3 address changing the residual, in contrast to the finite affine map count in CORE-X70 and the short same-target offset count in CORE-X95. These conclusions leave open a small-content norm at a prescribed target or a way to choose a sufficiently general compensated path to one. They do not exclude a different child witness, a change of residual between steps by a new argument, or arbitrary pointwise transfers.

## 4. Exact replay on one constructed target

This finite instance uses its own threshold and exponent cutoffs. It illustrates the construction without needing the asymptotic constants. The box contains all legal pairs by the two strict upper bounds on $n$. The modular join tests the 13 divisors $w_i$ (some tests can be redundant) for $B=455625$ since $3^{11}<B<3^{12}$. It imposes valuation one by avoiding the unique zero lift, which is sufficient in place of prescribing the digit 1. No norm decision is based on the absence of a witness.

Run the following block with Python 3.8 or later.

```python
from math import isqrt
from hashlib import sha256

def v(r, p):
    assert r
    a = 0
    while r % p == 0:
        a += 1
        r //= p
    return a

B = 455625
U = [3**c for c in range(1025)]
V = [5**d for d in range(701)]
def labels(n):
    for i in range(13):
        w = 3**i
        while w < B:
            w *= 5
        cols = {}
        for d, f in enumerate(V):
            cols.setdefault(f % w, []).append(d)
        for c, g in enumerate(U):
            for d in cols.get((n-g) % w, ()):
                yield (c, d)

high = set(labels(311))
pins = {(2, j) for j in range(13)} | {(j, 2) for j in range(13)}
x, y, M = 1, 0, 4*3**12*5**9
p = 3
proof = {}
for A in sorted({U[c]+V[d] for c,d in high|pins}):
    while True:
        p += 4
        if (A-86) % p and all(p % j for j in range(2,isqrt(p)+1)):
            break
    b = (A-86)*pow(225,-1,p) % p
    a, h = next((j,k) for j in range(1,p) for k in range(p)
                if (j*j+k*k-b) % p == 0)
    if (86+225*(a*a+h*h)-A) % (p*p) == 0:
        a += p
    z = pow(M,-1,p*p)
    x += M*((a-x)*z % (p*p))
    y += M*((h-y)*z % (p*p))
    M *= p*p
    proof[A] = p

x += U[510] - U[510] % M
T = x*x+y*y
n = 86+225*T
assert 0 < M < U[509] and T % 60 == 1
assert U[1008]+V[565] < n < min(3*U[-1],5*V[-1])
assert n == 9*(6+25*T)+32 == 25*(4+9*T)-14
assert n == U[4]+V[1]+(15*x)**2+(15*y)**2
assert n % 13500 == 311 and n % 2 == 1
assert set(labels(n)) == high
good = []
for c,d in sorted(high|pins):
    A = U[c]+V[d]
    r = n-A
    assert r > 0 and v(r,proof[A]) == 1
    a,b = v(r,3),v(r,5)
    if (c,d) in high:
        assert 3**a*5**b >= B
        if a%2 == b%2 == 0 and r%4 == 1:
            good.append((c,d,a,b))
assert [proof[U[c]+V[d]] for c,d,a,b in good] == [307,379,419,431]
for p,q,h,d in [(3,5,1,6),(5,3,1,20),(3,5,2,54),(5,3,2,500)]:
    C = p**(2*h)
    u,rem = divmod(q**d-1,2*C)
    assert not rem and u > 0
    t = 7
    m = 2+u*u+t*t
    assert m < C*m+1 == C+q**d+C*((u-1)**2+t*t)
print(len(high),len(pins),len(proof),n.bit_length(),good)
print(sha256(str(n).encode()).hexdigest())
```

Expected output, with tuples $(c,d,v_3,v_5)$ and SHA-256 of the decimal target without a newline

```text
16 25 41 1625 [(508, 79, 8, 4), (508, 565, 6, 4), (1008, 79, 8, 4), (1008, 565, 6, 4)]
a9fe8019ba216e2777f337ca0a41ede058b427329e77064217c888f41dc0c53d
```

The four valuation-one witnesses in this order are 307, 379, 419 and 431. The 16 threshold cells and 25 pinned cells are disjoint here. The represented parent at $(4,1)$ is outside both sets.
