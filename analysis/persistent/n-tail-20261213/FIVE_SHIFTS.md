# 五个平移和十二点法

由 [MORE_PAIRS (M1)](MORE_PAIRS.md)，要再降 $p/H$ 的要求，必须控制五移位中高类的总重。以下使用 [SHIFT_MOMENTS (W2)](SHIFT_MOMENTS.md) 的精确转置和 [CHARACTER (C2)](CHARACTER.md) 的双侧界。重点是把阶乘矩的二阶项消掉。只读协作者提出递推。全部常数和有效范围在本篇给出。

## 1. 五移位矩（P-NTAIL-305 · PROVED）

取
$$
 \begin{split}
   0<\sigma\le10^{-3},\qquad& \log f\ge4096/\sigma,\qquad
   H=f^a,\quad 2-\sigma/100\le a\le2+\sigma/100,\\
   p=Hf^\beta,\qquad &1/4+\sigma\le\beta\le1/3+\sigma .
 \end{split}                                                      \tag{F1}
$$
$H$ 是 $\mathbb F_p^\times$ 中子群 $A$ 的阶，$Q=(p-1)/H$。$L_s$ 记随全部 $K_s$ 个规范化移位类均匀选取的交数，类包含空类，见 (W2)。置
$$
 M_s=p(H/p)^s=f^{m_s},\qquad m_s=a-(s-1)\beta,\qquad
 w=(a+\beta)/2,\qquad C=10^{15}.
$$
此处 $M_s$ 不等于精确平均。结论是
$$
      \boxed{\qquad \mathbb E L_5(L_5-M_5)^4\le C^{10} M_5^3.\qquad} \tag{F2}
$$
其中 $m_5>0.66,\ m_5<1.01,\ w<1.17$。

### 1.1 两种矩的转换

下文 $2\le s\le5$，$1\le r\le6$。记
$$
        R_{s,r}=\frac{\mathbb E(L_s)_r}{M_s^r}-1,\qquad
        B_s=\frac{K_s}{p^{s-2}(p/H)^s}
             =(1-1/p)^s\prod_{i=2}^{s-1}(1-i/p).
$$
有 $1-20/p\le B_s\le1$。对 $r\ge3$，(W2) 给
$$
 B_s(1+R_{s,r})=B_{r-1}(1+R_{r-1,s+1}),\qquad
           |R_{s,r}|\le2|R_{r-1,s+1}|+100/p .                    \tag{F3}
$$
因为 $K_sM_s^r/B_s=p^{s+r-2}(p/H)^{-s(r-1)}$ 在转置下不变。由 (W2) 第一、二矩，
$$
           |R_{s,1}|,\ |R_{s,2}|\le100/H ;
$$
事实上对应的 $1+R$ 分别为 $(1-s/p)/(1-1/p)^s$ 和 $\prod_{i=1}^s(1-i/H)/B_s$。写 $X=L_s,\ M=M_s,\ Z=X-M$，有
$$
           |\mathbb EZ|\le100M/H,\qquad
         |\mathbb E Z^2-M|\le400 M^2/H,\qquad \mathbb E Z^2\le2M.
$$
最后用 $M/H\le f^{-\beta}$。对 $3\le r\le6$ 有
$$
     |R_{s,r}|\le10^{10}\left(H^{-1}+M^{-2}
                 +\sum_{i=3}^r|\mathbb E Z^i|/M^i\right).          \tag{F4}
$$
为说明常数，在 $\prod_{l=0}^{r-1}(M+Z-l)$ 中系数一范数至多 $(r+1)!<10^6$。常数部分先取 $M^r-\binom r2 M^{r-1}$，二次部分先取 $\binom r2 M^{r-2}Z^2$，取期望时 $\binom r2 M^{r-1}$ 精确抵消。余下常数次数至多 $r-2$，二次系数次数至多 $r-3$；一次系数次数至多 $r-1$。代入三个期望估计后除以 $M^r$，用 $M>1$ 即得 (F4)。

