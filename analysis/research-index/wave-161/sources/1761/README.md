固定原 \(\Xi\) 得到了一条**利用已知高斯取向的复数分划禁区**。它适用于全部达到普通高度的真实分划，并随分给互补侧的已知因子范数增强。本轮的有界 \(p+1\) 运行完整结束，未取得新因子。

### 已知取向给出的复数禁区

保留 \(T=3^{34884}\)、\(c=3^{11305}\) 及原高斯块
\[
L_1=\frac{13(T+1)+4i(T-1)}{104-26i},\qquad
L_2=\frac{13(T-1)+4i(T+1)}{32+8i}.
\]
用实际取向剥离已知因子：
\[
K_1=10522-53347i,\qquad
K_2=(8-17i)(2+33i)(34-49i),\qquad Q_i=L_i/K_i.
\]
两个除法都在 \(\mathbb Z[i]\) 内成立。令 \(a=52-13i,\ b_0=16+4i\)，则有小常数差恒等式
\[
(aK_1)Q_1-(b_0K_2)Q_2=13-4i.
\]

取任一真实分划 \(Q_i=\alpha_i\beta_i\)，其中 \(\alpha_i\) 为选入侧。记 \(u,v\) 为分到选入侧和互补侧的已知因子范数，故
\[
uv=P=4057639809179963429,\qquad D=uN(\alpha_1\alpha_2).
\]
对任意非零高斯整数 \(\lambda,\mu\)，若 \(|\lambda|,|\mu|\le c/100\)，则普通高度内必有
\[
\boxed{\left|\lambda aK_1\alpha_1-\mu b_0K_2\alpha_2\right|
>\frac{\sqrt v\,c}{3}.}
\]
两系数在模 \(1+i\) 下都为奇单位时，右侧可提高到 \(\sqrt v\,c/2\)；两系数都是高斯单位时，可提高到 \(2\sqrt v\,c/3\)。例如，若 \(10522-53347i\) 分到互补侧，\(v\) 就至少包含其实际范数 \(2956614893\)。

**证明。** 写 \(\Delta=\lambda aK_1\alpha_1-\mu b_0K_2\alpha_2\)。恒等式给出
\[
\Delta\beta_1
=\lambda(13-4i)+b_0K_2\alpha_2(\lambda\beta_2-\mu\beta_1).
\]
若最后一个括号为零，互素性迫使 \(\beta_1\mid\lambda,\ \beta_2\mid\mu\)。但在精确普通高度区间 \([\ell,H]\) 内，
\[
N(\beta_1\beta_2)=\frac{N(L_1L_2)}{vD}
\ge\frac{N(L_1L_2)}{PH}>\frac{c^4}{10^8}
\ge N(\lambda\mu),
\]
矛盾。因此括号的绝对值至少为 \(1\)；奇系数情形下它还被 \(1+i\) 整除，至少为 \(\sqrt2\)。最后
\[
\frac{|b_0K_2\alpha_2|}{|\beta_1|}
=\sqrt{\frac{272vD}{N(L_1)}}.
\]
代入 \(D\ge\ell\)，扣掉常数项，即得三个界。下面的短复验用整数不等式检查了全部常数。

Replay: `python3 -I -B verify.py`. A bounded, separate p+1 experiment did not yield another factor. No genuine sixth original row is claimed.
