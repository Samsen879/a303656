# 用辅助整数同时分解一次和与截断的平方和

## 1. 只在零型使用并集上限（P-GRH-98 续，PROVED）

§§1–4 不用 GRH。沿用 [RADIAL §3](RADIAL.md) 的 (3185)、(3190)、原 schedule C、同一个新旧全体历史和一次给定的目标。固定 $q>97$、parity $s$。一切先在有限表上做。写 $D=q^a r,\ M=q^b u,\ r\mid u$。$Z_q$ 指已经按实际见证分配给本轮活跃零型的覆盖比例，每颗最多取 $1/C$ 份。特别有 $0\le Z_q\le 1$。下文不在转移中删去任何实际标签。令
$$
 \Phi(x)=x^2-(x-1)_+^2\quad(x\ge0),\qquad
 a_\ell=I(\ell)/\ell,\quad 2<\ell<q\text{ 素}.
$$
另取**独立**的非负整数 $K_\ell$，$\Pr(K_\ell\ge j)=I(\ell)\ell^{-j}$ 对 $j\ge1$，$Z=\prod\ell^{K_\ell}$。对每个只含这些素数的 $u$ 给权
$$
 c_{q,u}=\sum_{b\ge1:\,q^b u\text{ 入表}}q^{-b}.
$$
所取表可以是含全部实际活跃零型的扩大表，如 $q^b u\ge2^{40}$、$\sigma_s(q^b u)=1$ 且 $2q^b u+1$ 避开一批已知更小素数。每个 $M$ 只出现一次。置
$$
 S_q(Z)=\sum_{u\mid Z}c_{q,u}.
$$
则
$$
         \boxed{\quad \mathbb E_{P_{q^-}} Z_q^2\le
                    \mathbf E\Phi(S_q(Z)).\quad}                      \tag{3390}
$$
粗体期望总在辅助分布上。若右侧扩大到无限表，取单调极限即可，$S_q\le\tau(Z)/(q-1)$，二阶矩有限。

**证明。** 只取实际零目标，按 [PAST §2.2](PAST.md)、[TWOMARKS §2.1](TWOMARKS.md) 的嵌套转移。这里仅用单轮递增凸报酬 $\Phi$，没有动作扣款，故每一步都可用最大密度 $I(\ell)$。每个低位深度 $j$ 约束的条件概率上界为 $I(\ell)\ell^{-j}$。给定已达集合，未来递增凸的和是递增 supermodular 的，故按 (418) 的重排可让这些深度同时由 $K_\ell$ 决定。由于 $Z_q^2=\Phi(Z_q)$，得到的上界是对 $\sum_p q^{-a_p} C_p^{-1}\mathbf1_{r_p\mid Z}$ 取 $\Phi$ 后的期望。此处 $a_p$ 是 $v_q D_p$，与 $a_\ell$ 的记号分开。

下面将每一项从真实 $r$ 换到 $u$，这一步需在重排**之后**做。该项是 $(r/u)q^{-b}\mathbf1_{r\mid Z}$。其余项之和 $Y$ 关于各 $K_\ell$ 均不减。令 $c=q^{-b}$，则 $V=\Phi(Y+c)-\Phi(Y)$ 非负且不减。凸性给
$$
 \mathbf E[\Phi(Y+(r/u)c\mathbf1_{r\mid Z})-\Phi(Y)]
   \le(r/u)\Pr(r\mid Z)\mathbf E[V\mid r\mid Z]
   \le\Pr(u\mid Z)\mathbf E[V\mid u\mid Z] .
$$
后一步用 $\Pr(u\mid Z)/\Pr(r\mid Z)=I(u)r/(I(r)u)\ge r/u$，且逐坐标独立截到更高下限只增大不减函数的条件均值。后一事实逐坐标将较低的部分和较高的部分作加权平均即可。逐项替换后再添候选者即为 (3390)。同一结论适用于任意递增凸的单轮报酬；这里专用 $\Phi$。没有说实际历史的低位相互独立。

## 2. 辅助整数与非负系数分解（P-GRH-45 续，PROVED）

目标是对 (3390) 右侧分层，层内**同时**控制一次矩与二次矩。计算使用非负系数幂级数，以后若合并很大的次数，先对精确非负系数作合并。对每个 $\ell$ 可独立选整数权 $d_\ell\ge0$。记 $x_\ell=z^{d_\ell}$、$\Lambda(n)=\sum_\ell d_\ell v_\ell(n)$（下文只作分层，和 von Mangoldt 函数无关）。按下法把 $K_\ell$ 与另一随机整数 $H_\ell$ 放在一起，不同素数处仍独立。

