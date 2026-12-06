# Exact decic factor obstruction at the native H91 t=18 address

Extends #2562, whose five independent original denominator signs are all positive at this same address.



保留 $j=100,\ n=35100037+Lt$ 和 $L=4760034221002200000$。写 $s=\sqrt{10}$、$\varepsilon=3+s$，以及 $Z=x+ys=\gamma^{10}\varepsilon^n$。原坐标满足 $Z^{10}=a+5bs$。令
$$
P=x^2+10y^2,\qquad Q=2xy,\qquad
J_4=P^4+100P^2Q^2+500Q^4.
$$
取 $(Z^2)^5$ 的首分量得 **$a=PJ_4$**，且 $\gcd(P,J_4)=1$。这与先前拆分 $b/2$ 使用的是不同分母支持。同时，若 $p\mid J_4$，则 $Z/\bar Z$ 在模 $p$ 范数一群中恰有阶 $20$，由此得到 $p\equiv1$ 或 $19\pmod{40}$。

固定系数恰为 $F(0,1)=16\cdot5^5\cdot41K$，其中
$$
K=7064378102871885559206030166862370963245963058361726710758542303457502292611.
$$
整个原 $t$ 相位上，$J_4\equiv41\cdot35\pmod{41^2}$。令 $D_1=J_4/41$，则 $D_1\equiv1\pmod4,\ D_1\equiv1\pmod5$，而 $(D_1/41)=-1$。结合 $(41/K)=+1$，二次互反给出精确恒等式
$$
\operatorname{Jacobi}(F(0,1),D_1)=-\operatorname{Jacobi}(J_4,K).
$$
在字面 $t=18$，右边为 $-1$。因此存在一个 $p\mid D_1$，它在 $D_1$ 中赋值为奇，并且 $(F(0,1)/p)=-1$。由于 $p\mid a$ 且 $p\nmid b$，原四次式满足 $F(a,b)\equiv F(0,1)b^4\pmod p$，是非平方单位。这里排除的是**原有理纵坐标**。已知的 $41$ 处仍是真局部平方，$F\equiv31\cdot41^2\pmod{41^3}$。

若先从固定分子删掉 $41$，同一个 $D_1$ 的符号会变成 $+1$。这提供了一个字面反控，说明剥离已知公因子后仍须保留原系数的完整平方类。

令 $T_K=\operatorname{ord}(\varepsilon^L\bmod K)$。否决覆盖所有 $t\ge0$ 且 $t\equiv18\pmod{T_K}$，无高度上限。已证明 $T_K<2^{260}$，实际周期尚未算出，整个旧五符号相位仍不在本结论的量词内。孤立有理 $w_1$ 仍开放。


### Replay and the period bound

`parent_check.py` is the exact #2562 finite replay (SHA pinned inside the child driver). Run `python3 -I -B check.py`. The new check computes only moduli 20·41², 41³ and K, and independently proves the exact sign; no giant Pell integers are materialized. The period lies in the norm-one unit subgroup over Z/K: gcd(K,10)=1, so at p^e its size is p^(e-1)(p−χ_p(10)) for each p^e||K, by splitting/unramified lifting. The product is at most K∏(1+1/p) ≤ K(1+log K), which the replay bounds above by 2^260 using bit length. The order itself is not computed.

