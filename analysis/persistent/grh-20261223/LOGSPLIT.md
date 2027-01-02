# 带倒数权的完全分裂素数和

**更正。** (1149) 的端点各为 $9/r$。原稿漏乘 2。下列带 c 的式子用于实际的全质量，未带 c 的旧编号只对本节明确规定的缩放质量保证成立。相应的下游范围以 [CORRECTION](CORRECTION.md) 为准。

## 1. 新的两个常数（P-GRH-03 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [SPLIT §§1–4](SPLIT.md) 的 (3)–(8)。取 $X\ge2$ 实数，$m$ 奇，$u,v\mid m$，$d=uv\varphi(m),\ c=3^{1-1/u}5^{1-1/v}$。$\mathcal P$ 指 $X<p\le2X$ 惰性素数、$m\mid M=(p-1)/2,\ u\mid M/h,\ v\mid M/g$，两轴不排序。只用给定 $(m,u,v)$ 两个域 $K,L$ 的 GRH。有
$$
 \boxed{\begin{split}
 \sum_{p\in\mathcal P}\log p
     &\le \frac1{2d}+\frac{.506X}d+6.225\sqrt X\log(64dc),\\
 \sum_{p\in\mathcal P}\frac{X\log p}{p}
     &\le \frac1{2d}+\frac{.35056X}d+4.402\sqrt X\log(64dc).
 \end{split}}                                                            \tag{1144c}
$$
第一行可和 (3) 取小。特别地，若 $V=\log X\ge20,\ d\le\sqrt X/(120V)$，则
$$
 \#\mathcal P\le\frac{.5322 X}{dV},\qquad
              \sum_{p\in\mathcal P}\frac1{p-1}\le\frac{.3691}{dV}.          \tag{1145c}
$$
因为 $c\le15$，$\log(64dc)\le V/2$，且 $X>2^{20}$。上一节 (3) 的用法通常是先得 $.645X/(dV)$ 再逐颗取窗左端。倒数权可直接代进 (136)。

**与原表的关系。** 旧 (1144) 指 (1144c) 的 $6.225,4.402$ 分别换成 $3.141,2.221$，旧 (1145) 指 (1145c) 的 $120$ 换成 $60$。如果左边每颗素数乘 $0\le s\le1/2$，由 (1144c) 立即得到旧 (1144)，再按同一推导得到旧 (1145)。对 $s=1$ 没有这个推论。后文 (1144c) 的证明中两个变换不作这种缩放。

## 2. 不止使用一个实点的零点和

令 $a=126/125,\ \delta=\log a$，$w,W$ 同 [SPLIT §3.2](SPLIT.md)，即
$$
  W(s)=\frac{((2a)^s-1)(1-a^{-s})}{\delta s^2}.
$$
以 $w(t)$、$w(t)/t$ 分别为权，变换依次为 $W(s), W(s-1)$。实轴反射 $w(t)=w(2/t)$ 给出 $W(s)=2^s W(-s)$。两权在 $t\le1/a$ 为零，在 $1\le t\le2$ 等于 $1,1/t$。§3.2 的反演在第二权上取 $s-1$ 代入；仍在 $\Re s=2$，两种变换的模都至多 $2000/(1+|\Im s|^2)$，故该处逐对换序及消去常数的证明逐字适用。这由乘积式、$\Re(s-1)=1$ 及 $\delta>.0079$ 直接得出。于是 (7) 的两个主项常数分别是
$$
        W(1)/2<.506,\qquad W(0)/2=\log(2a)/2<.35056.
$$
全虚的 $K$ 所得 $J$ 是 $W(0)/(2d)$ 或 $W(-1)/(2d)$，后者用 $W(-1)=W(1)/2$；若 $K=\mathbb Q$ 则 (7) 下方的积分也只需换权，$0\le J\le1/(2d)$ 均成立。

**唯一的零点假设使用点。** 对上述 $K,L$ 的 Dedekind zeta 使用 §1 的 GRH 及 SPLIT §2.3 的零点包含，零点项绝对值至多 $\sqrt X/(2d)$ 乘 $L$ 全体临界零点按重数的变换模之和。取 $s=1/2+i\gamma,\ x=|s|$。令
$$
      c_0=1.712,\quad l=2.88,\quad H=251.