* 先取 $\Pr(H_\ell\ge j)=a_\ell^j,\ j\ge0$。若 $H_\ell=0$，取 $K_\ell=0$。
* 若 $H_\ell=h\ge1$，第一层一定成功。随后至多再试 $h-1$ 次，每次独立，以 $1/I(\ell)$ 的概率成功，首次失败就停。令 $K_\ell$ 为总成功数。

于是 $\Pr(K_\ell\ge j)=a_\ell^j I(\ell)^{1-j}=I(\ell)/\ell^j$ 对 $j\ge1$。用 $\mathscr H=\sum_\ell d_\ell H_\ell$ 作分层下标，令
$$
       A_n=\mathbf E[\mathbf1_{\mathscr H=n} S_q],\qquad
       B_n=\mathbf E[\mathbf1_{\mathscr H=n} S_q^2] .
$$
对仅含小于 $q$ 的奇素因子的 $e$ 定义
$$
 \begin{split}
 g_\ell(z)&=\frac{1-a_\ell}{1-a_\ell x_\ell},\\
 P_e(z)&=\prod_{\substack{2<\ell<q\\\ell\nmid e}}g_\ell(z)
          \prod_{\ell^2\mid e}
             g_\ell(z)\frac{1-x_\ell/\ell}{1-1/\ell},\\
 T_e(z)&=\sum_{f\ge1} c_{q,ef}
           \prod_{\ell\mid f,\,\ell\nmid e}I(\ell)\,
                      \frac{z^{\Lambda(f)}}f .                        \tag{3391}
 \end{split}
$$
乘积只取素数。$P_e$ 在 $\ell\Vert e$ 处的因子等于 1，其余因子在 $z=1$ 处也都等于 1。特别 $g_\ell(z)(1-x_\ell/\ell)$ 没有负系数，因为 $a_\ell\ge1/\ell$。用 $j(1)=1,\ j(\ell)=\ell/I(\ell)-1,\ j(\ell^k)=\ell^{k-1}(\ell-1)/I(\ell)$（$k>1$）的积性函数 $j$。有精确恒等式
$$
 \boxed{\begin{split}
   \sum_{n\ge0}A_n z^n &= P_1(z)T_1(z),\\
   \sum_{n\ge0}B_n z^n &=
      \sum_{e\ge1} j(e)(I(e)/e)^2\,
                          z^{\Lambda(e)}P_e(z) T_e(z)^2 .
 \end{split}}                                                       \tag{3392}
$$
**这次 $e=1$ 包含在内。** $B$ 是整个对齐后的二阶矩。即便 $d_\ell>0$，各处仍只有 $I(\ell)$，没有把 $I(\ell)$ 提到 $K_\ell$ 次方。

**证明。** 对固定素数缩写 $x=x_\ell,\ g=g_\ell$。令 $t_b=\mathbf E[x^{H_\ell}\mathbf1_{K_\ell\ge b}]$，则
$$
      t_0=g,\qquad t_b=g I(\ell)x^b/\ell^b\quad(b\ge1).
$$
这是因为 $H_\ell\ge b$ 后前 $b-1$ 次附加试验都要成功。立即得出一次矩式。对 $b,c\ge0$，取 $w_0=t_0,\ w_h=t_h(1-t_h/t_{h-1})$ 对 $h\ge1$，则
$$
   t_{\max(b,c)}
     =\sum_{h=0}^{\min(b,c)} w_h\,\frac{t_b}{t_h}\frac{t_c}{t_h}.
                                                                    \tag{3393}
$$
对实 $0<z\le1$，两侧除以 $t_b t_c$ 即望远镜和。比值在 $h=0$ 时为单端点带 $I$ 的权，$h\ge1$ 时为 $(x/\ell)^{b-h}$ 或 $(x/\ell)^{c-h}$。而
$$
 w_1=(1-a_\ell)a_\ell x,\qquad
 w_h=g\frac{1-x/\ell}{1-1/\ell}
       j(\ell^h)(I(\ell)/\ell^h)^2 x^h\quad (h\ge2).
