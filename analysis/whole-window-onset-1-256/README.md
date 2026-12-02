# Effective onset L=1/256 via support-sensitive Euler payment

**把新增素数的普通、分裂、惰性 Euler 费用分开后，整窗复验通过了 \(L=1/256\)。** 在冻结的物理输入下，对每个实数 \(X\ge 2^{2^{42}}\)，A303656 异常在 \((X,2X]\) 内的比例，以 \(\lfloor2X\rfloor-\lfloor X\rfloor\) 为分母，严格低于：

| 矩输入 | 上界 |
|---|---:|
| 安全 \(K_{42}<2/3\) | **286.711967409575 ppm** |
| 物理 \(K_{42}<277/1000\) | **286.385807575439 ppm** |

这是更早的起点，数值上界较松。\(11/1024\) 点的较紧上界仍限于它自己的起点，独立审计状态也单列。新点的两套完整尾和、\(2^{28}\) 有符号扫描及两套整窗计算均已跑完。

### 真实交叠与分群上界

令 \(e_{a,p}=v_p(L_a(H_a))\)、\(e_{Z,p}=v_p(q_Z)\)。完整模数的净新增量逐素数精确等于
\[
 v_p(Q/q_Z)
 = (e_{3,p}-e_{Z,p})_++(e_{5,p}-e_{Z,p})_+
 -(\min(e_{3,p},e_{5,p})-e_{Z,p})_+ .
\]
最后一项是两边共同新增的素幂。相应地，在 Euler 账本中只对 \(p>Z\) 的真实支撑取并集，共同素数只计一次。一个可直接枚举的控制是 \(Z=37,H_3=H_5=35\)。分裂素数 \(41\) 的两阶是 \(8,20\)，惰性素数 \(71\) 的两阶是 \(35,5\)。两者在 \((q_Z,L_3,L_5,Q)\) 中的赋值都恰为 \((0,1,1,1)\)。

圆分指标能精确追踪整个素幂。对 \(p\nmid a\)，比较 \(v_p(a^n-1)\) 的两种约数展开并反演，得到
\[
 v_p\Phi_d(a)=\#\{\nu\ge1:\operatorname{ord}_{p^\nu}(a)=d\}.
\]
因此 \(L_a(H)=\prod_{d\le H}\Phi_d(a)\)。若 \(p\equiv3\bmod4\)，其任意素幂上的阶都整除 \(p^{\nu-1}(p-1)\)，所以所有惰性贡献都来自 \(4\nmid d\) 的圆分指标。这包括高赋值平台。利用 \(\log\Phi_d(a)<\varphi(d)\log a+1\)，在 \(H_3=H_5=10^6\) 得到
\[
 \begin{aligned}
 \log(Q/q_Z)&<K_0=102929907928741/125,\\
 \sum_{\substack{p>Z,\ p\mid Q\\p\equiv3(4)}}\log p
 &<K_I=343099633695517/500 .
 \end{aligned}
\]
两个整数底数分别为 \(\sum_{d\le10^6}\varphi(d)=303963552392\) 和 \(\sum_{d\le10^6,\,4\nmid d}\varphi(d)=253302793426\)。本次数值证书无需猜测大素数实际相交多少。上面的精确交叠式允许以后把任一已证共同素幂直接扣入晶格账本。

