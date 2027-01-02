# 在每个共同约数上单独截两轴

## 1. 原费用的非负平方和上界（P-GRH-133 · PROVED）

采用 [GRH §§1–2](GRH.md) 的 $h,g,H,D,q,r,L_p=Q,I,\kappa$ 和原 schedule C。固定任意有限惰性素数集，$p>10^7$，异轮内积为零。以下也适用于给定奇阶对、$D>1$ 的形式标签。本节无零点或外部定理输入。基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 中 [P51](../n-tail-20261213/GRAM.md) 已排除了直接在原 (9) 使用 Cauchy。[P77 (K2)](../n-tail-20261213/COMPRESS.md) 在两轴的几何平均上作局部修正，这里希望保留 [P209 (W2)](../n-tail-20261213/WEIGHTED.md) 的**一元**约数坐标、逐项只减不增。

定义 $j(e)=\sum_{s\mid e}\mu(e/s)s/I(s)$，奇数上严格正，且 $\sum_{e\mid d}j(e)=d/I(d)$，见 P113 (Y3)。对 $e\mid r$，置
$$
 \boxed{\quad
   S_p(e)=\min\{(D/h,D/e),(D/g,D/e)\}
         =\frac{D}{\max([h,e],[g,e])},\qquad
   x_p(e)=S_p(e)/(D/H).
 \quad}                                                           \tag{607}
$$
$(a,b)$ 为 gcd，$[a,b]$ 为 lcm。第一式的两个参数均为正整数。若 $e\mid d\mid r$，则 $S_p(e)\ge S_p(d)$。$S_p(1)=D/H$，$S_p(r)=1$，末式因至少一轴含完整的 $Q$。所以 $0<x_p(e)\le1$。

同轮两颗 $p,t$（可相同），$d=(r_p,r_t)$，记 $w_p=I(r_p)/H_p$。则
$$
 \begin{split}
 K(p,t)&\le \kappa_q w_pw_t\frac{d}{I(d)}
                         \min\{x_p(d),x_t(d)\}\\
 &\le \boxed{\widehat K(p,t)=
   \kappa_q w_pw_t\sum_{e\mid d}j(e)\min\{x_p(e),x_t(e)\}}\\
 &\le\kappa_q w_pw_t d/I(d).
 \end{split}                                                       \tag{608}
$$
末行是 (W1) 的单项。**证明**。沿用 [SWEEP (282)](SWEEP.md)，$u=(h_p,h_t,d)$，$v=(g_p,g_t,d)$。原价除以 $\kappa_q w_pw_t/I(d)$ 后，是两端 $i=p,t$ 的 $H_i/\max(h_i/u,g_i/v)$ 的最小值，包括自项。固定一端 $i$，将 $u,v$ 各自放大到 $(h_i,d),(g_i,d)$，该端给出
$$
        \frac{H_i}{\max(h_i/(h_i,d),g_i/(g_i,d))}
              =d\,x_i(d).
$$
由 (607) 的单调性和 $j(e)>0$ 完成证明。第一步可严格，因为两个最大公因子中缺少的素数可能来自不同端。

对任意实权 $\lambda_p$ 有
$$
 \boxed{\quad
 \sum_{p,t}\lambda_p\lambda_t \widehat K(p,t)=
   \sum_q\kappa_q\sum_e j(e)\int_0^1
    \left(\sum_{\substack{p:q_p=q,\, e\mid r_p\\x_p(e)\ge s}}
                      \lambda_p w_p\right)^2 ds .\quad}            \tag{609}
$$
展开后每对示性函数的交集长度正好是 (608) 的最小值。积分只需按有限个有理断点求和。**仅**对非负权使用两端的逐项比较。特别地可在有限子表之间用 (609) 的 Cauchy，或者在同一窗对每个 $q,e$ 保留完整的步函数再相加。任何已证的 (W1) 范数上界都可直接加在 (609) 的范数上，限于使用该上界所允许的非负权。这里不改变 P212 的起点。

### 1.1 自项的损失

若 $Q\mid h$，取 $b=D/h$，否则取 $b=D/g$。则 $b\mid r$，两轴均可用时可取较小的 $b$。有
$$
  1\le \frac{\widehat K(p,p)}{K(p,p)}
       =\frac{I(r)}r\sum_{e\mid r}j(e)S_p(e)
       \le\sum_{a\mid b}\frac{\varphi(a)}a\frac{I(r)}{I(r/a)}
       \le \sum_{a\mid b}I(a).                                    \tag{610}
