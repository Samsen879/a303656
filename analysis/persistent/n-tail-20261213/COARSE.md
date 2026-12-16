# 实际阶否定未截断的高指数门槛

## 1. 有限反例（P-NTAIL-43 · FINITE COMPUTATION）

本节否定的是 [GROWTH.md (G16)](GROWTH.md) 的**新增假设** $S_{\rm high}$。它仍是 T 的充分条件，但不可用。原 (9)、(S8)、(H4)、(X12) 均不受此反例直接否定。取 $M=50000000000$。在 $p>400000000,\ p\equiv3\bmod4,\ D_p\le M$ 的真实素数中，只取两个不交部分。

1. $400000000<p\le20000000000$，且 $(p-1)/2$ 的素因子全都 $\le10000$，共 59273776 个。
2. [high299.csv](code/receipts/high299.csv) 所列 299 个互异素数，$20034824671\le p\le99557875099$。每个 $H_p<D_p$，最大 $D_p=49778937549$。

$D_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]\mid(p-1)/2$。原 schedule C 下，这两个面板只保留下述部分非负项即得
$$
 \mathcal E(R(M))\ \ge\
 \frac{131959564720284812+22965253988543062+18642260556795156}{2^{64}}
 >0.009409090220587>(97/1000)^2.                          \tag{C1}
$$
三个整数依次是第一部分的对角、第一部分共同约数 $\le1023$ 的非对角、第二部分的对角，均在每个原子先作下述扣除后向下取整。没有用形式构造或修改任何阶。

## 2. 向下扣除和平方和

用 (G12) 的 $U(D)$、$q=P^+(D)$。对 $q\le10000,\ D\le10^{12}$ 有 $U(D)<a_q$，$1000a_q$ 如下。

|$q$|3|5–7|11–13|17–31|37–97|101–251|257–997|1009–9973|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|$1000a_q$|685|342|158|101|70|43|27|21|

确实 $0<s_q\le1/4$，故以 $x_q=\max(1.09,0.69\lfloor\log_2 q\rfloor)\le\log q$ 有
$$
 U(D)\le\frac{\sqrt q(D/q)^{1/8}}{64x_q\sqrt{P(q,0)}},\qquad
 P(q,0)=\prod_{3\le\ell<q}\left(1+I(\ell)\frac{3\ell-1}{(\ell-1)^2}\right).
$$
此处用了 $D/q\ge1$ 及乘积随参数单调。`stress_sum.py` 的 `reserve` 对 1228 个 $q$ 递推向下到 $2^{-48}$ 的乘积，检验 $q^3 10^{12}<(64 x_q a_q)^8 P(q,0)^4$。对数下界用 `log_gap.py` 的有理级数。

