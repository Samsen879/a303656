# Finite-slice transfer (conditional on the actual squared error)

### 有限切片引理

固定 $r\bmod216$。取有限模数 $q$，要求 $64\cdot27\mid q$，且 $q$ 含种子证书和截点 $Y$ 所用的所有惯性素数。设

- $V_X$ 是 #208 的实际归一化高斯平方表示计数。它为零恰好表示该整数没有所求表示。
- $D_{X,r}(q)=\mathbb E_{X,r}|V_X-\pi H_q|^2$，平均取在实际窗口 $X<n\le2X,\ n\equiv r\bmod216$。
- $\mathcal B_r$ 是冻结种子证书给出的终端零事件上界，$\mathcal J_r$ 是同一证书给出的截点逆矩 $\mathbb E_r(1/S_Y)$ 上界。
- $A(q)=\prod_{p\mid q,\ p\equiv1(4)}(1+1/[2(p-1)])$，并取 $\kappa=1/216$。

记实际切片大小为 $N_r>0$，$m=q/216$，$b=N_r\bmod m$。则
$
\boxed{
\Pr_{X,r}(V_X=0)
\le
\mathcal B_r+\frac{b(m-b)}{N_rm}
+3\left[
\frac{D_{X,r}(q)}{\pi^2}(2\mathcal J_r)^2
\left(\frac{A(q)}{\kappa}\right)^2
\right]^{1/5}.
}
$
中间项是实际切片模 $q$ 分布与均匀分布的**精确**总变差。对固定 $q$，连续的 $N_r$ 个商坐标使各模 $m$ 余类的次数仅相差一。 [#208 实际高斯转移](https://github.com/Samsen879/a303656/pull/208) · [#212 固定切片转移](https://github.com/Samsen879/a303656/pull/212) · [#222 二进细化](https://github.com/Samsen879/a303656/pull/222)

**惯性端。** 令 $S_A$ 为 $q$ 中所有高惯性素数行的有限存活质量，沿用种子选定后冻结的相位。有限行集含截点 $Y$，且 $S_A$ 是终端质量对该有限行集的条件期望。因而截点后的条件方差证书仍适用。给定 $S_Y=s>0$，若相对方差上界为 $a=\alpha+\beta/s$，条件 Cantelli 给出
$
\Pr(S_A\le t\mid\mathcal F_Y)
\le \frac{a}{a+(1-t/s)^2}\quad (0<t<s).
$
它比 $a/(1+a)$ 至多多 $2t/s$；当 $t\ge s$ 时，用 $1$ 作界也满足同一差额界。按原种子条件逆矩顺序取期望，得到 $\Pr_r(S_A\le t)\le\mathcal B_r+2t\mathcal J_r$。有限非分裂模型满足 $H_q^-\ge\kappa S_A$。这里用的是 #222 的有限二进细化，其中相位权重、保留的二进质量、两个低素数核给出 $1/108$，高惯性乘积 $\prod(1-p^{-2})\ge1/2$。

**分裂端。** 对分裂 $p\mid q$，模 $p^j$ 的范数核等价于乘积核。单位目标的核恰为 $1-1/p$；非单位目标至少为 $2(1-1/p)$。后者在 $j\ge2$ 时由第一因子赋值为 $0,1$ 的两部分给出，在 $j=1$ 时由零目标的直接计数给出。因此对均匀目标 $U$，
$
\mathbb E\,\nu_{p^j}(U)^{-1}\le1+\frac1{2(p-1)}.
$
给定全部非分裂坐标，在 $H_q^->0$ 的纤维上，$H_q/H_q^-$ 是分裂核乘积对一份重新加权的**共同指数**分布的平均。先用凸性 $x\mapsto1/x$，再积分独立的分裂目标，得到
$
\mathbb E\!\left[\frac{H_q^-}{H_q}\,\middle|\,\text{非分裂坐标}\right]\le A(q).
$
指数标签可以在各行任意相关。固定 $r\bmod216$ 只固定 2、3 的目标坐标，故不改变这一步的分裂目标分布。

于是对任意 $t,\tau>0$，实际例外比例至多为
$
\mathcal B_r+\mathrm{TV}_{q,r}
+2\mathcal J_rt+\frac{A(q)\tau}{\kappa t}
+\frac{D_{X,r}(q)}{\pi^2\tau^2}.
$
最后一项来自 $V_X=0,\ H_q>\tau$ 时的平方误差。将三个损失项取为相同大小，即得引理。


This lemma assumes q contains the full inert cutoff, all original seed rows, and the stated low prime powers. The small-window replay below checks the split moment and TV terms, not numerical bounds on the full actual squared error.