反向，对 $Z^j$（$j\le4$）或 $X Z^4$，将 $X^i$ 换成 $(X)_h$ 的线性组合，递推 $X(X)_h=(X)_{h+1}+h(X)_h$。所得 $M^u(X)_h$ 的系数一范数小于 $10^6$，$u+h$ 不超过原总次数。这也可直接按 $(X-M)^j$ 的系数和 $2^j$ 乘上第五次幂转阶乘的系数和 52 看出。形式上令各 $(X)_h$ 的均值为 $M^h$，则 $Z^3,Z^4,X Z^4$ 分别给
$$
                    M,\qquad M+3M^2,\qquad M+11M^2+3M^3.
$$
真实期望和各式的差至多 $10^6 M^{\text{原总次数}}\max_{1\le h\le\text{原总次数}}|R_{s,h}|$。

### 1.2 从两个、三个平移开始

对 $s=2,3$，(C2) 加上均值误差给 $|Z|\le4 f^w$，且 $w<m_3$。于是对 $s=2,\ i=3,\ldots,6$，
$$
    \frac{|\mathbb E Z^i|}{M_2^i}\le2\cdot4^{i-2} f^{w-2m_2}.
$$
因 $2m_2-w\ge a$，(F4) 给所有 $|R_{2,r}|\le C f^{-a}$。经 (F3)，对所有 $s$，
$$
       |R_{s,3}|\le C^2 f^{-a},\qquad
       |\mathbb E (L_s-M_s)^3|/M_s^3\le C^3(f^{-a}+M_s^{-2}).
$$

再取 $s=3$。对 $i=4,\ldots,6$ 把 $\mathbb E Z^2$ 留下，仅把其余 $i-2$ 个因子换成绝对上界，得
$$
    \frac{|\mathbb E Z^i|}{M_3^i}\le 2\cdot4^{i-2} f^{2w-3m_3}.
$$
记 $d=\min(a,2a-7\beta)$。这里 $3m_3-2w=2a-7\beta$，且 $2m_3\ge d$。故用 (F4) 得全部 $|R_{3,r}|\le C^4 f^{-d}$，再用 (F3) 得 $|R_{s,4}|\le C^5 f^{-d}$。

### 1.3 四移位处不再使用平方根作上确界

用 §1.1 的四次反向式，因 $2m_4\ge d$，有
$$
                 \mathbb E (L_4-M_4)^4/M_4^4\le C^6 f^{-d}.
$$
另用 [SHIFT_MOMENTS §1](SHIFT_MOMENTS.md)，取
$$
     J=\left\lfloor\min\big((H/2)^{1/7},1+(p/H-1)/4\big)\right\rfloor,\quad
                        I=J^4,\quad m=\lfloor I/4\rfloor .
$$
此处 $J\ge2$，三条条件依次由 $2J^7\le H$、$I\le H$ 和 $mI+3m(m-1)/2<I^2$ 成立。$m\ge I/5$。故 $L_4\le20 H/J^3\le2500\max(H^{4/7},M_4)$，用 $J\ge(2/3)(H/2)^{1/7}$ 或 $J\ge p/(5H)$，按哪个上界决定 $J$ 取用。置 $u=(3\beta-3a/7)_+$，则
$$
           |L_4-M_4|\le2501 f^u M_4 .
$$
将四阶期望留在原位，第五、第六阶至多各附加 $2501 f^u$ 和 $(2501 f^u)^2$ 倍的归一化代价。三阶仍用 §1.2。由 (F4)，
$$
            |R_{4,6}|\le C^8 f^{-d+2u}.
$$
指数的关键比较是
$$
         d-2u=\min(a,20a/7-13\beta)\ \ge\ 2m_5.
$$
第一支只需 $8\beta\ge a$，第二支等价于 $6a/7\ge5\beta$，都由 (F1) 保证。故对 $s=5$ 经 (F3) 得全部 $1\le r\le5$ 的 $|R_{5,r}|\le C^9/M_5^2$。代入 §1.1 的最后一个反向式，得到 (F2)。这里三阶必须保留有符号的期望，不能换成三阶绝对矩。

## 2. 十二点法（P-NTAIL-306 · PROVED）

