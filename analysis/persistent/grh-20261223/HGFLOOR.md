# 无穷段人数假设的最低一档

## 1. 需要检查哪个集合

本篇只用于 [ORDSCALE (1593)–(1595)](ORDSCALE.md) 的低档。若 $D>300001,\ z\le17$，则原输入要求人数为零。考虑把 $z\le18$ 合在一起，允许其中一颗。为在 (12) 付款，单颗要有一个可用的命中率上界。有限核查的目标为
$$
 \begin{gathered}
    p>2^{39}\ \text{为惰性素数},\qquad
    h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\\
                              hg\ge 2^{27}.
 \end{gathered}                                                       \tag{1599}
$$
正式应用只要求 $p>2^{226}$。本次固定截断的检验不推测任何随 $p$ 增长的阶下界。以下列明已经覆盖的 $(h,g)$ 范围。

## 2. 按较小阶作有限检查（P-GRH-83 续，FINITE COMPUTATION）

两个阶都是奇数。令 $u=\min(h,g), v=\max(h,g)$。若 $h\le g$，取 $x=3,b=25$，允许 $v=u$；若 $h>g$，取 $x=5,b=9$，要求 $v>u$。对 $uv<2^k$，必有 $u^2<2^k$。令 $s=\pm1$ 为 $x^u\bmod p$ 的值。由 [COMPLETE §1.1](COMPLETE.md)，$x=3,3\mid u$ 时只须 $s=-1$，$x=5,5\mid u$ 时只须 $s=1$，因 $u$ 奇而 $p\equiv3\bmod4$。对其余 $u$ 保留两支。

定义
$$
         m(x,u,s)=\prod_{d\mid u}(x^d-s)^{\mu(u/d)} .
$$
程序逐个核验正整数整除，复核程序按 $x^u-s=\prod_{d\mid u}m(x,d,s)$ 独立递推。由于 $\operatorname{ord}_p(x^2)=u$，$p$ 不整除任何真因子 $d\mid u$ 对应的 $x^d-s$，故 $p\mid m(x,u,s)$。当 $m\le2^J$ 时排除 $p>2^J$。

取 $V$ 为 $\lfloor(2^k-1)/u\rfloor$ 以内最大的奇数。令 $v_0$ 为大于 $V/3$ 的最小奇数，再分别与 $u$、$u+2$ 取大，按两种轴序使用。若 $V$ 小于相应下限，跳过整组。任何原本允许的 $v$ 的不超过 $V$ 的最大奇倍数 $w$ 在 $[v_0,V]$ 内，否则 $3w$ 仍合格。因此只需算
$$
           r=\gcd\left(m,\ \prod_{w=v_0,v_0+2,\ldots,V}(b^w-1)\right).
                                                                        \tag{1600}
$$
目标素数必整除 $r$。程序从 $y=b^{v_0}\bmod m,\ Z=1$ 起，反复按 $Z\gets (Zy-Z)\bmod m,\ y\gets b^2y\bmod m$ 更新直至结束或 $Z=0$。只输出 $r>1$ 的行。复核 $r\le2^J$ 或给出一串因子，核乘积等于 $r$ 且每个因子 $\le2^J$。不要求这些因子是素数。

本篇的有限计算需重放 C++ 才能认证全部空行，不能只看输出名单。GMP 用于大整数，$k\le27$ 的循环端点和总次数用 64 位无符号数。总次数不超过 $4\cdot2^{14}\cdot2^{27}$。小表复核对每个 $u$ 的全部允许 $v$ 相乘，不做奇倍数压缩，逐项检查两个 gcd 有相同素因子支撑。若 $r$ 是压缩值，$w$ 是完整值，则 $r\mid w$ 且 $w\mid r^{1+\lfloor\lg w\rfloor}$ 即可。

### 2.1 小表

