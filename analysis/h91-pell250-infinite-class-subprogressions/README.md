# A protected-Pell sieve for infinitely many classes on two native subprogressions

**得到一个不设 \(D\) 上界的筛，并在整个冻结进程上排除了 \(D=4310\)。** 无限筛覆盖原指数 \(k\equiv178,277\bmod761\) 的两个子进程。\(D=4310\) 的排除覆盖所有 \(k\ge0\)，因此 [#1376](https://github.com/Samsen879/a303656/pull/1376) 的 \(D<4310\) 结论现在可包含端点 \(4310\)。原九正和全部 47 个负式已重跑，\(e=73\) 仍为 \(4259\cdot4017\bmod4259^2\)。尚无第十个正项。

### 一条覆盖无限多个允许 \(D\) 的筛

沿用 \(m=R+Mk,\ Z=w_{2m},\ X=50Z^2+9\)。联合平方类 \(D=2d_1d_2\) 的整数见证必须满足
\[
X=g(2d_1v^2+d_2w^2),\qquad \gcd(v,w)=1.
\]
原 Pell 关系要求每个 \(p\mid g\) 都为 \(1\bmod8\)。因此，**若 \(p\mid X,\ p\equiv3\bmod8,\ p\nmid D\)，就必有 \((-D/p)=1\)**。否则 \(p\nmid g\)，本原二元式 \(2d_1v^2+d_2w^2\) 却在模 \(p\) 等于零，矛盾。

对字面 \(p=1523\)，完整模周期给出
\[
p\mid X\quad\Longleftrightarrow\quad k\equiv178,277\pmod{761}.
\]
取任意素数 \(q\equiv439\bmod402072\)，并令 \(D=2q\)。这里 \(402072=\operatorname{lcm}(24,11,1523)\)。于是 \(q\equiv7\bmod24\)、\(q\equiv-1\bmod11\)，由互反律得到 \((11/q)=1\)，故 \(d_1=1,d_2=q\) 满足全部平方类筛选条件。另一方面，整个等差类都满足 \((-2q/1523)=-1\)。Dirichlet 定理保证其中有无限多个素数 \(q\)。

所以这两个实际子进程排除**无限多个允许 \(D\)**，与第二 Pell 单位或种子无关。旧控 \(q=439\) 给 \(D=878\)，另一个已核素数 \(q=402511\) 给 \(D=805022\)。\(D=805022\) 在其余原指数类上的状态仍未决。

### \(D=4310\) 的全进程验收

单位为 \(447591232079+6817779252\sqrt{4310}\)。约化界 \(K\le23899\) 内，12 个收敛分数给出唯一绝对种子 \((5449,83)\)。两个模门各自接受部分位置，但要求的第二轨道指数互斥：

| 模数 | 冻结 \(X\) | 第二轨道周期 | 允许指数投影到模 \(4\) |
|---:|---:|---:|---|
| \(7\) | \(2\) | \(8\) | \(\{1\}\) |
| \(17\) | \(9\) | \(16\) | \(\{2,3\}\) |

这排除了两个共轭种子及所有整数轨道指数。它与无限筛的覆盖范围不同，后者目前只覆盖所列两条原指数类。

### 标准库复验


The infinite D family is a statement on the two original Pell subprogressions only; the endpoint D=4310 is independently eliminated on the whole original progression.
