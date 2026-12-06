**原斜率 \((12768,1710)/2297\) 的整数中心全族被排除。** 对每个 \(Z,x,w\in\mathbb Z\)，该斜率的配平方中心 \(G\) 都满足 \(f\ne G^2\)。模 \(3\) 已足够，且证明不限制偏移大小。相同判据还排除另外两条 \(B=2297\) 斜率及 \((16472,6106)/3061\) 的中心等式。

冻结轨道上的原候选仍通过 \(2297^4\) 平方比较，且 \(f\equiv1\pmod3\)。失败的是**同一真实中心** \(G\equiv0\pmod3\)。因此这是整数恢复式的障碍，单独筛 \(f\) 的模 \(3\) 平方性不会发现它。

### 分母与剩余式

取斜率 \((A,C)/B\)，写
\[
g=\gcd(A,C),\qquad (r,s)=(A,C)/g,\qquad d=r^2+s^2,\qquad n=g^2d,
\]
并设 \(L=\sqrt{n(100B^2+11n)}\in\mathbb Z_{>0}\)、\(h=n/L\)、\(\alpha=n/B^2\)。令 \(N=x^2+w^2\) 及 \(f=N(100Z^2+18+11N)-4\)。这里 \(G\) 由沿 \((Z,x,w)+T(B,A,C)\) 展开 \(f\)，再匹配 \((LT^2+g_1T+G)^2\) 的前三个系数确定。

用可逆坐标 \(\mu=rx+sw,\ J=rw-sx\)，定义
\[
\tau=\frac{B\mu}{gd}-Z,\qquad \kappa=\frac{BJ}{gd},
\qquad y=10h\tau,\qquad
V=h\left(9+\frac{11}{2}y^2-50\kappa^2\right)-10yZ .
\]
沿直线有 \(N(T)=\alpha((Z+BT+\tau)^2+\kappa^2)\)。配系数得第一个恒等式，代入并用 \(h^{-2}=11+100/\alpha\) 得第二个：
\[
G=\frac{N-y^2}{h}+V,\qquad
f-G^2=11y^4+(100Z^2+18)y^2-4-V^2.
\]

取奇素数 \(p\nmid10Bd\)，令 \(e_p=v_p(g)>0\)。则 \(v_p(L)=v_p(h)=e_p\)。在
\(y=(10Bg/L)\mu-10hZ\) 中，\(\mu\) 的系数平方模 \(p^{2e_p}\) 等于 \(1/d\)，所以 \((\mu^2/d-y^2)/h\in\mathbb Z_p\)。把 \(N=(\mu^2+J^2)/d\) 代回 \(G\)，剩余的 \(J^2\) 系数为
\[
\frac{50+11\alpha}{(100+11\alpha)dh},
\]
其赋值恰为 \(-e_p\)。因此
\[
\boxed{G\in\mathbb Z_p\iff 2v_p(J)\ge e_p.}
\]
不满足时，\(G^2\) 的负赋值已经与整数 \(f\) 矛盾。满足且 \(e_p\) 为奇数时，\(h\kappa^2\in p\mathbb Z_p\)，故 \(V\equiv-10yZ\pmod p\)，目标项完全消去：
\[
\boxed{f-G^2\equiv11y^4+18y^2-4\pmod p.}
\]

| \((A,C)/B\) | \(g\) | 所用 \(p\) | 四次门在 \(\mathbb F_p\) 的根数 |
|---|---:|---:|---:|
| \((12768,1710)/2297\) | 114 | 3 | 0 |
| \((12882,0)/2297\) | 12882 | 3 | 0 |
| \((11704,5054)/2297\) | 266 | 7 | 0 |
| \((16472,6106)/3061\) | 142 | 71 | 0 |

四行均有 \(e_p=1\)。在 \(3,7\)，把门视为 \(y^2\) 的二次式，其判别式 \(500\) 为非平方。在 \(71\)，两个 \(y^2\) 候选为 \(65,56\)，均为非平方。

Replay: `python3 -I -B verify.py`. The protected (2297^4) control and failure with the same actual center mod 3 are replayed, as well as the inherited nine positives and 47 negatives. The exclusions refer only to `f=G^2` and any near-root window that forces equality with this center, not square roots outside that window.
