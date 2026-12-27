# 两轴各缺 1/4，与共同大素数开始分担

## 1. 分组定理（P-WALL-48 · PROVED）

设 $0<\epsilon\le.001,\ \xi=\epsilon^4,\ \theta=1/4-\epsilon$。正权列非增，总量 $T\in[1-\epsilon,1]$，最大 $Q\le.46$。仅当 $Q<\theta$，要求所有 $\ge\epsilon$ 的项彼此相差至少 $2\xi$。

可取两个不交的组 $A,B$，令其质量为 $a,b,\ s=a+b$，剩余为 $C$。记 $c_z$ 为 $C$ 中权重 $\ge z$ 的项的**总质量**。则
$$
  \theta\le a,b\le2\theta,\quad
  \begin{cases}
  s\le1/2,&\text{或}\\
  Q\ge\epsilon,\quad s\le1/2+Q-\xi,&\text{或}\\
  \exists z\ge\xi,\quad s\le c_z+3z-\xi .
  \end{cases}                                                     \tag{ZQ1}
$$
末种 $z$ 不超过 $Q$，而且可取为某一项的权。在任何构造中，组和达到 $\theta$ 后都可去掉多余项，直到不可再去，组和必 $\le2\theta$（每一单项 $\le.46$）。这样只会减小 $s$、增加或保持 $c_z$。

**直接情形。** 若 $Q\le\epsilon$，依次贪心补到 $\theta$，$s<2\theta+2\epsilon=1/2$。若 $Q\ge\theta$，第一组取 $Q$，第二组贪心补满，至多 $2\theta$，故 $s\le1/2+Q-2\epsilon$。

### 1.1 第一个能负担剩余部分的截点

下设 $\epsilon<Q<\theta$。令 $\Delta=T-4\theta\in[3\epsilon,4\epsilon]$。由大到小逐项放入高部，刚放入的项为 $y$，高部总质量为 $H$，低部余量为 $L$。在第一次满足
$$
                         L\le H+3y-\xi
$$
时停。最后一定能停。上一步未停，且上一个权 $\ge y$，故 $L+y>H-y+3y-\xi$。若在第一步就停也有此式，因 $T>3Q-\xi$。写
$$
    L=2\theta+\sigma,\quad H=2\theta+\Delta-\sigma,\qquad
        y+\Delta-\xi<2\sigma\le3y+\Delta-\xi .                   \tag{ZQ2}
$$
若低部能一分为二，各自至少 $\theta$，则取这两组，$c_y\ge H$，用末种即可。若 $y<\xi$，用 $s\le L\le T/2+(3y-\xi)/2\le1/2+\xi$ 和 $Q>\epsilon>2\xi$ 走第二种。

### 1.2 低部恰好不能一分为二

现低部没有和在 $[\theta,\theta+\sigma]$ 的子集。贪心补满可知 $\sigma<y$，故
$$
                         \sigma>\Delta-\xi>2\epsilon,\qquad 2\sigma>y .
$$
低部中 $\le\sigma$ 的项记为小项，总和 $t$。其余项按递增记 $x_1,\ldots,x_m\in(\sigma,y]$。任取这些 $x_i$ 的一组，若其和 $\le\theta+\sigma$，加上全部小项也必须 $<\theta$，否则逐个加小项就得到禁区内的和。故同一项数的组全都在同一侧，因为交换一项变化 $<y-\sigma<\sigma$。再取互补子集，两侧必须相反，否则低部总和不能是 $2\theta+\sigma$。所以 $m=2l+1$ 为奇数，任意 $l$ 项加 $t$ 仍 $<\theta$，任意 $l+1$ 项都 $>\theta+\sigma$。$l\ge1$，因为 $y<\theta$。

取最小的 $l+1$ 项作 $A$，
$$
          a=\theta+r,\qquad z=x_{l+2}>\sigma,\qquad
                         2r\le\sigma+z-t-\xi .                    \tag{ZQ3}