$$
则
$$
 \frac{|W(s)|}{\sqrt 2}=|W(s-1)|
       \le c_0\min\{1/l,1/x,H/x^2\}.                                    \tag{1146}
$$
第一项用非负性，$W(1/2)/\sqrt2<c_0/l$。第二项用
$|(1-a^{-s})/s|=|\int_0^\delta e^{-st}dt|\le\delta$，
第三项直接用 $|1-a^{-s}|\le1+1/\sqrt a$。具体有
$(\sqrt{2a}+1)/\sqrt2<c_0,\ (1+1/\sqrt a)/\delta<H$。

对任意 $6\le\beta\le112$，由 SPLIT (8)
$$
  \frac1{2d}\sum_\gamma\frac{2\beta}{\beta^2+\gamma^2}
          \le\log(64dc).                                                  \tag{1147}
$$
确因 $\log(113/6)+1/6+1/5<\log32$。这里仍是同一个 $L$，没有另取角色或域。下面将 (1146) 的右侧放入一族 (1147) 的正积分中。

## 3. 有限实点区间的有理上界

写 $r=9/4$。对所有 $x>0$ 有
$$
 \min\{1/l,1/x,H/x^2\}\le\frac2\pi\left[
      \frac{9l}{x^2+(rl)^2}+
      \int_{9l}^{H/9}\frac{dt}{x^2+t^2}
     +\frac{9H/r^2}{x^2+(H/r)^2}\right].                                 \tag{1148}
$$
证明从 $l\le x\le H$ 的 $1/x$ 积分表示开始。若 $T$ 在 $[0,9l]$ 均匀，$f(z)=1/\mathbf E(1/(z+T^2))-z$ 对 $z>0$ 非降，微分后即平方平均不等式。因 $\arctan 9<9/(1+r^2)$，有 $f(l^2)\ge r^2l^2$，故 $[0,9l]$ 上的积分至多方括号首项。另一端 $t=H^2/v$ 后积分为 $(H/x)^2\int_0^{9H}dv/((H^2/x)^2+v^2)$，用相同结论（$H^2/x\ge H$）即末项。区间外在左边用右侧随 $x$ 递减，右边用乘 $x^2$ 后递增。各项为正，$81l<H$。

对右侧每一项取 $\beta=\sqrt{t^2+1/4}$，首末项分别对应 $t=rl,H/r$，都在 (1147) 的范围。由 $\beta\ge t$，零点和上界的乘子至多
$$
    \frac{c_0}{\pi}\left(\frac9r+\log\frac H{81l}+\frac9r\right)
       \le 4.4017011132,\qquad
    \sqrt2\,\frac{c_0}{\pi}\left(\log\frac H{81l}+8\right)
       \le 6.2249454118 .                                                \tag{1149}
$$
具体地，首项 $2c_0\cdot9l/(\pi(x^2+(rl)^2))$ 与 (1147) 的核相比是 $c_0\cdot 9l/(\pi\beta)$ 倍，$\beta\ge rl$。末项的 $9H/r^2$ 除以 $H/r$ 也给出 $9/r$。用 $\pi>3.14$ 已够。积分和求和的交换仅用非负性。代回两种变换，得到 (1144c)。这里没有在求和后单独使用零点个数的渐近式。

## 4. 重放

在本目录运行

~~~sh
python3 -I -B -S code/logsplit.py | cmp - code/receipts/logsplit.txt
~~~

程序以有理区间核两主项、(1145c)–(1149) 及端点。$\pi/4=\arctan(1/2)+\arctan(1/3)$，两级数各取 12、13 项夹住，$\arctan 9=\pi/2-\arctan(1/9)$。另在 32001 个点以浮点抽查 (1148)，不用于端点证明。用 fibrekit 在 $p\le2^{17}$ 以整数上整验证 5100 组实窗、两项均通过，惰性标签带重数 26021 个。这不检验零点假设。SPLIT §1 所列外部引文仍均未核实，不作为依据。
