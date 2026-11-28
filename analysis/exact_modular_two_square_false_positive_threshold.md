# Exact false-positive threshold for modular two-square tests

Let \(M\ge1\), \(E=v_2(M)\) and \(e_p=v_p(M)\) at each inert prime \(p\equiv3\bmod4\), with \(e_p=0\) at untested primes. Give \(p\) weight \(w_p=p^{2\lfloor e_p/2\rfloor+1}\), and let \(w_1<w_2\) be the two smallest weights, from distinct primes. The least positive integer that is a two-square residue modulo \(M\) but not an integer sum of two squares is exactly
\[
T(M)=\min(w_1w_2,\ 2^{\max(E-1,0)}w_1).
\]
If the full dyadic condition (the odd part is \(1\bmod4\)) is also imposed, the answer is exactly \(w_1w_2\).

## Proof

At an odd inert prime, \(p\mid x^2+y^2\) forces \(p\mid x,y\). Consequently a tested odd valuation is excluded precisely if it is strictly smaller than \(e_p\). Every unit is a sum of two squares modulo \(p\) (the square set intersects a translate of its negative), and a nonzero coordinate gives an ordinary Hensel lift. Thus a hidden odd valuation at \(p\) contributes at least \(w_p\). At odd split primes every residue is represented, by using a square root of \(-1\) and writing the required value as a product of two linear factors.

An odd part is \(1\bmod4\) exactly when the number of distinct inert primes with odd valuation is even. If the bad positive integer has an even nonzero count, it is at least \(w_1w_2\). If its count is odd, its odd part is \(3\bmod4\). The dyadic test detects this exactly when \(v_2(r)+2\le E\): after the forced powers of four are canceled, two squares cannot be \(3\bmod4\), or \(6\bmod8\) in the odd-valuation case. Otherwise the residue modulo \(2^E\) is zero or \(2^{E-1}\), which is represented because \(2^j=N((1+i)^j)\). Therefore an undetected integer in the odd-count case is at least \(2^{\max(E-1,0)}w_1\). The displayed candidates attain their bounds, pass every prime-power test, and both fail the integral two-square criterion. Prime-power tests combine by CRT.

## Target-specific forest gate

For a fixed target \(n\) and a finite set \(\mathcal L\) of distinct actual labels \(w=3^c+5^d<n\), let \(B_i\) be rows whose positive remainder is rejected by the prime-power factor \(q_i\) of \(M\). For any forest on the tests,
\[
\left|\bigcup_i B_i\right|\ \le\ \sum_i |B_i|-\sum_{ij\in E(\mathcal F)}|B_i\cap B_j|.
\]
Indeed, a row rejected in \(d>0\) tests lies on at most \(d-1\) induced forest edges. If this upper bound is below \(|\mathcal L|\), and the maximal residual in \(\mathcal L\) is strictly below \(T(M)\), at least one residual is an actual integer norm. The inequality is a conditional certificate for a supplied target, not a proof that every target has such a forest or such a small panel.

For \(n=74,\ c\in\{1,2,3\},d\in\{1,2\}\), the tree on \(16,9,49\) loses at most 5 of the 6 labels and has maximal residual \(66<88=T(7056)\). The surviving residual 40 gives the exact representation \(74=2^2+6^2+3^2+5^2\). At the threshold itself \(77\bmod288\) is representable, but 77 has odd valuations at 7 and 11. This makes the strict comparison necessary.

```python
from math import isqrt

def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

P= [p for p in primes(100) if p%4==3]
def v_p(m,p):
    v=0
    while m%p==0: m//=p;v+=1
    return v

def threshold(m):
    a,b=sorted(p**(2*(v_p(m,p)//2)+1) for p in P)[:2]
    return min(a*b,2**max(v_p(m,2)-1,0)*a)

def twosq(n):
    return any((y:=isqrt(n-x*x))**2==n-x*x for x in range(isqrt(n)+1))

def classes(m):
    squares={x*x%m for x in range(m)}
    return {(x+y)%m for x in squares for y in squares}

for m in range(1,321):
    c=classes(m)
    T=threshold(m)
    assert next(n for n in range(1,T+1) if n%m in c and not twosq(n))==T

assert threshold(288)==77 and (2**2+19**2-77)%288==0 and not twosq(77)
n=74
W={3**c+5**d for c in (1,2,3) for d in (1,2)}
R={n-w for w in W}
B=[{r for r in R if r%m not in classes(m)} for m in (16,9,49)]
U=sum(map(len,B))-len(B[0]&B[1])-len(B[1]&B[2])
assert U==5<len(W)==6
assert max(R)==66<threshold(16*9*49)==88
assert R-set.union(*B)=={40}
assert n==2**2+6**2+3**2+5**2
print('PASS 320 moduli and exact target 74')
```