第一部分每个 $p$ 取 $v_p=D_p/H_p-a_q$，第二部分取 $v_p=D_p/H_p-1$。若固定一个 $D$ 收到至少一个这样的项，已扣掉至少一份 $U(D)$，否则贡献为零。所以
$$ \sum_{p:\,D_p=D}v_p\ \le\ (A_D(V_M)-U(D))_+ . $$
这也覆盖两部分可能出现同一个 $D$ 的情形。令 $r_p=D_p/L_p$，$b$ 如 (S1)，$t_p=I(r_p)v_p/D_p$。由 (G2) 正展开，未取整的下界可选为
$$
 \sum_p \kappa_q\frac{r_p}{I(r_p)} t_p^2
 +\sum_q\kappa_q\sum_{\substack{e\in\mathcal R_q\\ e\le1023}}
 b(e)
 \sum_{\substack{p\ne p'\ \text{均在第一部分}\\ q_p=q_{p'}=q,\ e\mid r_p,\ e\mid r_{p'}}}
 t_p t_{p'} .                                                \tag{C2}
$$
第一和的 $q=q_p$；第二和为有序项。因 $b(e)>0$，即使没有计入同一 $r$ 上的大约数交叉项也合法。

## 3. 整数证书

`stress.cpp` 的 `visit` 分段取 $p=4i+3$，以奇素数 $l\le\sqrt{\mathrm{hi}}$ 的倍数筛合数，$l$ 自身略过。$4i+3$ 被 $l$ 整除的起始剩余为 $(l-3)/4$ 或 $(3l-3)/4$，依 $l\bmod4$ 为 3 或 1 而定。对每个 $l\le B$ 从 $i\equiv(l-1)/2\bmod l$ 的素数位置去尽 $(p-1)/2$ 中的 $l$。只收余积为 1 的位置，保留不同因子表。全部因子已知，按次序从 $(p-1)/2$ 逐个试删 $l$，删除判据为该底数以候选商为指数的幂模 $p$ 等于 1。每次保留阶的倍数，且一次删除失败后，以后除数更小亦不会成功。两个阶均按 fibrekit 的定义。

`stress_sum.cpp` 以 $w_p=\lfloor2^{60}t_p\rfloor$ 记录，按 $q,e$ 维护整数和 $s$，每次把 $2w_p s$ 加入整数交叉桶，再令 $s\gets s+w_p$。对角 $w_p^2$ 及各交叉桶均先右移 28 位，再乘各自的准确有理系数 $\kappa_q r_p/I(r_p)$ 或 $\kappa_q b(e)$，最终除以 $2^{28}$ 再取下整，得到 $2^{-64}$ 格子的 (C1)。原 (9) 的对角另以 $2^{-64}$ 向上相加，仅作对照。

**范围。** 两个主程序筛的上界不超过 $2\cdot10^{12}$，模乘用 128 位，$\sqrt{\mathrm{hi}}$ 的整数上端经平方复核；$D\le(p-1)/2$ 保证 lcm 可表示。$D\le H^2$，故 $D/H\le10^6$。每个候选不同因子数受 14 项的运行断言限制，$I(r)=u/v$ 的分子、分母分别检查 $u\le2^{24},v\le3^{12}$。所以 $w_p$ 的分子 $2^{60}u(1000D/H-1000a_q)$ 及分母 $1000Dv$ 在 128 位内。$e\le1023$ 的局部 $b(e)$ 有分子 $\le e3^5$、分母 $\le4^5$，因为前五个奇素数乘积已经超过 1023。累重的 64 位、交叉桶和总和的 128 位溢出均事前检查。小窗用 Python 先按 $e$ 收集，直接计算 $(\sum w_p)^2-\sum w_p^2$，与逐行更新独立。

**第二部分独立验证。** `stress_witness.py` 对每行 $(p,h,g)$ 精确分解 $h,g$，各因子以试除判素，检验 $9^h=25^g=1\bmod p$ 及各素因子删除时幂减 1 和 $p$ 互素。任一素因子 $p'\mid p$ 上两阶于是都准确，$p'\ge D+1>\sqrt p$，故 $p$ 为素数。检查 $p\bmod4$、$p$ 界、互异性与两个阶另用 fibrekit 重算。第二部分的每个对角单独向下至 $2^{-64}$。浮点排序只用于找到一张表，不参与表的证明。

这 299 个素数单独的下界超过 $0.001010598969785$。对照计算为
$$
 B_{\text{299}}\le0.000001056512919,\quad
 \mathcal K(\text{299})\le0.000014874475671 .
$$
两式含所有同轮 pair 和对角，首式直接以 $10^{-19}$ 格点向上，次式用 (S3) 的有理阶梯和。第一部分仅原 (9) **对角**小于 $0.000332965822807$，没有由此推算该部分的完整原价。旧放宽失败的主要风险是 $\mathcal E$ 的单个对角放大 $D/H$ 倍，见 STAIRCAP.md §1。

## 4. 重放

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -std=c++17 -O3 -Wall -Wextra code/stress_sum.cpp -o .work/stress_sum
timeout 2200 .work/stress_sum 400000000 20000000000 10000 > .work/coarse20.txt
cmp .work/coarse20.txt code/receipts/coarse20.txt
python3 -I -B code/stress_sum.py .work/stress_sum .work/coarse20.txt
python3 -I -B code/stress_witness.py .work/coarse20.txt code/receipts/high299.csv
```

`stress_sum.py` 对五个小窗逐行复核，含 $e>1023$ 的截断。主窗有 430436107 个惰性素数，其中 59273776 个通过筛选，2672571 个 $H<D$，1227 个非空 top。在 `stress_witness.py` 中将 `.work/coarse20.txt` 换成 `code/receipts/coarse20.txt` 可只做合计与 299 个素数的独立检验。收据的 SHA-256 分别为 `f463549aeb023c583dfebb2e39196254fb5f25432106cf303604ca19bea06ac0` 与 `532ba1a504fd97f958b55f3481d70e25c86b55e0dfacff7e232649b084277814`。

可选的定位命令为

```sh
g++ -std=c++17 -O3 -Wall -Wextra code/stress.cpp -o .work/finder
timeout 1700 .work/finder 20000000000 100000000000 2000 6000 > .work/stress100.csv
head -n 300 .work/stress100.csv > .work/high299.csv
python3 -I -B code/stress_witness.py .work/coarse20.txt .work/high299.csv
```

只需 (C1) 的整数验证。在不同工具链中，若 locator 的浮点平局选出不同表，可直接采用上述固定的 299 行。

## 5. 连异素数项也不需要（P-NTAIL-44 · FINITE COMPUTATION）

另取 $M=200000000000$，保留 §1 第一部分，将第二部分**替换**为

* $20000000000<p\le100000000000$，且 $(p-1)/2$ 为 4000-smooth 的全部惰性素数。共 81683948 个，4367832 个 $H<D$，548 个非空 top。
* [high24.csv](code/receipts/high24.csv) 所列 24 个互异素数，$102541689667\le p\le336555236711$，最大 $D=168277618355$。

前两个完整区间按 $D/H-a_q$ 扣减，24 个素数按 $D/H-1$ 扣减。三个集合两两不交。**忽略全部异素数项**，在 (C2) 只取第一和，就有
$$
 \mathcal E(R(M))\ \ge\
 \frac{131959564720284812+33944659393034423+7723444609340333}{2^{64}}
 >0.009412374781635>0.009409 .                                  \tag{C3}
$$
因此即使把旧放宽中的异素数代价全降到零，仍不能以这种对角使用原 $0.009409$ 门槛。真实原价不在此限。另一个检查是只取两个完整区间，保留各自的 (C2) 两和，不收跨区间 pair，合计已大于 $0.010323670233774$。这两种重放均不把 high299 再计一次。

计算与证明同 §§2–3。第二个完整区间中 $1617929707$ 个惰性素数经过光滑性筛。新增 24 行均以独立的幂、gcd 和素性条件检验。接 §4 重放

```sh
timeout 3800 .work/stress_sum 20000000000 100000000000 4000 > .work/coarse100.txt
cmp .work/coarse100.txt code/receipts/coarse100.txt
python3 -I -B code/stress_sum.py .work/stress_sum .work/coarse20.txt .work/coarse100.txt
python3 -I -B code/stress_witness.py .work/coarse20.txt code/receipts/high299.csv .work/coarse100.txt code/receipts/high24.csv
```

新增定位表可用 `timeout 3600 .work/finder 100000000000 400000000000 1250 12000 > .work/stress400.csv` 后取含表头的前 25 行。两个新增小收据 SHA-256 分别为 `e37adf28d0f2131fa608fe0edc235c0b6dcc3e53d35a1cc7f81d0c3bc5221594` 和 `778d2a65b12f8eadae3b42b43fee6677a87e6632ac8c1ebc6e01406774fca5cd`。