$k=17,J=0$。较小阶取 $1\le u<362$ 全部奇数，因为 $362^2<2^{17}<363^2$。共 628 组，计算覆盖 540332 个候选指数，195 个非单位余数。Python 重算全部 195 个非空支撑及其余空行。用 fibrekit 检查 $7\le p\le2^{17}$，实际 $hg<2^{17}$ 的惰性素数共 120 颗，全部在指定行中。这里的 $p$ 上端只用于小表对照。

~~~sh
set -euo pipefail
bash code/hgfloor.sh 17 1 362 0
cmp .work/hgfloor_17_1_362_0.csv code/receipts/hgfloor_17_1_362_0.csv
python3 -I -B -S code/hgverify.py 17 0 1 362 | cmp - code/receipts/hgsmall.txt
~~~

### 2.2 $k=27,J=39$

$1\le u<1001$ 已核，1733 组，1687 组需做乘积，覆盖 285748499 个指数。853 个非单位余数中有 58 个超过 $2^{39}$，最大 71 位。hgverify 对这 58 个余数除出 74 个小因子，连同留下的因子一起最大为 510184964461。故 (1599) 在 $\min(h,g)\le1000$ 时成立。更大 $u$ 另核。

~~~sh
set -euo pipefail
bash code/hgfloor.sh 27 1 1001 39
cmp .work/hgfloor_27_1_1001_39.csv code/receipts/hgfloor_27_1_1001_39.csv
python3 -I -B -S code/hgverify.py 27 39 1 1001
~~~

### 2.3 接到 5000

$1\le u<5001$ 共 8667 组，8621 组执行乘积，410575028 个指数。2875 个非单位余数中 90 个超过 $2^{39}$，除出 111 个小因子后连同余因子在内最大仍为 510184964461。故在 (1599) 的范围内可排除 $\min(h,g)\le5000$ 的反例。新增四批的 CPU 秒为 163.952、222.277、266.561、307.308，最长 wall 为 1088.591 秒，峰值 2048 KiB。

~~~sh
set -euo pipefail
for a in 1001 2001 3001 4001; do
  b=$((a+1000))
  bash code/hgfloor.sh 27 "$a" "$b" 39
  f="hgfloor_27_$a""_$b""_39.csv"
  cmp ".work/$f" "code/receipts/$f"
done
python3 -I -B -S code/hgverify.py 27 39 1 1001 2001 3001 4001 5001 | cmp - code/receipts/hg5000.txt
~~~

### 2.4 全范围

$11585^2<2^{27}<11586^2$，因此最后一批已穷尽 $u$。12 批共有 20081 组，其中 46 组直接由 $m\le2^{39}$ 排除。其余 20035 组覆盖压缩后的 458259846 个指数。非单位余数共 4156 个，最大 71 位，超过 $2^{39}$ 的 96 个。对这些余数共除出 117 个小因子，所有部分连同余因子在内最大为 510184964461。于是 **(1599) 成立**。这给 [JOINTSCALE §4](JOINTSCALE.md) 使用 (1607) 所需的单颗价格，仍不限制高处这种素数的颗数。

最后七批的 wall 秒依次为 1256.010、1477.890、1353.106、1295.097、961.169、587.208、109.198，CPU 秒为 347.357、387.673、368.203、320.354、233.591、142.891、25.130，峰值 2176 KiB。复核总表用 8.378 wall 秒。重放时每批为独立计算。

~~~sh
set -euo pipefail
for a in 1 1001 2001 3001 4001 5001 6001 7001 8001 9001 10001 11001; do
  b=$((a+1000))
  if (( b>11586 )); then b=11586; fi
  bash code/hgfloor.sh 27 "$a" "$b" 39
  f="hgfloor_27_$a""_$b""_39.csv"
  cmp ".work/$f" "code/receipts/$f"
done
python3 -I -B -S code/hgverify.py 27 39 1 1001 2001 3001 4001 5001 6001 7001 8001 9001 10001 11001 11586 | cmp - code/receipts/hgfinal.txt
~~~
