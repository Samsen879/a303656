# A cyclic 5-adic unit event for the joint original two-square coordinates

**把 \(5^{86}\) 到 \(5^{90}\) 分支精确压成了一个循环单位群事件。** 它不分别为 \(X\) 和 \(Y\) 配局部根：命中后，同一组高斯因子取向直接恢复两坐标。但字面 \(C\) 的分裂因子权重仍未知，所以这不是无分解的判定。原 rank‑7 的 \(C\) **仍是 UNKNOWN**。

### 一个模和代替二元坐标搜索

保留原分子与 cofactor：
\[
N=3^{540}+5^{270}-3^{113}-5^{200}+7986363
  =21^2\cdot39929\,C.
\]
实算 \(\gcd(C,210\cdot39929)=1\)、\(C\equiv4\pmod5\)。因为 \(3,7\) 都是高斯惰性素数，若 \(X^2+Y^2=N\)，两个坐标必都被 \(21\) 整除。除掉 \(21\) 后，已知高斯因子为
\[
\gamma_0=100+173i,\qquad N(\gamma_0)=39929.
\]

令 \(F=5^h\)，取 \(\iota^2=-1\bmod F\) 且 \(\iota\equiv2\bmod5\)。对范数与 \(5\) 互素的高斯数 \(\gamma=a+bi\)，定义
\[
\Theta_h(\gamma)=\frac{a+\iota b}{a-\iota b}\pmod F,\qquad
L_h(\gamma)=\log_6\bigl(\Theta_h(\gamma)^4\bigr)
                   \pmod{5^{h-1}}.
\]
这里 \(6\) 生成模 \(5^h\) 的主单位群。\(L_h\) 对乘法可加，对共轭变号，对高斯单位为零。它可以逐位算出，只需反复使用
\[
6^{5^j}\equiv1+5^{j+1}\pmod{5^{j+2}}.
\]

**精确事件如下。** 首先，\(C\) 的全部惰性素因子必须有偶赋值。对每个分裂素数 \(p^{e_p}\parallel C\)，选一个高斯素因子 \(\pi_p\mid p\)，置 \(\ell_p=L_h(\pi_p)\)。令 \(\ell_0=L_h(\gamma_0)\)。则 \(N\) 有一组整数坐标、交换后满足 \(5^h\mid Y\)，当且仅当存在 \(0\le k_p\le e_p\) 使
\[
\boxed{\quad
\ell_0+\sum_{p\mid C,\ p\equiv1\bmod4}(2k_p-e_p)\ell_p
             \equiv0\pmod{5^{h-1}}.
\quad}
\]

证明是高斯唯一分解：取向 \(k_p\) 对应 \(\pi_p^{k_p}\bar\pi_p^{\,e_p-k_p}\)。已知因子 \(39929\) 的另一取向可通过共轭整个表示吸收。归一化后的总范数 \(39929C\equiv1\bmod5\)，故其 \(\Theta_h\bmod5\) 为 \(\pm1\)。在这两个分支内，\(\Theta_h^4=1\) 当且仅当 \(\Theta_h=\pm1\bmod F\)，分别等价于一个坐标被 \(F\) 整除。

因此命中模和后，乘回实际高斯因子和 \(21\)，再交换坐标即可得到真实 \((X,Y)\)。原二元参数随后由
\[
k=Y/F,\qquad j=(X-r)/F^2
\]
**同时**恢复，其中 \(r\) 取与 \(X\) 同号分支的模 \(F^2\) 根。任何具体圆弧限制都可直接检查恢复的整数坐标。若还要固定 \(3\)-进坐标类，同一批取向也可在 \((\mathbb Z[i]/3^{111})^\times\) 中记录 \(\gamma/\bar\gamma\)；此时须保留与 \(5\) 侧一致的单位选择。

### 字面靶值与严格对照

实算
\[
L_{90}(\gamma_0)=107046454299472295799254809308067479327472944875691610866926085.
\]
层 \(h=86,\ldots,90\) 的靶值由它直接约化，无需分别搜索。其 \(5\)-赋值恰为 \(1\)，所以若所有未知分裂因子的权重都被 \(25\) 整除，就能立即排除这些层。给定因子后，每个 \(k_p\) 也只需保留其权重周期内的代表，余下可作两半模和匹配。**目前缺的是字面 \(C\) 的权重，不是目标单位或提升精度。**

- **正控 \(C_+=689\)**。取 \(\pi_{13}=3+2i,\ \pi_{53}=7-2i\)。在 \(h=3\) 时，权重为 \(21,19\)，已知因子的权重为 \(10\)，三者之和为 \(0\bmod25\)。实际恢复 \(441\cdot39929\cdot689=23436^2+107625^2\)，且 \(125\mid107625\)。
- **严格分支反控 \(C_-=41189=142^2+145^2\)**。它是素数，且与 \(689\) 在模 \(3^4 5^3\) 下相同。其权重为 \(2\bmod25\)，而 \(10\pm2\) 都非零，故这个真范数的 \(h=3\) 分支没有坐标。相同的有理 \(3,5\) 剩余类不能决定单位事件。
- **范数反控 \(2189=11\cdot199\)**。\(v_{11}=1\)，所以不能跳过惰性偶赋值前提。


## Replay

Run `python3 -I -S -B replay.py`. The event is exact given Gaussian factor data. The actual original factor weights are unknown, so this is not a factorization-free rank-seven decision. Matched ordinary-prime residues on the positive and negative controls do not determine the orientation event.
