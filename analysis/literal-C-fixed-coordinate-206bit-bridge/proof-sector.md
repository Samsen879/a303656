# A denominator barrier for every rational point in the separate-correction sector

Let A=3^270, H=A²-3^113, K=5^270-5^200, c=7986363, and M0C=H+K+c.
This statement concerns an explicitly delimited real sector, not all rational
points of the C conic. It does not assume Taylor or Pade coordinates.

Suppose rational alpha,beta satisfy

    alpha>=sqrt(H), beta>=sqrt(K), alpha²+beta²=M0C.

Write alpha=P/q,beta=Q/q with q the least positive common denominator. Then

    q >= 6*3^157+1
      = 4854988900630936138717923667331163365014900023313944862402849766369540523379.

The bound is 252 bits. It is necessary only; no solution at the endpoint is
asserted. Any nonminimal common denominator is at least this large as well.

## Proof

Since beta²>=K, alpha²<=H+c=A²-E<A². Thus h=qA-P is a positive integer.
Also v3(M0C)=2. Because -1 is nonsquare modulo 3,

    v3(P²+Q²)=2 min(v3(P),v3(Q))=2v3(q)+2.

If 3 divided q, it would divide P and Q, contradicting minimality of q.
Consequently q is a 3-adic unit and both P and Q are divisible by 3.
Since A is divisible by 3, h is a positive multiple of 3, hence h>=3.

On the other hand,

    h/q=A-alpha <= A-sqrt(H)=3^113/(A+sqrt(H)).

The exact integer inequality (A-1)²<H implies

    q >= 3(A+sqrt(H))/3^113
      > 6*3^157-3^-112.

Thus integer q>=6*3^157. That last endpoint is divisible by 3 and is
incompatible with the necessary 3-adic unit condition; the stated +1 follows.

This is a non-Taylor all-rational sector barrier. Gaussian unit rotations may
leave this sector, and general representations of C need not lie in it.
Neither that possibility nor the unknown existence of any C representation
is excluded.

## Independently checked earlier endpoint

Without the primitive 3-adic observation, real spacing alone gives q>=2*3^157.
At that endpoint the only possible alpha is A-1/q, and P=qA-1=-1 mod3.
Then Q²=q²M0C-P²=2 mod3, impossible. This independently checks the first
real-spacing boundary. The stronger result above applies to all canonical
denominators and does not come from increasing a search window.