$$
确实 $S_p(e)\le(b,r/e)$，用 $(b,r/e)=\sum_{a\mid b,\ e\mid r/a}\varphi(a)$ 及 $\sum_{e\mid r/a}j(e)$。最后若一颗低位素数被去掉，必在 $a$ 中。原 (W1) 的自项损失正好是 $D/H$。例如 $h=t,\ g=q$，$37\le t<q$ 两素数且 $D=qt$，则新比值为 $3-2/t$，旧比值为 $t$。这里 (610) 的第一条等式还适用于固定阶对的两个不同标签。若 $D=H$ 则 (607) 恒为 1，(608) 最后两行相同。特别不能借此消除 [PRIMEINDEX (512)](PRIMEINDEX.md) 一类的重数问题。

## 2. 对原历史的两种用法

### 2.1 Haar 逐格上界与二阶矩

固定 [BLEND (334)–(336)](BLEND.md) 的面板、parity、每颗目标与新旧全体历史。$p$ 的本轮条件比例为 $\tau_p$。对于 $d\mid r_p$，记 $\eta_{p,d}$ 为仅给定两轴低位模 $d$ 时，Haar 下命中的条件比例。取 $d=1$ 时就是完整比例。在固定的一格内两轴各有 $h/(h,d),g/(g,d)$ 个等可能的 lift，行、列各至多命中一次。因此
$$
 \|D\eta_{p,d}\|_\infty\le d\, S_p(d).
$$
对类型 $i=0,1$，取 $b_{0p}=\gamma_{0p}=1$，$b_{1p}=b_p,\ \gamma_{1p}=\gamma_p$ 取 (334) 的值。仅对实际可用的类型要求 [CAPPED (184)](CAPPED.md) 的上界，记 $b,\gamma$。对同轮 $p,t$ 及 $d=(r_p,r_t)$，以实际类型为下标，暂省去 $i$。则
$$
 \frac{\int(D_p\eta_{p,d})(D_t\eta_{t,d})\,d\mu}{d}
 \le\min\{\gamma_p\gamma_t,\ b_pS_t(d),\ b_tS_p(d)\}.              \tag{611}
$$
用 (184) 的 Cauchy 及一端取上确界另一端取均值即得。由 [PRICE §1.3](PRICE.md)，先转 Haar 再条件于共同低位，$\kappa_q\mathbf E_{q^-}(\tau_p\tau_t)$ 至多为 (611) **左侧**乘 $\kappa_q a_pa_t d/I(d)$，其中 $a_p=I(r_p)/D_p$。乘积非负，未对中心化量使用 inflation。

### 2.2 允许在 (336) 逐轮再取小

置 $x_{ip}(e)=\min(1,S_p(e)/\gamma_{ip})$，并在 $0\le s\le1$ 取
$$
 A_p(e,s)=\max_{i=0,1} u_{ip}\gamma_{ip}\mathbf1_{s\le x_{ip}(e)} ,
 \qquad
 \boxed{ G_q^{\,*}=\kappa_q\sum_e j(e)\int_0^1
    \left(\sum_{p:q_p=q,\, e\mid r_p} a_p A_p(e,s)\right)^2 ds. } \tag{612}
$$
因 $b_p\le\gamma_p$，(611) 至多为 $\gamma_p\gamma_t\min(x_{ip}(d),x_{kt}(d))$，其中 $i,k$ 为两端实际类型。照 (608) 展开后，每端用 $A$ 放大，故 (612) 可替代 (335) 的 $G_q$，且恒有 $G_q^{\,*}\le G_q$。前缀、其它付款和单颗剩余份额与 $5L$ 都照旧。即使实际目标在其它轮亦有影响，此处仍只比较固定历史中的非负函数。不可把这条比较拿来减去另一个上界中的某个单项。

### 2.3 同时保留 (334) 的均值与方差

(612) 可进一步改进。取
$$
 \begin{split}
 T_{0p}(e)&=1,\\
 T_{1p}(e)^2&=\max_{e\mid d\mid r_p}
 \min\{\gamma_p^2,\ b_p S_p(d),\
                    v_p(d)+b_p^2/d\}.
 \end{split}                                                       \tag{613}
