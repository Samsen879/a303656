# Integral Pell descent and explicit excluded growing bands for the H91 norm

Start with the bounded positive oriented criterion of [#3164](https://github.com/Samsen879/a303656/commit/37f1eef3cb7d4a50e40096ea33fadbf121f9b2a6). On its original frozen progression, write Z=Z_(E+St), A=50Z²+9 and M=A²+44. The native modular Pell units at E and S give Z≡0 mod 88, Z≡3 mod 5; Z≥88 by the original height. The equations for R,D become, exactly, u²−11v²=M, u≡A+11 mod 44, v odd and u>0, using u=A+11R/2 and v=D/2. Conversely u≥sqrt(M)>A, so every such solution yields R>0 and R≡2 mod8.

Multiplication by (10+3sqrt(11))^±2 uses the matrix with diagonal 199 and off-diagonal ±660, ±60. It preserves the modulus 44 condition because u is even, 199≡23 mod 44 and 660≡0 mod44; it preserves odd v. If u>10sqrt(M), choose the sign opposite to v. Then u'=199u−660|v| is positive since 660/√11<199, and u'<u because |v|>3u/10. Thus the process terminates on a positive integer u≤10sqrt(M). A single unit step cannot replace it: it sends u≡A mod11 to −A and odd v to even v, with A≡9 mod11.

For the exact cutoff, 10A≤10sqrt(M)<10A+1/2 at these heights. Hence the bound becomes 11R≤18A. The value 900Z²/11 is an integer multiple of eight since 88 divides Z. The largest eligible R is therefore **900Z²/11+10**.

## Excluded families

For R=aZ²+b with (a,k)=(8,48) or (40,160), put P=k²Z²+(11a+100)b+18a. Expanding the square condition gives
`P²−k²D²=(100b−18a)²+16k²`. In each stated band P>0. The difference is positive, so if a square existed then 0<P−k|D|≤P. Because D≡2 mod4, it is at least the least positive residue of P−2k modulo 4k.

| a | Offset condition | Lower bound h for P−k abs(D) |
|---:|---|---:|
| 8 | b=2 mod 8, 10 abs(b)≤19Z | 8 |
| 40 | b=2 mod 8, abs(b)≤14Z | 40 |
| 40 | b=2 mod 32, abs(b)≤30Z | 200 |

The required difference is therefore at least h(2P−h). Using the indicated offset limits, subtract the maximum possible value of (100b−18a)²+16k² from this lower bound. For the three rows the resulting lower bounds are respectively (3820Z²−302176Z−276800)/5, 88000Z²−2620800Z−872000, and 1240000Z²−10800000Z−680000. Each is positive and increasing for Z≥88, a contradiction. Each band already lies in the literal positive R-height range. The third class of offsets is a strengthening over a subset of the second interval, not a disjoint additional set.

A particular genuinely variable primitive factor has coordinates (2Z+3,6Z−1), squared norm 40Z²+10, divisible by five. Any common divisor divides 10 and is odd; since native Z≡3 mod5, it is coprime. Its norm is in the second excluded band. This does not contradict the actual nonfrozen R=10, D=538, Z=12 recovery or license excluding all R divisible by five. The general frozen norm and tenth witness remain open.

Replay:
```sh
sha256sum -c SHA256SUMS.txt
python3 -I -B root_check.py | cmp ROOT_CHECK.txt -
```
