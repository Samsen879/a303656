# A direct inert-factor phase obstruction for Pell-250 +20

**Two inert primes give a disjoint exclusion on \(k\equiv21\bmod89\) of the frozen Pell-250 progression.** In one common period, 1423 excludes \(28{,}626{,}282\) classes and 491 excludes a further 980 inside its complement. Exactly \(19{,}151\) classes survive these depth-two tests. One surviving progression has valuation exactly two at both primes. Its \(+20\) norm status remains open. [Original nine-positive progression](https://github.com/Samsen879/a303656/pull/213)

### Direct norm obstruction

For the original index \(R+Mk\), write \((Y,Z)\) for the coordinates of \(\beta^{2(R+Mk)}\), where \(\beta=39480499+2496966\sqrt{250}\). Thus \(Z\) is the original doubled Pell coordinate, and
\[
t+20=20F_+F_-,\qquad F_\pm=5Z^2+1\pm Z.
\]
The two factors are odd and coprime: both are \(1\bmod Z\) and their difference is \(2Z\). An exact valuation one at either inert prime therefore excludes **every** two-square representation of \(t+20\) at that index.

For \(p\) in the table, let \(h\) be the order of \(\beta^{2M}\bmod p\). A row \((r,\sigma)\) means that the factor \(F_\sigma\) vanishes at \(k\equiv r\bmod h\). Along \(k=r+hj\), the table gives the affine value of \(F_\sigma/p\bmod p\).

| \(p\) | \(h\) | \(r,\sigma\) | \(F_\sigma/p\bmod p\) | Unique lift where \(p^2\mid F_\sigma\), modulo \(ph\) |
|---:|---:|---|---|---:|
| 1423 | 89 | \(21,+\) | \(327+480j\) | 2335 |
| 1423 | 89 | \(59,-\) | \(1080+943j\) | 31921 |
| 491 | 41 | \(1,-\) | \(228+24j\) | 9677 |
| 491 | 41 | \(33,+\) | \(381+467j\) | 8233 |

These are all the roots modulo the respective tame periods. To check the slopes, write \(\beta^{2Mh}\equiv(1,p\gamma)\bmod p^2\). Then \(Z\) changes by \(p\gamma Yj\bmod p^2\), giving slope \((10Z+\sigma)\gamma Y\bmod p\). Here \(\gamma=1236\) at 1423 and \(105\) at 491. The orders grow exactly to \(126647=89\cdot1423\) and \(20131=41\cdot491\), respectively.

There is also a general check on this derivative for the frozen orbit. A stationary factor root at an inert prime would require \(p=19\) from \(10Z+\sigma=0\), or \(p=2411\) from \(Y=0\). In the latter case \(250Z^2=-1\) and \(F_\sigma=0\) imply \(49^2+10=0\bmod p\). The frozen orbit has \(Z=0\bmod19\) and is constant at \((Y,Z)=(254,1296)\bmod2411\). Thus whenever an inert factor root has order growth by \(p\), its depth-two slope is nonzero.

### Disjoint cover and surviving phase

On \(\mathcal P=\{k\equiv21\bmod89\}\), take the exclusions in this order:

1. **1423** covers every class except \(k\equiv2335\bmod126647\).
2. **491**, inside that exception, covers \(k\equiv1\bmod41\) except \(9677\bmod20131\), and \(k\equiv33\bmod41\) except \(8233\bmod20131\).

The two depth-two periods are coprime. The common period is \(2{,}549{,}530{,}757\), with \(28{,}646{,}413\) classes in \(\mathcal P\). Before assigning priority, the two valuation-one sets overlap in exactly \(1422\cdot980=1{,}393{,}560\) classes there. After assigning priority the deletions are disjoint, with counts \(28{,}626{,}282\) and 980. The complement consists exactly of the 1423 exception paired with the \(20131-980=19151\) residues surviving the 491 test.

A stronger local survivor is \(k_*=345115410\), which meets **both** corresponding tame roots and **both** exceptional lifts. Direct computation gives
\[
F_+(k_*)\equiv128\cdot1423^2\bmod1423^3,\qquad
F_-(k_*)\equiv165\cdot491^2\bmod491^3.
\]
Both valuations are exactly two throughout \(k\equiv k_*\bmod1781339293200601\). Every index here remains on the original progression, and the full replay verifies all 47 negative gates, including \(2t+73\equiv17108403\bmod4259^2\).

Run `python3 verify.py`. This checks both factor phases, the original full negative gate panel, and the exactly even valuation control. Exclusion is direct (not limited to shared coordinates). Survival at the two named primes does not establish a norm.
