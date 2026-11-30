# Joint inert valuation at arbitrary depth for a common two-difference endpoint

本轮得到一个**任意深度的联合惰性估值判据**。在原生参数上，它排除一整个方向剩余类维持 \(h_1\) 的精确估值 \(2\)。这个剩余类仍可同时通过六个物理标记、两条精确范数差和普通实高度，而且两个差向量都能取整数。排除发生在同一个早端点的估值上。

### 任意深度判据

仍写三个坐标为 \(z,z+2v,z+((r+is)/m)v\)，其中 \(s\ne0\)。令
\[
N=|v|^2,\quad T=D_2-D_1,\quad U=z+2v,\quad
L_*=D_1+4N,\quad E_*=m^2T-N((r-2m)^2+s^2).
\]
由两条范数差直接得到
\[
\operatorname{Re}(U/v)=\frac{L_*}{4N},\qquad
\operatorname{Im}(U/v)=
\frac{2E_*-m(r-2m)L_*}{4msN}.
\]

对任意奇惰性素数 \(q\nmid mN\)，令
\[
a=v_q(L_*),\qquad
b=v_q(2E_*-m(r-2m)L_*)-v_q(s).
\]
则联立解在 \(q\) 处坐标整，当且仅当 \(\min(a,b)\ge0\)，此时
\[
v_q(|U|^2)=2\min(a,b).
\]
理由是乘以 \(v\) 在该处可逆，而惰性素数下两个平方只有在两个坐标都为零时才会相消。若 \(q\nmid s\)，还可将右侧简化为 \(2\min(v_q(L_*),v_q(E_*))\)。该式也处理 \(q\mid s\) 的行列式退化情形，并显式扣除分母损失。

### 原生排除族与对照

在 \(p=19427\) 处保留上一修复的 \(v\) 剩余类，有 \(p^2\mid L_*\)。两组方向比在模 \(p^2\) 下分别为

| \(r/m\) | \(s/m\) | 共同早端点的结果 |
|---:|---:|---|
| \(309273781\) | \(2\) | \(p^2\mid E_*\)，故 \(v_p(|U|^2)\ge4\) |
| \(309293208\) | \(2\) | \(v_p(E_*)=1\)，故 \(v_p(|U|^2)=2\) |

两组只差一个 \(p\) 位。复验把它们与六个物理位置的同一套局部坐标拼接，得到模 \(M=675000972338472822528\) 的两个方向类。设拼接后的代表为 \((r_0,s_0)\)。取公共步长 \(J\) 为 \(M\) 与两组 \(|r_0-2|\) 的最小公倍数，则
\[
m=1+Jt,\qquad r=2m+r_0-2,\qquad s=m+s_0-1
\]
给出两条无限约分方向比序列，均趋于 \(2+i\)，且保持各自的全部局部读数。

对原生固定指数，在 \(100\le t\le2^{\lfloor C/4\rfloor}\) 内，可再取整数 \(v\) 满足 \(v\equiv v_0\bmod M\)、\(v\equiv0\bmod m\)，并靠近实向量 \((\sqrt{D_1}/2,0)\)。格步 \(Mm\) 小于所需实尺度，故两个差向量都是整数，联立重建的有理 \(z\) 满足 \(0<|z|^2<H/G\)，并在六个物理位置局部坐标整且读数正确。第一类仍全被 \(h_1\) 的精确估值 \(2\) 排除。第二类仅通过此惰性门，**原尺度整数坐标仍须完整高斯除法**。无限的是方向比序列，原生普通窗内用到的是明确的有限参数段。


# Additional exact integral-coordinate gate when v=m u



`depth.py` 的构造取 \(v=mu\)，其中 \(u\in\mathbb Z[i]\)。因此两个差向量 \(2mu,(r+is)u\) 已是整数。令 \(D_1,D_2\) 为两个原生归一化差值，并记
\[
F_1=sD_1/2+i(mD_2-rD_1/2),\qquad
A=-2ms+i(2mr-r^2-s^2).
\]
上一轮消元在这里化成
\[
2s\,\bar u\,z=F_1/m+A|u|^2.
\]
如果 \(z\) 为整数，必有 \(m\mid F_1\)。由于 \(m\) 为奇数、\(\gcd(m,r,s)=1\)，这等价于 **\(m\mid D_1\)**。通过这一步后，记 \(B_1=F_1/m\)。实际整数提升的剩余充要条件是
\[
\bar u\mid B_1,\qquad B_1/\bar u+Au\equiv0\pmod{2s}
\quad\text{于 }\mathbb Z[i].
\]
此时 \(z=(B_1/\bar u+Au)/(2s)\)，三个坐标由同一次除法确定。

这个新门确实切掉正对照族的一段。原生 \(D_1\equiv8\bmod41\)，而脚本的 \(J\equiv37\bmod41\)。所以 \(t\equiv31\bmod41\) 时，\(m=1+Jt\) 被 \(41\) 整除，整数提升失败。首个 \(t\ge100\) 的例子是 \(113\)。它仍在上一轮六标记、惰性正对照和普通实高度的参数范围内。这个障碍适用于明确选取 \(v\in m\mathbb Z[i]\) 的子族。原生普通高度的三组实际整数坐标仍未判定。
## Replay

Run `python3 -I -S -B depth.py` with the included `verify.py`. It verifies the exact original congruences and finite reconstructed rational coordinates and distinguishes the two inert valuations while preserving all six marks. The native ratio sequence gives only a finite real-height segment at the fixed native exponents; neither control proves full integer coordinates.