进一步，设某一类新增素数的对数总量至多 \(K'\)，且该类的素数对数计数满足 \(|\theta_{\mathcal C}(t)-dt|\le\epsilon t\) 对所有 \(t\ge Z\) 成立。真实新增集合在 \(t\) 前的对数质量至多 \(\min(K',(d+\epsilon)(t-Z)+2\epsilon Z)\)。用 \(t^{-2}\) 积分即得
\[
 \sum_{\substack{p>Z,\ p\mid Q\\p\in\mathcal C}}\frac1{p-1}
 \le
 \frac{Z}{(Z-1)\log Z}
 \left[2\epsilon+(d+\epsilon)
 \log\!\left(1+\frac{K'}{(d+\epsilon)Z}\right)\right].
\]
这对并集直接成立，包含两库新增素数完全相交的情形。在 \(Z=2^{39}\) 处，普通、分裂、惰性三类分别取 \((K',d)=(K_0,1),(K_0,1/2),(K_I,1/2)\)，得到严格上界
\[
 (\omega_{\rm all},\omega_{\rm split},\omega_{\rm inert})
 <(339,257,232)/10000 .
\]
普通除数和、平方分裂因子、惰性有符号质量分别支付 \(1/(1-\omega_{\rm all})\)、\(1/(1-2\omega_{\rm split})\)、\(1/(1-\omega_{\rm inert})\)。同一点若三者全用已证明的普通上界 \(339/10000\)，两套计算给出 287.799494599178 和 287.471932703574 ppm。分群本身在相同起点节省了约 **1.0875** 和 **1.0861 ppm**。 [BMOR 素数计数输入](https://arxiv.org/pdf/1802.00085#page=5) · [完整模数的 Euler 传递](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-279/archive-excerpts/M1/agent_tail_new/ORDER_FILTERED_WEIGHTED_INTERFACE.md)

### 整窗付款及下一障碍

完整 \(Q\) 与原 \(Q_I\) 都保留。晶格余量严格大于 \(150501539223\)，\(v_5(Q)=16,\ v_{17}(Q)=9\)。有符号终点取 \(2^{39}=Z\)，之后的真实惰性支撑只来自两库，已包含在上述 \(232/10000\) 内。每个整数标签 \(\sigma\) 都保留原重数及两个实际端点 \(X-\sigma,2X-\sigma\)。其楼层差恰等于原整数分母。

| 复验 | 精确值 |
|---|---:|
| 两套完整尾上界，\(10^{-24}\) 单位 | 169033779469587 / 168760823191335 |
| 尾和实际付款，\(10^{-24}\) 单位 | 169033779469588 |
| 低段有符号付款，安全 / 物理，\(10^{-18}\) 单位 | 480804795258 / 309942986080 |
| 只取整一次的总付款，安全 / 物理，\(10^{-18}\) 单位 | 62510382403165 / 62184222569029 |

对当前圆分上包适用的所有 \(H_3,H_5\ge10^6,\ Z\ge8\cdot10^9\)，若要做到 \(L\le1/512\)，仅改善 Euler 费用已经无效。即使把 \(Z\) 降至允许下限，在晶格上包 \(1.001Z+K_0+230\log 2\) 里仍须另扣 **超过 \(69{,}322{,}977{,}660\)**。可扣的实际量有清楚的定义。设 \(D_a=\gcd(q_Z,L_a)\)，则
\[
 Q=\frac{q_Z L_3L_5}{D_3D_5\,\gcd(L_3/D_3,L_5/D_5)} .
\]
这给出下一步需要认证的保留支撑与共同新增素幂总量。该差额约束的是当前晶格上包。


## Independent bridge checks

For bases a >= 3 the cyclotomic bound follows from Möbius inversion: the absolute error versus φ(n) log a is bounded by sum_{j>=1} -log(1-a^(-j)) <= (3/2)/(a-1) <= 3/4. The p-primary identity from order counting covers p=2 as well. For the packing bound one may dominate the support counting function by 2εZ + min(K', (d+ε)(t-Z)); its integral against t^(-2) is 2ε + (d+ε) log(1+K'/((d+ε)Z)). Since p>Z, 1/(p-1) <= Z log p / ((Z-1) p log Z), so this integral bounds the complete support. Prime powers are still retained in the moduli; only the three distinct Euler factor charges use support packing.

The [L=11/1024 point](https://github.com/Samsen879/a303656/pull/2490) remains the tighter later certificate. The window bound is not a pointwise result. Replay with `python3 -B replay_1_256.py /path/to/analysis/research-index` against the [pinned index](https://github.com/Samsen879/a303656/tree/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index).