$$
这里 $b_p,\gamma_p,v_p$ 恰取非零型 (334)，而 $b_{0p}=\gamma_{0p}=1$。第 2 个上界由 (611) 两端取同一颗，第三个由 [PROJECT §1](PROJECT.md) 的 $W_p(d)=V_p(d)+(D\mu(F_p))^2/d$ 及 (334)。故对每个 $e\mid d\mid r_p$，$\|D\eta_{p,d}\|_2\le\sqrt d\,T_{ip}(e)$。

对每个 $(q,e)$ 任取一个公共正有理数 $c$（局部符号，与 parity 无关）。置
$$
 \begin{split}
 w_{ip}(e)&=\max\{T_{ip}(e),b_{ip}/c\},\qquad
 y_{ip}(e)=\min(1,c S_p(e)/w_{ip}(e)),\\
 A_p^{(c)}(e,s)&=\max_i u_{ip}w_{ip}(e)\mathbf1_{s\le y_{ip}(e)} .
 \end{split}                                                       \tag{614}
$$
当 $w=0$ 时相应整项为 0。任一 $(q,e)$ 的 (612) 对应积分均可换成 $A^{(c)}$ 的积分。事实上，(611) 左侧至多为 $w_{ip}(e)w_{kt}(e)$。它还至多为 $c w_{ip}(e) S_t(e)$ 及 $c w_{kt}(e) S_p(e)$。所以它至多为这两个 $w$ 的积乘 $\min(y_{ip}(e),y_{kt}(e))$。对 $e\mid d$ 的权 $j(e)I(d)/d$ 求和，权正且和为 1。由此正好得到所说的替换，未要求 $y$ 在约数上单调。这也允许某些 $e$ 直接使用 (612)。这里的费用是内积之前的平方价，不必选取无穷个参数或找到最优参数。

$c=1$ 的 (614) 一定不比 (612) 大。证明时固定 $q,e,p$，零型给常量 $A=u_{0p}$。非零型设 $u=u_{1p}, S=S_p(e)$，另记其高度参数为 $w$，沿用 (612) 是 $w=\gamma_p$。对 $0\le h\le1$，取最大值后的函数在 $[0,h]$ 上积分为
$$
      hA+(uw-A)_+\min\{h,S/w\}.
$$
这是 $w$ 的非降函数，因为第二项是 $h(uw-A)_+$ 和 $S(u-A/w)_+$ 的较小值，零高度按连续性处理。乘以另一个非负非增的阶梯函数后积分仍然非降，把该阶梯函数写成 $[0,h]$ 示性函数的非负组合即可。每对分别缩小两个高度（自项也做两次），因为 $\max(T_{1p}(e),b_p)\le \gamma_p$，故结论成立。

在 (548) 的 $b=1$ 部分有 $r=t,\ S_p(1)=t,\ S_p(t)=1$。非零型即便只用 (612)，同阶时相对 $G_q$ 的单项比例为
$$
 \frac{I(t)}t+\frac{1-I(t)/t}{\gamma_p}.
$$
同一 $q$、不同 $t$ 的该项则完全没有改善。因此，没有从这里推出 [HARDY (579)](HARDY.md) 所缺的均值估计。

## 3. 数值核验

本目录运行

~~~sh
python3 -I -B -S code/axiscut.py | cmp - code/receipts/axiscut.txt
~~~

(608) 先核 P51 的两组真实反例，原 (M1) 仍严格违反 Cauchy。再取 $(10^7,10^7+65536]$ 的全部 2084 颗，3134 个同轮有序项。按 (608) 从左至右四个费用总和的 $10^{15}$ 倍向下取整为 $3382191066,3383236857,3535751173,6589195341$。每颗还核验 (610) 的约数求和。把 (612) 用于同样一份表的非零权（样本只是代数比较，$D\le300001$ 时取 $D/H$），中间上界及末端的 $10^{15}$ 倍向下取整为 $2762139961,2762448749$，此处节省很小。

在 6 至 256 的惰性素数、四种 parity 及目标 $0,1,2,4,p-1$，另加 [UNIFORM §4](UNIFORM.md) 中七颗较大素数的 parity 10、目标 4，逐格复算 (611) 用到的单颗上界及 $W$，共 976 次。最后取脚本 rectangles 中的 32 行，逐对取 $c=1/4,2/3,1,3/2,4$、两端各两型，核 20480 个有理比较和 $c=1$ 的总积分变化。这些是有限实现检查，不作为对任意阶的证明。
