# CORE-X246 · Two child lines and unbounded replacement exponents

A303656 remains unresolved. This note studies one step with one power pinned.
It uses the compensation question from [X241](https://github.com/Samsen879/a303656/pull/3986)
(head `55b0f8f9f8cbfcc2d6eb64b4dba8d85959b9d843`) and the
integration base `8f548b4f0b8222cc48808a6609aefc6d57b082e7`.
All assertions about failed targets below refer to that step only.

* Two fixed nonparallel lines give the **same** targets and the same smaller children. For one sequence exactly one exponent succeeds, and it tends to infinity. For another sequence the entire legal replacement list fails. Even the two child witnesses modulo arbitrary fixed powers of 2, 3 and 5 together cannot distinguish success from failure.
* Conversely, on any two prescribed nonparallel primitive integer directions one can force **two different unique exponents for line identities**, both arbitrarily large. A two-element list works everywhere on the union. Neither exponent alone works on progressions in both arms.
* For the positive construction, even a pointwise selector among **all** legal exponents must use the prescribed exponent outside a sparse set if the output is close to a rational rotation of the scaled child. This last restriction is absent from the first result.

## Setup and checks of the line criterion

Write $N(x,y)=x^2+y^2$, take $\{p,q\}=\{3,5\}$, $P=p^h$ with $h\ge1$, and let
$
m=N(z)+p^i+q^e,\qquad n=P^2m+b,\qquad R_d=n-p^{i+2h}-q^d .
$$
The exponents are nonnegative. A legal replacement has $R_d\ge0$.
For $z_0,v\in\mathbb Z^2$ with $v\ne0$ and $z=z_0+tv$, $t\in\mathbb Z$, put $D=N(v)$, $u=\det(v,z_0)$, $y=v\cdot z$.
Expansion gives
$$
D R_d=(Py)^2+K_d,\qquad K_d=P^2u^2+D(b+P^2q^e-q^d).
$$
For a fixed $d$, the X241 test is that $K_d$ be an integer square, including zero.
This is equivalent to a guarantee for all sufficiently large $t$ in some positive-step arithmetic progression. We include the argument below.

Take $P=3,q=5,i=e=0,d=1$. With $b=4,z=(t,1+2t)$ one gets
$D=5,u=1,K_1=49$ and $R_1=(4+3t)^2+(1+6t)^2$.
With $b=1,z=(t,0)$ one has $K_1=5$ and $R_1=9t^2+5$.
At $t=2$ this is $41=4^2+5^2$, whereas $t\equiv1\bmod49$ gives $R_1\equiv14\bmod49$ and $v_7(R_1)=1$.
For the boundary case $b=7,z=(t,1),d=2$ one gets $K_2=0$ and $R_2=9t^2$, including a legal zero at $t=0$.

## 1. An exact decision on two fixed lines with no output restriction

Use $P=5,q=3,i=e=0,b=-450$. The common point is $z_0=(7,6)$.
The two directions $v_1=(4,1)$ and $v_5=(8,19)$ are primitive, with determinant 68.
On arm $\lambda=1,5$ put
$$
z_\lambda=z_0+t_\lambda v_\lambda,\quad U=2+\lambda t_\lambda .
$$
For $U\equiv2\bmod5$ both parameters are integral. Equivalently, one common parameter $t$ gives $t_1=5t$ and $t_5=t$. Direct expansion on either line gives
$$
N(z_\lambda)=17(1+U^2),\quad m=19+17U^2,\quad
n=25+425U^2=25m-450>m,\quad R_d=425U^2-3^d.
$$
Here $D=17\lambda^2$, $u=\pm17\lambda$ and $K_d=-D3^d<0$ for **every** $d$.
Thus no individual exponent passes the line test. The two witnesses are for the same child and the pinned residual is independent of the witness. They do not give two independent trials.

Take $U=2r3^s$, with $r>0$, $3\nmid r$, $s\ge0$ and $r3^s\equiv1\bmod5$. Set $M=1700r^2$.
The following describes **all** successful replacements, where a norm is a sum of two integer squares.
$$
\{d\ge0:R_d\text{ is a norm}\}
=\{2s+j:j>0\text{ odd},\ 3^j<M,\ M-3^j\text{ is a norm}\}.
$$
Indeed $R_d=M9^s-3^d$ is always odd, excluding zero. For even $d$ any positive residual is 3 modulo 4. It has a prime $3\bmod4$ of odd valuation by factorization.
For odd $d<2s$, $v_3(R_d)=d$ exactly. Above $2s$ remove the square $9^s$.
This preserves norm status in both directions since 3 dividing a sum of two squares divides both coordinates.

For $r=1$ and $s\equiv0\bmod4$, **only $d=2s+1$ works**.
The three odd tail values are $1697=41^2+4^2$, $1673=7\cdot239$, and $1457=31\cdot47$.
For $r=61$ and $s\equiv0\bmod4$, **no legal $d$ works**.
Here $M=6325700$ lies between $3^{14}$ and $3^{15}$. The table supplies exact valuations for every remaining odd $j$. Each prime is $3\bmod4$ and the last row is nonzero.

| $j$ | 1 | 3 | 5 | 7 | 9 | 11 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\ell$ | 7 | 751 | 31 | 7 | 79 | 907 | 7 |
| $((M-3^j)/\ell)\bmod\ell$ | 6 | 162 | 5 | 2 | 33 | 430 | 5 |

The success and failure examples at $s=4$ give $n=11153725$ and $41502917725$, respectively.
Every target in this construction has the unpinned identity
$$
n=(20U-1)^2+(5U+4)^2+3^1+5^1.
$$
The failure therefore concerns the whole column with $5^2$ fixed. It cannot certify a counterexample.

### Agreement to arbitrary fixed local precision

For every $W=2^A3^B5^C$ with nonnegative exponents, there is a fixed joint class modulo $W$ of
$(t_1,t_5,z_1,z_5,m,n)$ containing two infinite sequences. On one of them no legal replacement works.
On the other a replacement works, but every successful exponent grows at least as fast as $2s+1$.

Use $r=61$, $s=4a$ for failure and $r=23$, $s=3+4b'$ for success.
For the latter $M=899300$ and $M-3=616^2+721^2$.
Impose $s\ge B$ in both sequences and require
$$
61\cdot81^a\equiv61,\qquad 621\cdot81^{b'}\equiv61
\pmod {2^{\max(A,4)}5^{C+1}} .
$$
Both admit progressions of nonnegative indices. Indeed $621-61=560$ is divisible by 80.
The powers of $81=1+80$ generate the residues equal to 1 modulo 16 in the 2-part and equal to 1 modulo 5 in the 5-part. Squaring raises the 2-depth by one, and taking fifth powers raises the 5-depth by one, by expansion. The two orders are coprime, so the exponents combine by CRT.
Thus $U$ agrees even modulo $5W$, which permits the division by 5 in $t_5=(U-2)/5$.
This also proves integrality on both arms. The two targets need only agree modulo $W$ across the success and failure sequences. Within each instance both arms give exactly the same $n$.

Consequently on these parameter progressions even an unrestricted pointwise exponent selector fails infinitely often on both arms.
To catch **just the successful subsequence** up to $t_1\le T$ requires $\gg_W\log T$ distinct exponents. Indeed $3^{12}<899300<3^{13}$, so the only possibilities are in $[2s+1,2s+11]$. Thin the progression of $s$ to a fixed step of at least 6 to make these intervals disjoint. The order of growth is sharp by legality.

More quantitatively, put $S=\lfloor\log_3((T+2)/122)\rfloor$ and $L=4\cdot 2^{\max(A-4,0)}5^C$.
If $B\le S/2$ and $L\le S/8$, the same claim gives $\gg S/L$ disjoint successful exponent intervals and $\gg S/L$ failed instances with both parameters at most $T$, with absolute constants.
Each congruence on $s$ has step $L$ by the order calculation. Take $S/2\le s\le S$ and retain every other successful index, giving step at least 8. This permits the local precision to grow.

## 2. Forcing two different exponents on a union of lines

Fix **any** two nonparallel primitive integer vectors $v_1,v_2$. Either ordering of $p,q$ and every scale $P=p^h$ work.
We can fix child exponents $i,e$, a common carry $b=O_{v_1,v_2}(P^2)$ and a period before choosing either replacement exponent.
For any sufficiently large, distinct multiples $E_1,E_2$ of that period there is an integer center $z_0$ with both properties below.

* On each entire arm $z_0+\mathbb Z v_j$, a fixed integral translation followed by scaling by $P$ works at $d_j=e+E_j$.
* This $d_j$ is the **only** exponent passing the line test on that arm. Every finite menu guaranteeing success on some progression in each arm must contain both exponents, even with adaptive choice and arbitrary output coordinates.

The center varies with the chosen pair. The two formulas agree on the parent integer at the intersection, where both shifts work.

### Construction for arbitrary directions

Set $D_j=N(v_j)$, $F=|\det(v_1,v_2)|$, $r=v_q(F)$, $B=q^r$, $A=2F/B$, $J=P^2 A^2$.
Choose $h_0>\max D_j$ so that
$$
C=1-Jh_0,\qquad G_j=C+JD_j
$$
satisfy $q\nmid G_1G_2$. This excludes at most two classes modulo the odd prime $q$, since $q\nmid J$, so one can take $h_0\le\max D_j+q$. Both $G_j$ and $C$ are negative.
Use $i=0,e=2r,b=B^2(C-P^2)$.

Choose each $E_j$ a large multiple of the order of $q$ modulo $J$.
Suppress the index for one arm, write $Q=q^E$ and put
$$
a=\frac{Q-C+JD}{2P^2A}=\frac{A}{2}\left(\frac{Q-1}{J}+h_0+D\right).
$$
Thus $F\mid Ba$. Solve the two equations $\det(v_j,z_0)=Ba_j$ by matrix inversion. Their determinant has magnitude $F$, so $z_0$ is integral.
Along either arm $N(z)\ge B^2 a^2/D$, which tends to infinity with $E$ uniformly in $t$. Thus $n>m$ everywhere for large choices.
Write $v^\perp=(-v_y,v_x)$. On the arm we have
$$
R_d=P^2N(z)+B^2 C-q^d,\qquad
R_{2r+E}=P^2N(z-ABv^\perp).
$$
Indeed $z\cdot v^\perp=Ba$ and $P^2(-2Aa+A^2D)=C-Q$.
Taking absolute values of the two coordinates gives a representation. In particular the correction is nonzero and division by $P^2$ is exact.

### Excluding every other exponent

Here $K_d=(PBa)^2+D(B^2C-q^d)$. For $d<2r$ the subtracted amount is positive and bounded independently of $E$, hence smaller than the gap to the preceding square.
For $d=2r+f$ remove the square $B^2$. We need
$$
k^2=(Pa)^2+D(C-q^f),\qquad k\ge0.
$$
At $f=E$ the root is $k_*=P(a-AD)>0$ and $2PAk_*=Q-G$.
If $f>E$, the product $(k_*-k)(k_*+k)=D(q^f-Q)$ is divisible by $Q$.
The factors are positive and their sum is prime to $q$ because $q\nmid G$. One must be divisible by $Q$, yet their sum $(Q-G)/(PA)$ is smaller than $Q$ for large $E$.

If $f<E$, then $k_*<k<Pa$. Write $l=k-k_*$ so $1\le l<PAD$.
Multiplying $(k-k_*)(k+k_*)=D(Q-q^f)$ by $PA$ gives
$$
q^f\mid l(PAl-G).
$$
The right side is positive and bounded independently of $E$. Hence $D(q^f-C)$ is bounded as well and cannot bridge the gap $2Pa-1$ to the preceding square. This proves uniqueness without placing a bound on $f$.

For example the **same directions** $(4,1),(8,19)$ as in Section 1 allow this construction with $P=3$, $q=5$, $b=-71080136$, $d_1=816$, $d_2=1632$. The center and the child data have changed.

### Smaller carry for directions of integral length

There is a useful refinement for $L_j=\sqrt{D_j}\in\mathbb Z$.
Keep $F,r,B,i,e$ as above, but take $b=B^2$, which is 1 if $q\nmid F$.

For each arm choose $E$ a sufficiently large multiple of the order of $q$ modulo $2P^2(F/B)$. Put
$$
Q=q^E,\qquad x_E=(Q-1)/(2P^2),\qquad d_j=2r+E .
$$
Use different $E$ on the two arms. Since $F\mid Bx_E$, the two equations
$\det(v_j,z_0)=L_j Bx_{E_j}$ have an integral solution by inversion.
On arm $j$, $a=(v_j\cdot z)/L_j$ is integral since its square is $N(z)-B^2x_E^2$.
Thus $a$ is affine with integer slope $L_j$. We have
$$
R_d=P^2a^2+H_d,\qquad
H_d=B^2\big((Px_E)^2+P^2+1\big)-q^d,\qquad K_d=L_j^2H_d.
$$
Here $C$ from the preceding construction is no longer used. At $d=2r+E$ the output is $(Pa,PB(x_E-1))$. Absolute values give nonnegative coordinates.
For $d<2r$, $H_d$ lies strictly between $(BPx_E)^2$ and the next square once $2BPx_E>B^2(P^2+1)$.
For $d\ge2r$ remove $B^2$ and apply the following uniqueness calculation.

#### Uniqueness for the smaller carry

Write $x=x_E$, $C=2P^2+1$, $g=q^{v_q(C)}$. It suffices that $x>C$ and either $g<P$ or $Q>4P^2 C^4$. Suppose
$$
k^2=(Px)^2+P^2+1-q^f,\qquad k\ge0.
$$
At $f=E$ the nonnegative root is $k_*=P(x-1)$, with $2Pk_*=Q-C$.

If $f<E$, then $k_*<k\le Px$ by the gap to the next square. Set $j=k-k_*$, so $1\le j\le P$.
Multiplying $(k-k_*)(k+k_*)=Q-q^f$ by $P$ gives
$q^f\mid j(C-Pj)$. The latter is positive and at most $PC$.
Consequently $|P^2+1-q^f|<2Px-1$. The only possible square is $(Px)^2$, impossible since $P^2+1$ is even and $q^f$ odd.

If $f>E$, then $0\le k<k_*$ and the positive factors $k_*\pm k$ have product $q^f-Q$.
Their sum $2k_*=(Q-C)/P$ has $q$-valuation $v_q(C)$.
One factor must be divisible by $Q/g$, since the smaller valuation is at most $v_q(C)$.
Both factors are $<Q/P$, so $g<P$ already rules this out.

For completeness assume $g\ge P$ and $Q>4P^2 C^4$.
Write that factor as $l Q/g$ with $1\le l<g/P$. The other is $((g-Pl)Q/g-C)/P>Q/(2Pg)$.
Hence $q^{f-E}>Q/(2Pg^2)>2Pg^2$. On multiplying out the product we find
$$
P g^2 q^{f-E}=l(g-Pl)Q+g(Pg-lC).
$$
The last term has magnitude $<2Pg^2$ and is divisible by $q^{\min(E,f-E)}>2Pg^2$.
It cannot vanish. Otherwise $C/g$ divides $P$ and is coprime to it, forcing $C=g$.
For $P=3^h$, $2P^2+1$ is prime to 5. For $P=5^h$, if $2P^2+1=3^j$, reduction modulo 5 gives $4\mid j$ whereas reduction modulo 8 gives $3^j\equiv3$, impossible.
This proves uniqueness for both orderings at arbitrarily large scale.

For instance $P=3,q=5$, $v_1=(1,0)$, $v_2=(3,4)$, $E_1=6,E_2=12$ give $x_6=868$, $x_{12}=13563368$ and $z_0=(-16953559,868)$.
At the intersection $n=2586808471679164$ has **both** lifts.
The line guarantee concerns a whole progression. At individual points additional exponents may work.

## 3. What survives fully adaptive exponents

Here the line data are fixed, including $P,i,e,b,z_0,v$.
Count $|t|\le T$ for which **some** legal $d$ with nonsquare $K_d$ has an integer output $w$ of norm $R_d$ such that
$$
|w-P O z|\le H
$$
for a rational orthogonal matrix $O$ of denominator at most $W$. All choices may depend on $t$. For $1\le H,W\le T$ the count is
$$
O_\epsilon\big(W^2(H+1)T^\epsilon\big).
$$
The implicit constant may depend on the line data. Thus in Section 2, if $W^2(H+1)\le T^{1-\eta}$ for a fixed $\eta>0$, the prescribed exponent is forced for such outputs outside $o(T)$ exceptions on each arm. It also suffices with some constant $H,W$ by the fixed translation above. For the smaller carry, rotate to the orthonormal basis $v_j/L_j,v_j^\perp/L_j$ and use the displayed affine output, changing the second coordinate by $-PB$. Here signed outputs are allowed. This gives a positive-density test on each arm for adaptive exponents under the indicated proximity constraint.

The argument refines the divisor method of [X86](https://github.com/Samsen879/a303656/pull/3911) by directly bounding the transverse coordinate.
Put $A=L O^T w$ with $1\le L\le W$ an integer clearing denominators, $s=v\cdot A$ and $k=\det(v,A)$.
Then $|k|\le L(P|u|+|v|H)$ and
$$
(LPy-s)(LPy+s)=k^2-L^2K_d\ne0 .
$$
For fixed $L,k,d$ the nonzero integer on the right is polynomially bounded in $T$ by legality. Each signed divisor fixes the other factor and hence $y=v\cdot z_0+Dt$, giving at most one $t$.
The divisor count is $O_\epsilon(T^\epsilon)$ by bounding $a+1\le p^{\delta a}$ for large primes and absorbing one constant per small prime.
There are $O(\log(2T))$ possible $d$. Summing over $k,L$ gives the bound after reducing the initial epsilon. No extra count for the matrices is needed. Without a proximity condition the estimate says nothing about arbitrary outputs. Section 1 handles those outputs for its specified sequences.

## 4. Referee argument for the progression test

If $K_d=k^2$, let $\omega(t)=Py(t)+ik$ in Gaussian notation. Its norm is $D R_d$.
A Gaussian divisor $\delta$ of $\omega(0)$ of norm $D$ exists. In the Euclidean ring $\mathbb Z[i]$, distribute the split prime exponents across the two conjugates, take half the required inert exponents (even since $D=N(v)$), and take the prescribed exponent at $1+i$. For $\omega(0)=0$ take $v$ itself in Gaussian notation. Because $\delta\mid D$, division of $\omega(t)=\omega(0)+PDt$ by $\delta$ is integral affine on the entire line, with norm $R_d$.

If $K=K_d$ is nonsquare, infinitely many primes $\ell\equiv3\bmod4$ admit a square root of $-K$ modulo $\ell$.
Avoid divisors of $2PDK$ and of the desired progression step. Then $(Py)^2+K$ has a simple root as a function of $t$ modulo $\ell$.
All but one lift modulo $\ell^2$ give $v_\ell(R_d)=1$.
For any finite list of nonsquares use distinct primes and CRT inside the progression. All those $R_d$ are positive for sufficiently large $t$ there and none can be a norm. This proves the finite-menu necessity used in Section 2.

Here are details of the auxiliary prime argument from X241, to make the dependency explicit.
Omit prime divisors of $2K$. Write $\chi=\chi_4$ and $\psi(p)=(K/p)$.
Both are nonprincipal real characters on the remaining primes. For $\psi$, quadratic reciprocity expresses the symbol using the odd prime factors of the squarefree part of $K$ and signs modulo 8. Varying one odd component by CRT proves nonprincipality, and squarefree parts $-1,2,-2$ follow directly from the signs modulo 8.
For real $\sigma\downarrow1$ write $Z=\log(1/(\sigma-1))$. The zeta Euler product gives $\sum_p p^{-\sigma}=Z+O_K(1)$.
Bounded character partial sums bound each of the two Dirichlet series from above. Taking logs of their positive Euler products therefore gives $\sum_p \xi(p)p^{-\sigma}\le O_K(1)$ for $\xi=\chi,\psi$.

For the lower bound on the product character, count roots of $-K$ modulo positive integers coprime to $2K$.
Their cumulative count through $Y$ is $\gg_K Y$. Indeed take coprime pairs
$$
\sqrt Y/3<x<\sqrt Y/2,\quad 0<y<\sqrt Y/(10\sqrt{|K|+1}),\quad (x,y)\equiv(1,0)\pmod{2|K|}.
$$
Excluding common divisors $j\ge2$ coprime to $2K$ costs at most a fraction $\sum_{j\ge2}j^{-2}<1$ of the area main term plus $O_K(\sqrt Y\log Y)$ from counting the two progressions for each $j\le\sqrt Y$.
Each pair supplies $m=x^2+Ky^2\in(Y/11,Y)$ and root $x/y\bmod m$ since $\gcd(y,m)=1$.
Equal $m$ and equal roots force the determinant to be a multiple of $m$ of magnitude less than $m$, hence zero. Primitivity and positivity force identical pairs.

By partial summation the root-count series is $\gg_K1/(\sigma-1)$.
By CRT and simple lifting its Euler factors are $(1+p^{-\sigma})/(1-p^{-\sigma})$ if $\chi(p)\psi(p)=1$, and 1 otherwise. On taking logs this gives $\sum_p\chi(p)\psi(p)p^{-\sigma}\ge -O_K(1)$.
Expanding $(1-\chi)(1-\psi)/4$ gives a sum over the desired primes of at least $Z/4-O_K(1)$, proving the assertion. No uniformity in $K$ is used.

## 5. Fixed-target gap and replay

There is no implication from an arbitrary prescribed $n$ to a certified child on the successful union, nor a rule ensuring that a different pinned column produces a norm when one column fails. The proximity bound cannot turn an unrestricted moving-exponent guarantee into a finite one.
A full counterexample would require eliminating zero and certifying an exact odd inert valuation in **every** positive cell at the same $n$.

Run the following Python 3 block without optimization. It checks the finite examples directly, including exact inert valuations for every failed legal replacement on the two $s=4$ targets, a positive tail witness when $r=23$, and the whole possible square range on representative lines, including examples with $q\mid F$ and with both lengths nonintegral.

```python
from math import gcd, isqrt

def norm(z):
    return sum(x*x for x in z)

def dot(v,z):
    return v[0]*z[0] + v[1]*z[1]

def det(v,z):
    return v[0]*z[1] - v[1]*z[0]

def val(x,p):
    assert x > 0
    a = 0
    while x % p == 0:
        x //= p
        a += 1
    return a

def witness(x):
    assert x > 0
    # Return an actual prime and the checked exact odd exponent.
    y,p = x,3
    while y % 2 == 0:
        y //= 2
    while p*p <= y:
        if y % p == 0:
            a = val(y,p)
            if p % 4 == 3 and a % 2:
                return p,a
            y //= p**a
        p += 2
    assert y % 4 == 3
    return y,1

def verify(x,p,a):
    assert p % 4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
    assert a % 2 and val(x,p) == a

for t in (-5,0,1,2,50):
    assert 9*(t*t+(1+2*t)**2)+8 == (4+3*t)**2+(1+6*t)**2
    assert 9*(t*t+1)+7+9-25 == 9*t*t
assert 9*2**2+5 == 4**2+5**2
verify(9+5,7,1)

def pair(r,s):
    U = 2*r*3**s
    n = 25 + 425*U**2
    data = [n]
    for L,v in [(1,(4,1)),(5,(8,19))]:
        t,rem = divmod(U-2,L)
        assert not rem
        z = (7+t*v[0],6+t*v[1])
        m = norm(z)+2
        assert m < n == 25*m-450
        assert 25*det(v,z)**2 == 425*norm(v)
        data.extend([t,*z,m])
    assert n == (20*U-1)**2+(5*U+4)**2+3+5
    return data

for r in (1,61):
    n = pair(r,4)[0]
    d = blocked = 0
    hits = []
    while 25+3**d <= n:
        R = n-25-3**d
        assert R > 0
        if r == 1 and d == 9:
            assert R == norm((81*41,81*4))
            hits.append(d)
        else:
            verify(R,*witness(R))
            blocked += 1
        d += 1
    print(n, d, blocked, hits)

for j,p,a in zip(range(1,14,2),[7,751,31,7,79,907,7],[6,162,5,2,33,430,5]):
    x = 1700*61**2-3**j
    verify(x,p,1)
    assert x//p % p == a
assert 1700*23**2-3 == norm((616,721))
W = 2**6 * 3**2 * 5**2
s = next(j for j in range(3,404,4) if (23*3**j-61) % (64*125) == 0)
assert all((x-y)%W == 0 for x,y in zip(pair(23,s),pair(61,400)))
print("matched",W,s,400)

for P,q,E,v in [(3,5,6,(3,4)), (9,5,54,(3,4)),
                 (5,3,20,(5,12)), (25,3,500,(5,12))]:
    F = v[1]
    r = val(F,q)
    B = q**r
    x = (q**E-1)//(2*P*P)
    y = (q**(2*E)-1)//(2*P*P)
    a,rem = divmod(v[0]*B*x-isqrt(norm(v))*B*y,F)
    assert not rem
    z0 = a,B*x
    ns = P*P*(norm(z0)+1+B**2)+B**2
    arm_hits = []
    for w,f,X in [((1,0),E,x),(v,2*E,y)]:
        L = isqrt(norm(w))
        assert L*L == norm(w) and gcd(*w) == 1
        assert det(w,z0) == L*B*X
        assert q**f-1 == 2*P*P*X and F % B == 0 and B*X % F == 0
        assert X > 2*P*P+1 and 2*B*P*X > B*B*(P*P+1)
        u,rem = divmod(dot(w,z0),L)
        assert not rem
        K0 = P**2*det(w,z0)**2 + norm(w)*B**2*(P**2+1)
        d,Q,hits = 0,1,[]
        while norm(w)*Q <= K0:
            K = K0-norm(w)*Q
            if isqrt(K)**2 == K:
                hits.append(d)
            d,Q = d+1,Q*q
        assert hits == [2*r+f]
        assert ns == P*P + q**hits[0] + norm((P*u,P*B*(X-1)))
        arm_hits.append(hits[0])
    if P == 3:
        assert z0 == (-16953559,868) and ns == 2586808471679164
    print(P,q,B,arm_hits)

def general(P,q,w,v,E):
    F = det(w,v)
    r = val(F,q)
    B = q**r
    A = 2*F//B
    J = P*P*A*A
    h = max(norm(w),norm(v))+1
    while any((1+J*(norm(z)-h)) % q == 0 for z in (w,v)):
        h += 1
    C = 1-J*h
    b = B*B*(C-P*P)
    out = []
    for z,f in [(w,E),(v,2*E)]:
        D,Q = norm(z),q**f
        assert Q%J == 1 and gcd(*z) == 1
        a,rem = divmod(Q-C+J*D,2*P*P*A)
        assert not rem and (B*a)%F == 0
        H = C+J*D
        M = P*D*A
        assert H < 0 and H%q and 0 < 2*P*(a-A*D) < Q
        assert 2*P*a-1 > D*(M*(abs(H)+P*A*M)-C)
        assert 2*P*B*a-1 > D*B*B*(1-C)
        out.append(B*a)
    j,k = out
    z0 = tuple((j*y-k*x)//F for x,y in zip(w,v))
    for z,f,u in [(w,E,j),(v,2*E,k)]:
        assert det(z,z0) == u
        D = norm(z)
        assert (P*P-1)*u*u > -b*D
        K0 = (P*u)**2+D*B*B*C
        e,l,hits = 0,1,[]
        while D*l <= K0:
            K = K0-D*l
            if isqrt(K)**2 == K:
                hits.append(e)
            e,l = e+1,l*q
        assert hits == [f+2*r]
        for t in (-9,0,7):
            x,y = (s+t*n for s,n in zip(z0,z))
            m = x*x+y*y+1+B*B
            n = P*P*m+b
            R = n-P*P-q**(f+2*r)
            assert n > m and R% (P*P) == 0
            assert R == P*P*norm((x+A*B*z[1],y-A*B*z[0]))
    print("directions",w,v,b,(E+2*r,2*E+2*r))

general(5,3,(1,1),(1,4),20)
general(3,5,(1,1),(1,6),18)
general(3,5,(4,1),(8,19),816)
```

Expected output

```text
11153725 15 14 [9]
41502917725 23 23 []
matched 14400 375 400
3 5 1 [6, 12]
9 5 1 [54, 108]
5 3 3 [22, 42]
25 3 3 [502, 1002]
directions (1, 1) (1, 4) -17316 (22, 42)
directions (1, 1) (1, 6) -35300 (20, 38)
directions (4, 1) (8, 19) -71080136 (816, 1632)
```
