**在 \(h=17,\ r=457^a,\ |\log r-\ell|\le2\cdot10^7\) 的窄廊内，已完整排除前 40 个冻结指数 \(k=0,\ldots,39\)。** 我把既有 30 门 CRT 接到精确廊道端点，再用三个由 \(457^{2a}\pm1\) 导出的固定合数做 Jacobi 判别。没有增加素数扫描。第一个剩余点在 \(k=40\)，其整数平方测试仍未决。

### 完整的低候选搜索

取 \(\ell=2(R+Mk)\)。用有理数上下界夹住 \(\log457\)，可认证每个 \(k\) 的整数指数区间。区间约有 653 万个整数。先前的 30 门账本只保留 762 个模 \(2650725\) 的共享相位，因此每个 \(k\) 实际只需检查约 1880 个指数。

对通过者再用以下固定因子。设 \(b=457\)，标量整数为
\[
F=11(17r^2)^2+(100Z^2+18)17r^2-4.
\]

- \(a\) 为奇数时，\(N_-=(b^2+1)/2=104425\) 整除 \(r^2+1\)。于是 \(F\equiv2869-1700Z^2\bmod N_-\)。
- \(3\mid a\) 时，\(N_3=b^2+b+1=209307\) 和 \(N_6=b^2-b+1=208393\) 都整除 \(b^6-1\)，进而整除 \(r^2-1\)。于是 \(F\equiv3481+1700Z^2\) 模这两个因子。

Jacobi 值为 \(-1\) 就严格否决整数平方。在 \(k=36\)，后两个因子各给 \(-1\)，乘起来却是 \(+1\)。所以保留这两个因子比只测试 \(b^6-1\) 的奇部更强。

| 冻结 \(k\) | 30 门到模素数留下的指数数 | 最终结果 |
|---:|---:|---|
| 12 | 1 | \(N_-\) 否决 |
| 14 | 1 | 原 467 零节点的真实赋值为一，否决 |
| 20 | 1 | \(N_3\) 否决 |
| 33 | 2 | 两者均被 \(N_3\) 否决 |
| 36 | 1 | \(N_3,N_6\) 各自否决 |
| 40 | 1 | 30 门均为单位平方，两个适用的 Jacobi 值均为 \(+1\) |

其余 \(0\le k\le40\) 未留下模素数候选。首个未决指数为
```text
k = 40
a = 14404917634551285433398242461121965466931194054175902784810918200154332721789448111147688246557610572608254555226122676
```

### 剩余点的一个候选整数测试

取 \(Q=r^{20}\)。在上述窄廊内，\(\log\beta<18.5\) 和原冻结高度给出
\[
0<F<(100r\beta^\ell)^2<Q^2/4.
\]
因为 \(F\equiv-4\bmod457\)，模 \(Q\) 恰有两个相反的 Hensel 根。任选一个标准代表 \(\rho\)，置 \(s=\min(\rho,Q-\rho)\)。则
\[
\boxed{F\text{ 是整数平方}\iff s^2\equiv F\pmod{Q^2}.}
\]
理由是 \(s^2\) 和 \(F\) 都小于 \(Q^2/4\)。这个测试只需一个整数候选，且可以仅通过模 \(Q^2\) 的 Pell 幂计算右端。它在首个未决点仍需约 \(10^{119}\) 位的模数，本轮没有执行。

我复跑了原 9+47 与首 48 门，并核对 \(2t+73\equiv4259\cdot4017\bmod4259^2\)。下列脚本复验有限前缀及 \(k=40\) 的剩余相位。 [固定 9+47 验证器](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [固定首 48 门验证器](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0d40319296216/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

运行 `python3 -I -B check.py verify_nine.py verify.py`。

See `check.py`.

Independent root replay verifies the complete prefix, Jacobi controls, exact first survivor and β height constant. The single-candidate high-depth test for k=40 was not executed and the k=40 case is explicitly unresolved.
