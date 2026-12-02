# A certified near-quarter distribution on the actual H91 fixed-D fibre

Extends #2582. The probability is the natural density on this whole fixed D fibre, not conditional on all earlier Jacobi tests.

**On the actual fixed $D$ fibre, each of the four $K$-Jacobi sign pairs has frequency between $24.9211\%$ and $25.0789\%$.** The proof uses one certified prime divisor of $c$ and a directly verified cofactor annihilator. It does not require a prime factorization of the cofactor. The bound is relative to the whole fibre. The posterior frequency among the old five-gate survivors still depends on one unresolved clock overlap.

### Split-prime bound on the actual fibre

Keep $t=t_0+Dk$, $D=44609406249510973$, and the original $W_t=Z^2/31^{20}$, with first coordinate $z_t$. Write $c=qr$, where $q=3476550929$ is certified prime. The step $H^D$ has exact order $n_q=217284433$ modulo $q$, with $q-1=16n_q$. The checker verifies
$
(H^D)^M=1\bmod r,\qquad \gcd(M,n_q)=1,\qquad
\gcd\!\left(r,\operatorname{Re}(W_{t_0}^{20M})-1\right)=1
$
for the explicit $M$ in the inline replay. It also verifies $W_{t_0}^{4n_q}=-1\bmod q$. Since a zero of either $z$ or $h(z)=16z^4-20z^2+5$ forces $W^{20}=1$, neither Jacobi sign vanishes on this fibre. Freezing $k\bmod M$ holds the cofactor state fixed and leaves the **full** $q$-coset available by CRT.

On that split-prime coset, $W\mapsto-W^5$ is a permutation. The quotient class of $W_{t_0}$ has order eight, and its fourth power represents $-1$. Since $q\equiv1\bmod4$, the Chebyshev identity gives $S_{zh}=S_z$, where $S_f$ is the character sum over the coset. Pulling back by $W=W_{t_0}Y^{16}$, the double covers for $z$ and $h$ have genera $15$ and $63$, respectively. Their simple finite zeros number $32$ and $128$, and the poles have even order. The finite-field curve bound gives
$
|16S_z|\le30\sqrt q+2,\qquad
|16S_h|\le126\sqrt q+2.
$
Thus any sign-pair frequency differs from $1/4$ by at most $(186\sqrt q+6)/(4(q-1))<0.000789$. For a negative second sign, the two frequencies are exactly equal and the deviation is below $0.000535$. [Weil’s finite-field point-count bound](https://doi.org/10.1090/S0002-9904-1949-09219-4)

At $3$ and $15552907$, both signs are positive on this fibre. On each fixed $r$-state, its two signs merely select which pair is required at $q$. Averaging proves the same interval for the **whole $K$**. In particular, at most $25.0789\%$ of the fibre can pass the two necessary $K$ gates.



### Replay and remaining overlap

Run `python3 -I -B check.py` from this directory. It checks the exact prior file before using it, verifies the norm-one periods and no-zero assertions, and checks the directed rational guards. For each of the three character sums the conservative Hasse boundary correction is two: the poles at zero and infinity each have even order and contribute zero or two rational points instead of the one point in the trivial reference count. Conditioning on the old five Jacobi tests additionally requires the exact overlap of their clock with the 217284433-step prime component. No conditioned statement or rational ordinate is claimed here.
