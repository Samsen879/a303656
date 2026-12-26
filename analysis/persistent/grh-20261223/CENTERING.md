# 把剩余量写成一阶分裂误差的带符号和

## 1. 每个奇数模数只出现一个候选（P-GRH-48 · PROVED）

这里的分裂函数 $\Theta_{m,u,v}(X)$ 按 [SPLIT §1](SPLIT.md) 定义为 $X<p\le2X$ 内惰性素数满足
$m\mid(p-1)/2,\ u\mid(p-1)/(2h_p),\ v\mid(p-1)/(2g_p)$ 的 $\log p$ 之和。$m$ 为正奇数，$u,v\mid m$，固定轴序为 9、25。其主项系数 $1/(2uv\varphi(m))$ 来自 [SPLIT §2](SPLIT.md) 的精确次数。以下只做代数恒等变换，不用 GRH，也不声称单次误差小。

取任意奇数 $M\ge3$，令 $N=2M+1,\ J(M)=M/\varphi(M)$。定义
$$
        \Delta_{M,u,v}=\Theta_{M,u,v}(2M)-J(M)/(uv).
$$
在 $2M<p\le4M$ 这一窗内，满足 $M\mid(p-1)/2$ 的唯一**候选**是 $N$。它可能为合数。若为素数则必惰性。给 $D\mid M$，写 $C=M/D$，给 $i,l\mid D,\ (i,l)=1$。当前假想的两阶、共同阶、缺阶积为
$$
           h=D/i,\quad g=D/l,\quad [h,g]=D,\qquad k=il .
$$
所有数都在 $M$ 的约数上取，**包含 $C$ 与 $D$ 不互素**的情形。记 $X_{M,D,i,l}$ 为 $N$ 是素数且两阶恰为上述值的指示。则有
$$
 \boxed{\quad X_{M,D,i,l}
    =\frac1{\log N}
       \sum_{\substack{a\mid D/i\\b\mid D/l}}
          \mu(a)\mu(b)\Theta_{M,Cia,Clb}(2M).\quad}                  \tag{188}
$$
当 $N$ 为素数时，第一轴要求 $Ci\mid M/h_N$，随后在 $(M/h_N)/(Ci)$ 的全部正因子上求 $\mu$ 之和。只有 $Ci=M/h_N$ 留下。第二轴相同。合数时每个 $\Theta$ 都是 0。

把 $\Theta$ 换为主项得到
$$
 \boxed{\quad \nu_{M,D,i,l}
   =\frac{J(M)}{\log N}\frac{\varphi(D/i)\varphi(D/l)}{M^2}.\quad}     \tag{189}
$$
这是因为 $\sum_{a\mid D/i}\mu(a)/(ia)=\varphi(D/i)/D$。在一个 $M$ 的所有 $D,i,l$ 上总和为 $J(M)/\log N$，由 $(h,g)$ 在全部 $M$ 的约数对上恰取一次及 $\sum_{h\mid M}\varphi(h)=M$。后式按与 $M$ 的 gcd 分类 $1,\ldots,M$ 即得。

### 1.1 对任意算术权的精确展开

取任意依赖 $M,D,i,l$ 的实数 $W$，也可依赖 [CAPPED (183)](CAPPED.md) 的有限向量 $t$，必须在给定参数下指定。各 $M$ 先做有限和。则
$$
 \begin{split}
  \mathscr D_M(W)
   &:=\sum_{D,i,l} W(M,D,i,l)\,(X_{M,D,i,l}-\nu_{M,D,i,l})\\
   &=\frac1{\log(2M+1)}
      \sum_{D,i,l}W(M,D,i,l)
        \sum_{\substack{a\mid D/i\\b\mid D/l}}
           \mu(a)\mu(b)\,\Delta_{M,Cia,Clb}.
 \end{split}                                                       \tag{190}
$$
如需只对 $u,v\mid M$ 求和，令 $B(x,y)$ 等于对应 $h=M/x,\ g=M/y$ 的 $W$。则 $\Delta_{M,u,v}$ 的系数在除以 $\log N$ 前为
$$
       \sum_{x\mid u,\ y\mid v}\mu(u/x)\mu(v/y)\,B(x,y).
$$
这是一套带符号权。即使 $W\ge0$，系数仍可能有两种符号。这里的窗口并不满足小模数条件，$m=M$ 与窗口左端同阶；逐项用 (3) 允许的误差比 $\Theta$ 本身的平凡上界还大。只按递增的 $M$ 作有限截断，不交换无穷带符号和。$W$ 中可把已另行计价的目标类型及真标签对应形状置零。

## 2. 主项的一个可相加上界

全篇以下只取 $M\ge2^{37}$，$D>300001$。写 $r=D/q^{v_q(D)},\ q=P^+(D)$，$d_D=\kappa_q I(r)/D$。若检验权满足
$$
      0\le W(M,D,i,l)\le d_D S_D(t)
          \left(1+\frac{41}{16} D^{-1/3}(il)^{2/3}\right),
$$
在其它 $D$ 上取零，则在任意一组 $G$ 有
$$
 \sum_{\substack{M,D,i,l\\q\in G}}W(M,D,i,l)\nu_{M,D,i,l}
        \le\sum_{D:\,q\in G} d_D S_D(t)\,\mathcal B(D)
        \le |t|_G \, \|T(\mathcal B)\|_{\mathcal J,G}.             \tag{191}