设 $A,B$ 为 $\mathbb F_p^\times$ 的乘法子群，$|A|=H,\ |B|=f$。$E$ 是满足 $t-w\in cA$ 的 $w\in B$ 个数，$t,c\ne0$。则
$$
 \begin{split}
   &0<\sigma\le10^{-3},\qquad \log f\ge4096/\sigma,\qquad
       f^{2-\sigma/100}\le H\le f^{2+\sigma/100},\qquad
                        p\ge H f^{1/4+\sigma}\\
   &\hspace{35mm}\Longrightarrow\quad
                  \boxed{\ E\le f^{1-\sigma/48}\ }.                \tag{F5}
 \end{split}
$$
若 $\beta>1/3+\sigma$，直接用 [MORE_PAIRS (M2)](MORE_PAIRS.md)。故只需考虑 (F1)。取 $F=f^{1-\sigma/2}$。因 $m_5\le1-3.99\sigma$，有 $F\ge2M_5$。由 (F2) 得
$$
   \sum_{L_5>F}L_5
       \le16 C^{10} K_5 M_5^3/F^4
       \le16 C^{10} f^{6a-4\beta-4+2\sigma}
       \le16 C^{10} f^{7-\sigma}.
$$
所用 $K_5\le p^3(p/H)^5$。又 (C2) 给 $L_5\le 2 M_5+4 f^w\le6 f^{1.17}$。因此由 [MORE_PAIRS (M1)](MORE_PAIRS.md) 取 $j=5$，
$$
       E^{12}/f^5\le C^{11} f^{7-\sigma/2}\le f^{7-\sigma/4}.
$$
第一步的四项依次用 $30 f^6$、$2 f^{7-\sigma/2}$、$2^8\cdot16 C^{10}f^{7-\sigma}$ 和 $8\sqrt6 f^{5+4/3+0.585}$。最后一步用 $165\log10<1024$。得 (F5)。

## 3. 接回尾部（P-NTAIL-307 · PROVED）

接 [MORE_PAIRS §3](MORE_PAIRS.md) 的相同判据。新增的范围为
$$
  \Lambda=\log\log f\ge900000,\quad z_p\ne0,\quad
       H\ge f^{2-9/\Lambda},\qquad p\ge H f^{1/4+900/\Lambda}.       \tag{F6}
$$
与 (V6)、(S7)、(M4) 一共小于 $2^{-100}$。任意有限面板、任一固定 parity 和目标、任意完整素数块次序及条件密度不超过 2 的历史。先取走 (V6)(a)，故 $H<f^{2+6/\Lambda}$。在 (F5) 用 $\sigma=900/\Lambda$，$\log f=e^\Lambda\ge4096/\sigma$。实际费用先回到完整 Haar，再用
$$
        I(D)\frac E{H f}\le
         f^{(3+6/\Lambda)/\Lambda} f^{-2+(9-900/48)/\Lambda}
                         \le f^{-2-2/\Lambda}.
$$
按 [MOBIUS §3](MOBIUS.md) 一次对全部 $f$ 及其素数求和。只在非零目标时用此改进。未将其用于未读坐标或任一投影上的点数。没有假定旧面板的偏置独立，也没有计为原 T 的节省。

## 4. 数值核验

`python3 -I -B -S code/five.py`。点对参数的精确计数已由 (M1) 及 §1 的二次有理函数代数证明，另见 `code/more_pairs.py`。本次枚举素数 $11,13,17,19,23$ 上的 20 组非平凡阶子群，规范化的 $s=2,3,4,5$ 全表共 693931 个非空类。核对 560 个中心矩、320 个规范化转置、20 个五移位带权矩，以及双侧根号上界。另核阶乘系数与全部指数在端点的有理不等式（分段仿射的交点 $\beta=a/7$ 包括在内）。小表不要求位于 (F1) 的巨大起点之后。这里 (F6) 仍是无穷尾部的局部判据；当 $H\approx f^2$ 但 $p/H$ 远小于 $f^{1/4}$，仅靠本篇没有幂次节省。
