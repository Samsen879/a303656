# Bound the genuine coprime positive hit measure across both prime regimes

Follows [#822](https://github.com/Samsen879/a303656/pull/822) and [#825](https://github.com/Samsen879/a303656/pull/825). The normalized positive hit measure has bounded density at fixed endpoint cutoff. This is not a positive main coefficient or cancellation of the empty-line reference. The lower-sieve obstruction applies to the stated direct BV modulus construction.

**短线区的占线正贡献有无条件的正确尺度上界。** 在 \(g=1\) 的互素层，每个原生 dyadic 素数箱的归一化真实命中权是 \(O_\delta(L^{-2})\)，包括此前长线筛够不到的 \(pq<X\) 区域。与长线结果合并，原正命中测度在对数素数坐标中的任意弱极限都有有界密度。它不能集中在 \(pq\asymp X\) 的收缩边界层。我还核对了一个下界瓶颈：直接在源素数进程上使用 Bombieri–Vinogradov，再用半维下界筛认证目标商，在指定短线矩形中即使按最乐观的水平计算，筛参数也至多 \(5/9\)。尚未得到抵消空线负主项所需的正首项，#553 的 \(\pi/2\) 上界未变。

## 短线正命中上界

沿用 #553 的原生有序标签和原活跃窗。令 \(X=432Z,\ L=\log X,\ M=L^2/(\log3\log5)\)，\(h=(t-s)/4>0\)。真实等式为 \(qm-pk=h\)，两轴仍用 \(b(k)b(m)\log p\log q/L^2\)，并保留 \(g=(k,m)=1\)。源素数在原 \(X^{2/3}<p\le X^{3/4}\) 带，目标素数在固定中段 \(X^\delta<q\le X^{1-\delta}\)。取 dyadic 箱 \(p\in[P,2P)\)、\(q\in[U,2U)\)，先考虑 \(U\le X^{1/2}\)。 [#553 的真实标签、乘数和窗口](https://github.com/Samsen879/a303656/pull/553/files)

固定实际源商 \(k\) 和目标素数 \(q\)。若 \(q\mid k\)，则真实等式强制 \(q\mid h\)。因 \(q>X^\delta\)，逐标签对只有 \(O_\delta(1)\) 枚这种 \(q\)，各自只读 \(O(X/q)\) 个源位置，总成本有幂节省。其余情形由 \(q\nmid k\) 唯一决定
\[
p_0\equiv-h\bar k\pmod q,\qquad
p=p_0+qv,\qquad
m=m_0+kv,\qquad m_0=(p_0k+h)/q .
\]
原素数箱、源窗及目标窗给出 \(v\) 的字面截断。上界所用区间长度至多 \(O(P/U)\)，且 \(\log(P/U)\gg L\)。

在 \(\ell\nmid qkh\) 处，模 \(\ell\) 的素性根与仿射商根分离。对分裂素数只筛素性根；对惯性素数另筛商的赋值恰为 \(1\) 的类。这些禁用比例分别为 \(1/\ell\) 和 \(2/\ell-1/\ell^2\)。取物理筛水平 \(\asymp\sqrt{P/U}\)，素数 \(p\) 本身均大于该水平。对分母只保留根基至多 \((P/U)^{1/4}\) 的项，允许每个局部模数至 \(\ell^2\)，得到维数 \(3/2\) 的分母。坏行的删除损失由
\[
\mathscr D(qkh)=\prod_{\substack{\ell\mid qkh\\\ell\ge7}}(1+C/\ell)
\]
控制。因此，**同一真实窗口**里 \(p\) 为素数且 \(b(m)=1\) 的命中数至多
\[
\ll_\delta \frac{P}{U L^{3/2}}\mathscr D(qkh).
\]
筛只在取上界时放宽，实际 \(b(m)\) 的每个命中都保留。 [Nowak 的素数幂筛与非负分母比较](https://arxiv.org/pdf/math/0410010)

源商的真实 Boolean 和满足
\[
\sum_{k\le X/P}b(k)\mathscr D(k)\ll X/(P\sqrt L).
\]
展开平方自由除子权即可：惯性除子在两平方数内强制变成平方，除去对应的两平方因子后使用 Landau 上界。目标每箱有 \(\sum_q\log q/(qL)\ll1/L\)。所以逐标签对、逐箱的原正命中权为
\[
\ll_\delta \frac{X}{L^3}\mathscr D(h)+O_\delta(X^{1-\delta}).
\]
按共享指数除子尾对真实标签平均，再乘 \(L/(2ZM^2)\)，得到 \(O_\delta(L^{-2})\)。这里没有改动原对数权，也没有把面板命中用于等式上界。 [Balog–Wooley 的 Landau 上界](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf) [#553 的真实共享差值平均](https://github.com/Samsen879/a303656/pull/553/files)

## 得到的缩减与下界瓶颈

当 \(U\ge X^{1/2}\)，上一轮的长线界接上，因为 \(PU\gg X^{7/6}\)。因此，对固定 \(\delta>0\)，整个目标中段都具有上述每箱 \(O_\delta(L^{-2})\) 上界。若 \(\mu_X\) 是把真实正命中权放在 \((\log p/L,\log q/L)\) 上所得的归一化测度，那么任意固定指数矩形 \(D\) 满足
\[
\mu_X(D)\ll_\delta
 \bigl(|D_\alpha|+L^{-1}\bigr)\bigl(|D_\beta|+L^{-1}\bigr)+o(1).
\]
所以任意弱极限均有有界密度。特别地，在固定短线矩形上，所缺的正补偿可以表述为该密度与上轮空线参考密度的比较。它不能来自一条被遗漏的窄指数边界。这仍是正项上界，尚未比较两个主项常数。

**直接 BV 下界路线的水平不足。** 一个自然方案是对 \(p=p_0+qv\) 使用素数进程分布，筛掉目标商 \(m\) 的惯性素因子，以得到真实 Boolean 下界。因 \(m\equiv1\bmod4\)，若筛到 \(\sqrt m\) 后没有惯性素因子，便可认证 \(m\) 完全没有惯性素因子。沿这个方案，对 \(m\) 的筛除子 \(d\) 要在源素数轴支付模数 \(qd\)。即使乐观地使用标准 BV 的全部 \(P^{1/2}\) 水平，商轴水平也只有 \(D\le P^{1/2}/q\)。在上轮矩形 \(2/3<\alpha\le7/10,\ 1/10<\beta\le1/5\) 上，筛至 \(\sqrt m\asymp X^{(1-\beta)/2}\) 时，
\[
s=\frac{\log D}{\log\sqrt m}
\le \frac{\alpha-2\beta}{1-\beta}+o(1)
\le \frac59+o(1).
\]
标准半维下界筛在 \(s\le1\) 时给零。这个计算只排除了直接用 \(qd\) 水平完成该下界的方案；它不排除利用真实标签平均提高水平，或直接处理有偶惯性赋值的目标商。 [Balog–Wooley，半维筛下界函数式 (1.5)](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

## 精确原生对照

在 \(X=442368,\ (s,t)=(32,368)\) 的真实窗，短线矩形中有下列命中：
\[
n=670468,\qquad (p,k,q,m)=(6701,25,13,12893).
\]
它的商进程为 \(p=6+13v,\ m=18+25v\)，实际 \(v=515\)。模 \(11^2\) 可直接看到两类去除互不相交，而模 \(7\) 处两根重合。以下复验保留原硬截止和两轴平方格条件：

```python
from math import gcd, isqrt

X,s,t,n = 442368,32,368,670468
p,k,q,m = 6701,25,13,12893
assert X<n<=2*X and n%432==4
assert 4*p*k+t == n == 4*q*m+s
assert X//4 < q*m <= X//2 and gcd(k,m)==1
assert X**2<p**3 and p**10<=X**7
assert X<q**10 and q**5<=X
assert all(z%4==1 and all(z%d for d in range(2,isqrt(z)+1))
           for z in (p,q))

def norm(z):
    return any(isqrt(z-a*a)**2==z-a*a for a in range(isqrt(z)+1))

assert norm(k) and norm(m)
v = (p-6)//13
assert p==6+13*v and m==18+25*v
for ell in (7,11):
    roots_p = {j for j in range(ell**2) if (6+13*j)%ell==0}
    roots_m = {j for j in range(ell**2)
               if (18+25*j)%ell==0 and (18+25*j)%ell**2!=0}
    print(v,ell,len(roots_p),len(roots_m),len(roots_p&roots_m))
```

```text
515 7 7 6 6
515 11 11 10 0
```

这轮将短线正贡献压到了正确的可加尺度，并定位了直接下界筛的定量缺口。补偿空线负主项的真实正首项仍待证明。
