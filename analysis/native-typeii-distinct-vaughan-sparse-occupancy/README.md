# Sparse actual read-prime occupancy in a distinct-Vaughan branch

Uses #956. The full progression background cancels signed, but taking absolute errors prime by prime is insufficient. The remaining actual occupied-prime signs are not bounded. Burgess comparison concerns only this prime-modulus axis and not a universal barrier.

**#956 的不同 Vaughan 素数分支中，可以消去完整进程的带符号背景，并把剩项精确缩到实际有命中的读素数。** 在代表指数盒，固定第一侧命中后，第二侧 \(1-O(X^{-.059+o(1)})\) 的候选读素数完全没有短窗命中。这给出一个严格障碍：逐素数取绝对误差会保留主尺度，即使两侧的 Vaughan 素数已经分开。仍未证明占用素数之间的带符号节省。 [#956 的不同 Vaughan 素数剩项](https://github.com/Samsen879/a303656/pull/956/files)

### 独立的真素数因子分支

固定第一侧实际 \((p,e_1)\) 及其 Vaughan 素数 \(h_1\)。写
\[
Z=z_p(e_1)+p b,\qquad D'=D_*+Cp b.
\]
在第二侧展开 \(e_2=h v\)，令 \(h\) 为满足 \(X^{.020}<h<X^{.030}\)、\((h,C)=1\) 的真素数。第一侧可取独立的 \(X^{.050}<h_1<X^{.060}\) 分支。两个分支都在 Vaughan 截断之上，且底素数互异。

固定一个实际 \(e_2\bmod C\) 分支后，\(v\) 读取 \(e_2\bar h\bmod C\)，端点由原 \(e_2\) 窗除以 \(h\) 得到。第二条真实除法为
\[
q\mid (D_*+Cp b)h v+w.
\tag{1}
\]
同一个 \(w\)、实际 \(b\) 窗和伴随素数门都保留。代表长度为 \(U=X^{.098+o(1)}\)、\(J=X^{.271+o(1)}\)、\(Q=X^{.428+o(1)}\)。这是一整个 Vaughan 分支：在有固定比例长度的原指数窗内，其总指数权为 \(\asymp J\log X\)，因为每个 \(h\) 读取 \(\asymp J/h\) 个 \(v\)，且该素数区间的 \(\sum_h(\log h)/h\asymp\log X\)。

### 哪一部分已消去

令 \(N_q\ge0\) 为 (1) 的实际占用权，含 \(\log h/r\)，将原符号 \(\chi_4(q)\) 单列。令 \(\mu_q\) 为对每个保留的 \((h,v,r)\) 用**完整模 \(q\) 密度** \(U/q\) 计算的权。它是精确的周期密度，因为 \(q\ne p\)、\(q\nmid C\)，且 \(0<hv=e_2<q\)。

在两条仿射形式非零的正肩部，固定 \((b,e_2)\) 后，第二条形式只有 \(O(1)\) 枚原尺度读素数。于是
\[
\#\{q:N_q>0\}\ll UJ,\qquad
\frac{\#\{q:N_q>0\}}{\#\{q\text{ 合格}\}}
\ll X^{-.059+o(1)}.
\]
这里取 #956 中有固定比例长度的 \(q\) 区间及相应的合法伴随素数区间。再限制 Vaughan 分支只会减少占用数。在该几何范围，\(\mu_q\asymp UJ/Q\)，故空素数单独就给出
\[
\sum_{q:N_q=0}|N_q-\mu_q|\gg UJ/\log X .
\]
这排除了逐 \(q\) 付绝对误差的路线。

保留符号时，完整进程背景可支付。固定乘积低模类后，真实 \((q,r)\) 的余类对 \((u,v)\mapsto(-u,-v)\) 保留乘积类并翻转 \(\chi_4(u)\)。固定模素数定理给出 \(\sum_q\chi_4(q)\mu_q=O_A(UJ(\log X)^{-A})\)。有命中素数上的背景本身又至多为 \(O((UJ)^2/Q)\) 乘对数幂。因此，**空素数的带符号背景也已消去**，余下的是
\[
\sum_{q:N_q>0}\chi_4(q)N_q
\]
这一实际占用和。 [原固定模带符号素数输入](https://github.com/Samsen879/a303656/pull/894/files)

直接在 (1) 的 \(b\) 轴使用 Burgess 也有明确尺度缺口。非主字符读取 \(\chi(D_*+Cp b)\)，可化为平移区间上的字符和。经典界要在这条轴上取得幂节省，至少需要 \(U>Q^{1/4+\eta}\)；实际为 \(X^{.098}\)，而 \(Q^{1/4}=X^{.107}\)。这个代入短缺 \(0.009\) 个指数，且仍未利用占用素数之间的相关。 [Burgess 的原始定理](https://doi.org/10.1112/plms/s3-13.1.524)

### 内联原生复验

同一第一侧命中及同一真实 \(b\) 窗中，原正号 \(q=48857\) 命中一次。另一个通过原低模和目标窗的负号 \(q=48239\) 完全为空。两侧使用不同的实际 Vaughan 素数 \(173,281\)。有限复验只核对占用和权的结构，渐近指数范围由上面的计数给出。