$$
末式是 $a$ 与剩余 $l$ 项和的差至多 $z-\xi$，把前 $l$ 项同后 $l$ 项配对，用至少一对相差 $\ge2\xi$ 即可。余下除了小项都 $\ge z$。

只要能取 $B$，使 $b\in[\theta,\theta+R]$，其中
$$
    G=\sigma-\Delta,\quad H=2\theta-G,\qquad
    R=\max\{(\Delta-t+3z-\xi)/2,\ 2\epsilon+Q-\xi\}-r ,
$$
即得 (ZQ1)。确实，第一种上界给 $2s\le T-t+3z-\xi$，且 $c_z\ge T-t-s$；第二种直接给 $s\le1/2+Q-\xi$。

**从高部取补集。** 由 (ZQ3) 和 $\Delta\le4\epsilon$，
$$
                R\ge z-G/2,\qquad
          G+2R\ge\max\{2z,\ 2Q-z-\xi\}>Q .                      \tag{ZQ4}
$$
最后一步若 $2z\le Q$，就用 $z>\xi$。若高部有子集落在 $[\theta,\theta+R]$，取它即可。若高部能分成两份都 $\le\theta$，两份相对 $\theta$ 的差额之和为 $G$。选差额 $d$ 大的一份，$G/2\le d\le G<z$，再加一项 $z$。所得超额 $z-d\le R$。

两者都不行时，对高部的每次二分总有一份 $>\theta+R$，另一份 $<\theta-G-R$。因此高部的所有子集和都要跳过闭区间 $[\theta-G-R,\theta+R]$。空集在左，全体在右，区间长 $G+2R>Q$，逐项相加不可能跳过。证毕。

## 2. 真素数的适用范围

按 [PACKING §2](PACKING.md) 的固定小素数截点、$S_{.46}$ 和 $n/F$ 的完整幂取 $\log_X$。保留该节排除 1–3。把排除 4 改为仅剔除对数在 $[\epsilon,1/4]$ 且差 $\le2\xi$ 的两颗不同素数。对固定 $\epsilon$，所有 $\ge\epsilon$ 的项最终都是单素数。按同一 (P8) 与 GROWTH §2 的求和，整段倒数和 $\le1/\epsilon$，给定第一颗后小段倒数和 $\le5\xi/\epsilon$，主项 $\le160\xi X/(\epsilon^2\log X)$，误差 $\le X^{1/2+1/4}$。故对固定截点和固定 $\epsilon$，不合格数
$$
             \le(160\epsilon^2+o(1))\, X/\log X .                \tag{ZQ5}
$$
总量 $T\ge1-\epsilon$ 最终成立。起点未有效化。这只是对 $p-1$ 的因子分解，没有指定原生 $9,25$ 的阶。

## 3. 扫描全部整数分拆并回代

从本目录运行 `python3 -I -B -S code/quarter.py`。用 $\epsilon=.001$。取 [PACKING §3](PACKING.md) 相同的最大项限制，整分拆 $x_1\ge\cdots\ge x_m$ 先变为 $10^6 x_i+m+1-i$，再归一到总量 1（中间一行归一到 $1-\epsilon$）。只检验**扰动后**的权，整数运算。逐个输出两组，查交集、两组区间、三种偿付之一。末种还核把 $z$ 向下取到最近的 $\xi/10$ 倍数后仍有 $\xi/2$ 余量。

|总量|分拆数|回代需要早于 top 的截点|其中走 §1.2 高部子集|
|---:|---:|---:|---:|
|36|15892|34|0|
|48|137979|37|0|
|56|498203|719|2|

第三列只指**这份分组**不满足 (Y2) 且未用低 $q$ 二阶范围 $s\le1/2$，并非所有分组都需要提前。第四列两个输入分别为 $(11,11,11,11,10,2)$ 和 $(11,11,11,11,10,1,1)$。另在 $(7,7,7,7,7,1)$ 与 $(11,11,11,11,11,1)$ 两例上走高部差额补一项。再取 12 种等份数从 5 至 1009，作同样扰动，9、13、17、21、49、57、201 份均用提前截点。
