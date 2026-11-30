# Certify 38 simultaneous Pell negative gates with shared-phase conflict screening

同一条整数子进程从 **33/47 提高到 38/47**。新增五门是 \(t+36,\ t+41,\ 2t+1,\ 2t+5,\ 2t+49\)。旧 33 门全部保留，包括 \(2t+73\equiv4259\cdot4017\pmod{4259^2}\)，以及 \(28224\mid t\)。复验逐一检查了新子进程的前四期，也检查了保证结论对整条子进程成立的周期条件。

### 共享指数模量怎么选

把旧公共指数写成 \(n=K+Hj\)。对某门 \(ct+e\)，设惯性素数 \(p\) 给出的浅层根是 \(j=a\bmod h\)。若 \(\gamma^{4Hh}\equiv1\pmod p\)，则模 \(p^2\) 有 \((1+pB)^u=1+puB\)。因此在这条根类上，
\[
(ct+e)/p\equiv r+bu\pmod p,\qquad j=a+hu.
\]
当 \(b\ne0\) 时，恰有一个 \(u\bmod p\) 要删。其余提升给出确切赋值一，每个都是模 \(hp\) 的一个指数类。

对已经选定的提升 \(j=a_i\bmod m_i\)，**共同指数存在当且仅当**每对都满足 \(a_i\equiv a_\ell\bmod\gcd(m_i,m_\ell)\)。因此可先按共享模因子拆分量，在分量内先查浅根投影，只有投影相容时才处理被删的提升数字。不同分量的证书可直接 CRT 合并。

用低种子 \(0\le Z\le8\) 生成候选时，实际检查了 58 个不同的门／素数组合，得到七条有可用提升的门。它们只有两个有边的分量，两者都给出严格反控：

| 分量 | 共享条件 | 冲突 |
|---|---|---|
| \(t+36\) 用 463，\(t+40\) 用 5039 | 指数周期共享 11 | 前者只许 \(j\equiv1\bmod11\)，后者只许 \(2,9\bmod11\) |
| \(2t+49,\ 2t+85\) 都用 11383 | 共享整个浅周期 1423 | 根集分别为 \(\{576,925\}\)、\(\{82,1419\}\)。两门之差也是 \(36\)，因此不可能都被 11383 整除 |

另三门是孤立点。**这七项候选里最多取五条**，下面的共同类达到五条。这个上界的范围是该候选池。

令
\[
J=1668949335538734107925535452875,\qquad
L=3623338860914118004227343159737 .
\]
取 \(j=J+Lr,\ r\ge0\)。五条新门的周期数据如下。末列表示 \(ct+e\equiv p\,r_p\pmod{p^2}\)。

| 门 | \(p\) | 浅周期 \(h\) | \(J\bmod hp\) | \(r_p\) |
|---|---:|---:|---:|---:|
| \(t+36\) | 463 | 11 | 1 | 305 |
| \(t+41\) | 2963 | 1481 | 248 | 164 |
| \(2t+1\) | 49627 | 2757 | 1502 | 43002 |
| \(2t+5\) | 383 | 191 | 34 | 18 |
| \(2t+49\) | 11383 | 1423 | 576 | 1102 |

剩余九门为 \(t+40\) 及 \(2t+e\)，其中 \(e=17,25,29,45,61,65,85,89\)。原曲线的 \(+2\) 两平方恒等式仍成立。这次增加的是五条负门证书。

### 标准库复验

以下代码从连分数重建原整数单位，重放两个冲突分量和五个新增周期，再逐门验收共同指数。旧门清单沿用原 H91 冻结定义。[原冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)


The verifier certifies the stated seven-option subpool's two conflicts, not exhaustive optimality over all small seed factorizations or other replacements. For affine lifting, raw reads depend on the real coordinate of the fourth power via Z²=(2 Re(gamma^(4n))-2)/(4D), which removes the fourth-power ambiguity.

Replay: `python3 -I -S -B verify.py`.
