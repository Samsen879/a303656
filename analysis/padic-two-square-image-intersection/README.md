# Count intersections of two exact p-adic square images

Two distinct quadratic critical points can give overlapping images, even when their source disks are disjoint. **Count preimages by adding the two branch counts, and count passing targets by subtracting the intersection of the images.** The intersection depends on the separation of the critical values and three quadratic-character tests.

### Exact intersection formula

Let \(p\) be odd and suppose the two source disks have residue-preserving normal forms \(b_i+C_iw^2\), \(w\in\mathbb Z_p\). Write
\[
C_i=p^{s_i}e_i,\qquad \epsilon_i=\chi(e_i),\qquad
E_i=\{s_i,s_i+2,s_i+4,\ldots\},
\]
where \(\chi\) is the quadratic character modulo \(p\). The image \(S_i\) consists of \(b_i\) and the shells about \(b_i\) whose valuation lies in \(E_i\) and whose unit part has character \(\epsilon_i\).

Write \(S_{i,k}\) for the image modulo \(p^k\). A shell of valuation \(r<k\) and specified character has size
\[
m_k(r)=\frac{p-1}{2}\,p^{k-r-1}.
\]
If \(b_1\equiv b_2\bmod p^k\), the intersection contains the common central residue and precisely the common shells with matching character:
\[
|S_{1,k}\cap S_{2,k}|
=1+\mathbf1_{\epsilon_1=\epsilon_2}
\sum_{\substack{r<k\\r\in E_1\cap E_2}}m_k(r).
\]

Otherwise put \(d=v_p(b_2-b_1)<k\) and \(\Delta=(b_2-b_1)/p^d\bmod p\). The following contributions are disjoint. Sum the rows whose conditions hold.

| Part of the intersection | Condition | Contribution |
|---|---|---:|
| Common shells of valuation \(r<d\) | \(\epsilon_1=\epsilon_2\) | \(\displaystyle\sum_{\substack{r<d\\r\in E_1\cap E_2}}m_k(r)\) |
| Both valuations equal \(d\) | \(d\in E_1\cap E_2\) | \(Kp^{k-d-1}\) |
| Closer to \(b_2\) than valuation \(d\), including \(b_2\bmod p^k\) | \(d\in E_1,\ \chi(\Delta)=\epsilon_1\) | \(\displaystyle1+\sum_{\substack{d<r<k\\r\in E_2}}m_k(r)\) |
| Closer to \(b_1\) than valuation \(d\), including \(b_1\bmod p^k\) | \(d\in E_2,\ \chi(-\Delta)=\epsilon_2\) | \(\displaystyle1+\sum_{\substack{d<r<k\\r\in E_1}}m_k(r)\) |

Here
\[
K=\frac{p-2-\epsilon_1\chi(\Delta)-\epsilon_2\chi(-\Delta)-\epsilon_1\epsilon_2}{4}.
\]
The valuation cases follow from the ultrametric inequality. In the equal-\(d\) case, the leading digit \(a=(t-b_1)/p^d\bmod p\) must avoid \(0,\Delta\) and satisfy \(\chi(a)=\epsilon_1,\ \chi(a-\Delta)=\epsilon_2\). Expanding the two character indicators gives \(K\). The product sum is \(\sum_a\chi(a(a-\Delta))=-1\): completing the square reduces its point count to \((x-z)(x+z)=\Delta^2\), which has \(p-1\) solutions.

For additive Haar measure, replace \(m_k(r)\) by \((p-1)/(2p^{r+1})\), replace \(Kp^{k-d-1}\) by \(K/p^{d+1}\), and drop the central singleton contributions. Extend the shell sums to all eligible valuations. The union measure is
\[
\mu(S_1\cup S_2)
=\frac{p}{2(p+1)}\bigl(p^{-s_1}+p^{-s_2}\bigr)-\mu(S_1\cap S_2).
\]
At finite precision the same inclusion-exclusion applies, with \(|S_{i,k}|=1+\sum_{r\in E_i,\ r<k}m_k(r)\).

### Checked example with two critical disks

Take \(p=11\) and
\[
F(x)=(x^2-1)^2+\frac{p^2}{4}(3x-x^3)
\]
on the union of \(x\equiv-1\) and \(x\equiv1\bmod p\). Each disk has a quadratic critical point at its center. The critical values are \(b_1=-p^2/2\) and \(b_2=p^2/2\). On substituting \(x=\pm1+pz\), the quadratic coefficient is \(4p^2\bmod p^3\), and higher terms have at least one extra factor of \(p\). Thus the images are \(b_i+p^2\mathbb Z_p^2\), inside the same target ball.

After subtracting \(b_1\) and dividing by \(p^2\), the two image sets are squares and \(1+\) squares. Their common first digits modulo 11 are \(1,4,5\). Over digits 4 and 5, both conditions are unit-square conditions, so all higher digits are free. Over digit 1, the second condition requires the offset from 1 to be a square divisible by 11. This gives a direct finite check:

| Target precision | Size of each image | Intersection | Union |
|---|---:|---:|---:|
| \(11^4\) | 56 | \(2\cdot11+1=23\) | 89 |
| \(11^5\) | 611 | \(2\cdot11^2+6=248\) | 974 |

The intersection has Haar measure \(49/31944\), and the union has measure \(193/31944\). As a fiber check, at \(t=b_2\bmod11^4\) the first disk contributes \(2\cdot11=22\) original source residues and the second contributes \(11^2=121\), for **143 preimages of one passing target**. This separates the uniform-target pass probability from the pushforward obtained by sampling source points.

Run `python3 -I -S -B verify.py`. The finite checker enumerates hundreds of square-shell cases and both polynomial residue disks.
