# A Pell family with nine actual positives and all 47 H91 negatives

This note strengthens #195: the same infinite integer family handles nine exhibited positive shifts, rather than six, and keeps all 47 negative shifts. The full H91 configuration with 16 positives and window pair (16,43) remains unknown. This note does not claim the separate function-field classification or a solution of the A303656 conjecture.

Let beta = 39480499 + 2496966 sqrt(250), of norm one. The attached CRT reconstructs positive R and M with 0 < R < M. For any integer k >= 0 set m=R+Mk, y+w sqrt(250)=beta^m, Z=2wy, and t=500 Z^4+180 Z^2. These t are positive, strictly increasing, and all greater than 31 because m>=1. The guards imply w even, y=1 mod 25, and w=0 mod p^2 at each of 3, 7, 11, 19, 23, 31. Hence 64 divides t and each of these p^4 divides t. In particular 28224 divides t.

For a in {0,1,5,13,16,17,18,26,29}, the coordinates in the checker are integers and their squared norms are t+a; the rational denominators only involve 25 and cancel by y=1 mod 25. One check uses exact polynomial-degree bounds with rational interpolation; the other does symbolic division by y^2-250w^2-1. The factors for a=13 are assembled with Gaussian norm multiplicativity.

For each of the 24 CRT rows the modulus p^2 makes v_p(ct+d)=1 for every k: the matrix of beta^M is the identity modulo p^2, and its initial residue is nonzero modulo p^2 but zero modulo p. The 22 fixed blocks have assigned b=p^j congruent to 3 mod 4, and the fixed offset d has exactly valuation j<4. Thus b is coprime to the quotient. The last block is t+43 itself, congruent to 3 mod 4. Every such split gives a coprime factor b=3 mod 4 and therefore some prime 3 mod 4 to odd valuation, so none of the 47 integers are two squares. In particular the previously problematic edge 2t+73 has residue 4259*4017 mod 4259^2. There are still seven positive shifts with no uniform exhibited coordinates.

Run from this directory:

    python3 verify_nine.py
    python3 independent.py    # requires SymPy

The first is standard-library only. Both scripts are finite exact certificates for an infinite family, not samples of its first terms.