$$
这里 $T$ 和 $\mathcal J$ 如 [DIFFERENCE §1](DIFFERENCE.md)。用 [UNIFORM (173)](UNIFORM.md) 封顶的每一种 (183) 都满足要求，取各类型最大值后仍满足。

具体地，给每个奇素数 $\ell$ 和 $a\ge1$ 置
$$
 \begin{split}
 s_\ell&=1+1/\ell,\qquad S(D)=\prod_{\ell\mid D}s_\ell,\\
 m_\ell(1)&=s_\ell+2(\ell^{2/3}-1)/\ell,\qquad
 m_\ell(a)=s_\ell+2(\ell^{2/3}+\ell^{1/3})/\ell\quad(a\ge2),\\
 R(D)&=\prod_{\ell^a\Vert D}m_\ell(a),\quad
 U(D)=\frac{38\min(1,D/2^{37})}{\max(38,1+\log_2 D)},\\
 \mathcal B(D)&=\frac{1.332}{38\log 2}
             \left(S(D)U(D)+\frac{41R(D)}{16\cdot5159}\right).
 \end{split}                                                       \tag{192}
$$
$S(D)$ 是乘法函数，区别于 $S_D(t)$。右边扩到所有奇数 $D>1$，低段也计。

### 2.1 缺阶权的精确概率

在 (189) 中固定 $M,D$。按 $i,l$ 求和的权是
$$
       \frac{J(M)G(D)}{C^2\log N},\qquad
       G(D)=\prod_{\ell\mid D}(1-\ell^{-2}).
$$
由 CRT，在阶 $D$ 的形式循环群中均匀取两个独立元素，在局部 $\ell^a$ 至少一个满阶的比例为 $1-\ell^{-2}$。阶恰为 $D/i$ 的元素有 $\varphi(D/i)$ 个，因此这只是对**主项中的整数**计数。条件于共同生成，$k=il$ 在各局部独立，对 $1\le v\le a$ 有
$$
             \Pr(\ell^v\mid k)=2/(\ell^{v-1}(\ell+1)).
$$
故 $\ell^{2v_\ell(k)/3}$ 的期望为
$$
       1+\frac{2(\ell^{2/3}-1)}{\ell+1}
                  \sum_{v=0}^{a-1}\ell^{-v/3}.
$$
乘 $s_\ell$ 后，$a=1$ 恰为 $m_\ell(1)$，$a\ge2$ 放成无穷几何和即得 $m_\ell(a)$。由 $J(CD)\le J(C)J(D)$ 及 $J(D)G(D)=S(D)$ 可同时对两种权求和。这里没有对真素数上的两阶作独立性假设。

### 2.2 奇数 C 的尾部

对实数 $x>0$ 有
$$
           \sum_{C\text{ 奇},\ C\ge x}\frac{J(C)}{C^2}
                             \le1.332\min(1,1/x).                 \tag{193}
$$
当 $x\le1$，全和等于
$$
 \left(\sum_{n\ {\rm odd}\ge1}n^{-2}\right)
       \prod_{\ell>2}\left(1+\frac1{(\ell-1)(\ell^2-1)}\right).
$$
按 $J(C)=\sum_{d\mid C}\mu^2(d)/\varphi(d)$ 即得。第一因子取到 201 再加 $1/402$，小于 1.234。第二因子取素数到 101，再乘 $\exp(1/20000)$，因 $\sum_{n\ge102}(n-1)^{-3}\le1/20000$。有理核验乘积小于 1.332。

当 $x>1$，仍展开 $J(C)$。任意 $y>0$，$y\sum_{n\ {\rm odd}\ge y} n^{-2}\le1.234$，且 $y>1$ 时至多 $5/6$，因从首个合格奇数 $v\ge3$ 起积分得 $1/v+1/2$。故 $x$ 倍左边至多
$$
          \frac56+1.234\sum_{d\ {\rm odd}>1}\frac{\mu^2(d)}{d\varphi(d)}
                      \le\frac56+1.234(e/2-1)<1.332
$$
（[PRICE §1.2](PRICE.md) 的初等 Euler 乘积）。取 $x=2^{37}/D$，用 $\log N\ge(\log 2)\max(38,1+\log_2 D)$，以及
$\min(1,D/2^{37}) D^{-1/3}\le 2^{-37/3}<1/5159$ 即得 (192)。将 $S_D(t)$ 展开并用加权 Cauchy 得 (191)。

## 3. 检查

本目录运行 `python3 -I -B -S code/centering.py`。枚举 $3\le M\le3101$ 奇数及另外 5 个指定模数，在每个 $M$ 上枚举全部 $D,i,l$。用 fibrekit 取得真阶，以模幂单独判断所有两轴分裂测试。含 413 个素数候选、56,251 组两阶。每组 (188)、每个模数的 (189) 归一、有限约数权的 (190) 两式、每个局部缺阶概率逐项核对，合并系数后有 20,736 个负项和 19,269 个正项。另用 `python3 -I -B -S code/mainterm.py` 核常数 (193) 和 (192) 的取整，完整递推另见 [MAIN](MAIN.md)。