$$
乘遍各素数，在 $h$ 处形成 $e$，余下两端各形成 $f$。这给出第二式，有限表上是有理函数恒等式，可以比较全部幂级数系数。无限表上各项非负，先取有限表再取极限。若直接按 $\sum d_\ell K_\ell$ 分层，$t_1/t_0$ 在 $d_\ell>0$、$I(\ell)>1$ 时会有负系数；辅助的 $H_\ell$ 正好避开这一点。

## 3. 分层截断（P-GRH-98 续，PROVED）

对每层任选 $0\le y_n\le1$。有
$$
 \mathbf E\Phi(S_q)\le\sum_n\big[2(1-y_n) A_n+y_n^2 B_n\big].          \tag{3394}
$$
确实对 $x\ge1$ 上界减去真值为 $(1-y_n x)^2$，$0\le x\le1$ 时为 $(1-y_n)x(2-(1+y_n)x)$。若知道上界 $\bar A_n,\bar B_n$，可取 $y_n=\min(1,\bar A_n/\bar B_n)$，在 $\bar B_n=0$ 时取 1。这样第 $n$ 层至多
$$
    \bar B_n-\frac{(\bar B_n-\bar A_n)_+^2}{\bar B_n}
           \ \le\ \min(\bar B_n,2\bar A_n)
$$
（$0/0$ 取 0）。这里不用假设上界恰好是真值。也可合并一组层或一批 $q$ 后再取最小。

只知道**累计上界**时，可取 $y_n$ 不增，例如先取 1，再经若干级降到 0。此时第一笔可用 $A$ 的高端累计上界，第二笔可用 $B$ 的低端累计上界，均按相邻系数的差作正和。特别
$$
 \boxed{\quad
 \mathbf E\Phi(S_q)\le
 \sum_{\Lambda(e)\le k} j(e)(I(e)/e)^2
                 \sum_{n\le k-\Lambda(e)}[z^n]T_e(z)^2
           +2\sum_{n>k}[z^n]P_1(z)T_1(z).\quad}                     \tag{3395}
$$
因 $P_e$ 为概率母函数，第二矩的低端累计和可忽略这项独立非负移位。第一矩中的 $P_1$ 则须保留，或用使上尾不减的更大移位。这个处理和将二阶矩中的负项分别取上界不同，(3394) 的待估系数都是非负的。

## 4. 不给零型和非零型各算一次完整均值（P-GRH-98 续，PROVED）

只取 (3191) 中**至少一端实际非零**的那些有序对的 Haar 均值乘积，带 (113) 的密度因子。令
$$
 F_q=\sum_{p:q_p=q}\frac{I(u_p)}{M_p},\qquad
 X_q=\sum_{p:q_p=q,\,z_p=0}\frac{I(u_p)}{M_p}
