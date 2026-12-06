# Four matching crossed periods in the direct Pell-250 +20 norm screen

**All four crossed-period cuts are verified on the original Pell-250 progression inside \(k\equiv21\pmod{89}\).** Each supplied index has \(v_{1423}(t+20)=2\), \(v_{491}(t+20)=0\), and \(v_q(t+20)=1\) for its designated prime. At that index the other three new primes have valuation zero. All 47 original negative gates still hold, including \(v_{4259}(2t+73)=1\).

### Exact cuts

Keep the frozen \(R,M\) in the replay below. Write
\[
Y+Z\sqrt{250}=(39480499+2496966\sqrt{250})^{2(R+Mk)},\qquad
t=500Z^4+180Z^2.
\]
Then \(t+20=20F_+F_-\), where \(F_s=5Z^2+sZ+1\). The factors \(F_+,F_-\) are odd and coprime, since their difference is \(2Z\) and both are \(1\bmod Z\).

For each row, \(h=1423\tau=(q-1)/2\) is the **exact** order of the Pell step modulo \(q\). The listed \(r\) is the only zero of either factor in a full tame period whose index is \(912\bmod1423\). On \(k=r+hj\), the quotient \(F_s(k)/q\bmod q\) is \(a+bj\bmod q\), with unique zero \(j_*\).

| \(q\) | \(\tau\) | \((r,s)\) | \(a\) | \(b\) | \(j_*\) |
|---:|---:|---:|---:|---:|---:|
| 662409347 | 232751 | \(320681077,-\) | 393296012 | 228888058 | 310045377 |
| 1609888283 | 565667 | \(146477417,+\) | 512639585 | 500544183 | 532944433 |
| 1802847083 | 633467 | \(184831536,+\) | 635431154 | 1077958919 | 1610827175 |
| 2118992147 | 744551 | \(907079455,+\) | 779595702 | 180038482 | 37901298 |

The last \(\tau\) is composite, \(744551=37\cdot20123\). Both factors enter the exact-order check. The four literal controls give the following nonzero quotient residues.

| \(k\) | \(F_+(k)/1423^2\bmod1423\) | \(k\bmod41\) | \(F_s(k)/q\bmod q\) |
|---:|---:|---:|---:|
| 11250435286 | 933 | 26 | 660099109 |
| 57297511428 | 1224 | 30 | 633734352 |
| 26326114225 | 974 | 39 | 1247839394 |
| 63417347762 | 884 | 23 | 806905405 |

To certify completeness, solve \(Z=(-s\pm\sqrt{-19})/10\) and \(Y^2=1+250Z^2\) over \(\mathbf F_q\). At all four primes \(d=\sqrt{250}\) exists. The map \((Y,Z)\mapsto Y+dZ\) identifies the norm-one group with \(\mathbf F_q^\times\). Dividing by the orbit’s initial value and raising to \(h\) tests subgroup membership exactly. The full replay recovers the addresses by baby-step giant-step. The shorter inline replay certifies the same complete sets by comparing all subgroup members with the supplied addresses.

For the all-depth lift, write \(G=\beta^{2M}\). The verified equality \(G^h=(1,q\gamma)\bmod q^2\) has \(\gamma\ne0\bmod q\). Binomial expansion gives \(G^{h q^m}=(1,q^{m+1}\gamma)\bmod q^{m+2}\) for every \(m\ge0\). At a tame zero, changing the \(m\)-th digit of \(j\) therefore changes the next quotient digit by the unit \(b=(10Z+s)\gamma Y\bmod q\). Thus there is exactly one \(q\)-adic root \(\alpha\) in that branch, and \(v_q(F_s(k))=1+v_q(j-\alpha)\). The odd-valuation fraction in the active branch is \(q/(q+1)\). The displayed \(j_*\) omits the depth-two zero from the valuation-one cut, while the all-depth formula accounts for its descendants.

### Exact joint density

Within \(k\equiv21\pmod{89}\), even \(1423\)-valuation forces \(k\equiv2335\pmod{89\cdot1423}\), hence \(k\equiv912\pmod{1423}\). The relative even-valuation fraction is \(1/1424\). The two roots modulo 41 for \(491\) give the second factor \(39/41+2/(41\cdot492)\).

After fixing the shared \(1423\)-digit there is one active class modulo each \(\tau\). The four \(\tau\)'s, four \(q\)'s, and \(89,41,1423,491\) are pairwise coprime. CRT therefore gives the exact **relative natural density inside \(k\equiv21\bmod89\)** of even valuation at all six tested primes:
\[
\boxed{
\frac{9595}{14362464}
\prod_{(q,\tau)}\left(1-\frac{q}{\tau(q+1)}\right).
}
\]
One can first apply CRT at finite depth and then take the limit. At each prime the unresolved tail consists of one residue class per active tame root, with density tending to zero. The loss from the four new cuts is approximately \(6.00315449973\cdot10^{-9}\) of the original index slice.  Survival gives the even-valuation conditions at these six primes. A tenth integer norm remains open.

Run `python3 verify.py`. This standalone verifier checks complete tame root sets, the four unshared literal obstructions, the exact density, and every original negative gate. It does not claim a surviving phase yields the tenth positive.