$$
在相同候选表上求和，可以包含不活跃者。由 (3192) 和 $I([r,r'])\le I(u)I(u')$，上述一笔至多
$$
  b^2(F_q-X_q)^2+2bX_q(F_q-X_q)
   \le\frac b{2-b}F_q^2,\qquad b=2501/5000.                          \tag{3396}
$$
把 $F_q-X_q$ 看作变量，左端是 $2b F_q(F_q-X_q)-b(2-b)(F_q-X_q)^2$，配方即可。00 时只需 $b^2 F_q^2$。实际零型与零型的**整个**费用用 (3390)，因而 (3396) 中没有第二个零零项。注意 $F_q^2$ 只须 [RADIALMEAN (3389)](RADIALMEAN.md) 的 $d=1$、00 列，除去 $b^2$；此时没有人工类补偿。这个上界估计的是 $F_q$ 本身，计算时 $v_{00}=b$ 对所有 $M$ 都成立。

## 5. 核验（P-GRH-84 续，FINITE COMPUTATION）

有限模型用 $u\mid 3^3 5^2 7^2 37^2$、$u\bmod 13\notin\{1,3\}$ 的 89 个标签，权 $((17u+37)\bmod21+1)/101$。作为代数检查，此处不要求 $2uq+1$ 为素数。对 $K_\ell$ 在各轴最大指数处合并尾部，四轴有 108 个联合状态。$\mathscr H$ 的 9 以上合并到 9。按 §2 的试验直接枚举联合分布与 (3392) 每个系数比较。四个权组共用同一个 $\mathbf E S_q^2$，仅 (3394) 的分层精度不同。下表以 $10^{18}$ 为倍数向上取整。

|$(d_3,d_5,d_7,d_{37})$|一次矩|二次矩|(3394) 逐层|直接 $\mathbf E\Phi$|
|---|---:|---:|---:|---:|
|0,0,0,0|147795891123150491|83235114049836793|83235114049836793|76823890296022224|
|1,1,1,1|147795891123150491|83235114049836793|81265858217731932|76823890296022224|
|0,1,1,1|147795891123150491|83235114049836793|82024469478631926|76823890296022224|
|1,2,3,4|147795891123150491|83235114049836793|81672715133938832|76823890296022224|

在这个例子中，(3395) 若只取一次分界并忽略二阶的 $P_e$，遍历所有可见切点也没有改进二次矩。程序另在 $3,5$ 的小幂上作 2916 次凸性替换。真素数部分取 [RADIALTEST §4](RADIALTEST.md) 的四轮，按原输入次序每类先取至多 8 个活跃标签，再取 $u\ne r$ 的标签到合计 16 个为止。跨类重计有 182 个，97 个满足 $u\ne r$。取 $d_\ell=\mathbf1_{\ell\ge7}$，核对一次矩、对齐的二次矩、不含 $P_e$ 的二次矩低端累计、从 $r$ 到 $u$ 的上升。真表只是检查公式，未在此证明全表节省。快速实现中精确有理运算提出 $P_1$，使用 $P_e/P_1$ 的短多项式；该商的系数可以有负数，只在恢复整个 $P_e$ 后使用累计界。

按 RADIALTEST §4 备好输入后，从本目录执行
~~~sh
python3 -I -B -S code/markedcap.py | cmp - code/receipts/markedcap.txt
~~~

## 6. 代回 (3202) 的分轮版本（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本节除继承 [RADIAL §3](RADIAL.md) 的 (370)、(176) 需要第一族 $(1,1,1)$ 的 Riemann zeta 零点假设之外，不增加 GRH 调用；代回原 (12) 仍继承 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 和 [REPORT §4.1](REPORT.md) 的清单。上述 (3390) 及 (3396) 只在同一份真实面板的同一全体历史上应用。令 $L_q$ 为在 $q$ 轮对已付零型比例平方的任一统一上界。则 (3202) 的 $R_s+\mathcal D_s(B)^2$ 可换成
$$
  \boxed{\quad
  \begin{cases}
   .000181672773982824,&s=00,\\
   .000247497446964591+\displaystyle\sum_{q>97}L_q,&s=01,10,11 .
  \end{cases}\quad}                                                   \tag{3397}
$$
其中 $L_q$ 可取 (3394) 或 (3395)，也可以按 (3193) 的原始核付整轮活跃零型（这里不用 $\epsilon$），或对该轮活跃候选者按 (3180) 连同均值一起付。可以按轮或按不交轮组选择，$q>97$ 时 $\kappa_q=1$。对同一轮的不同子集并用不同方案时，须先把各自上界开根相加再平方，不能直接相加。

**证明。** 用真实见证分出已付比例的两种类型，只将平方中的零零项交给 $L_q$。对其它项依次用 (3396)、(3193)–(3195)、(3197)–(3198)。后两笔在 00 中只有 $V$，其余三类为 $V+\epsilon U/2$，没有在中心化的有符号项上直接使用密度放大。在 [RADIALMEAN §4](RADIALMEAN.md) 的 00 列提取 $d=1$，除以 $b^2$ 后，$\sum F_q^2$ 的前部与尾部分别至多 $.000605335857850248$、$.000020301333473917$，合计上整前相加得 $.000625637191324164$。使用 (3396) 的 $b^2$、$b/(2-b)$ 两种系数分别合计，得 (3397)。00 没有活跃零型。故这一列在原 (3191) 的范围内可直接降低；其余三列付的 $L_q$ **含完整零零项**，不能在 (3381) 保留原偏差项同时只将其前面的 $R_s$ 改用 (3397)。

从本目录按 RADIALMEAN §4 备好收据，再执行
~~~sh
python3 -I -B -S code/markedmean.py | cmp - code/receipts/markedmean.txt
~~~
程序同时核对 $X_q/F_q=0,1/10000,\ldots,1$ 的配方。尚未证明总的 $\sum L_q$ 和 (3202) 外部费用合起来足够。
