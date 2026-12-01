# Exact primitive signed-norm row batch

For literal T=39929 C, the same exact q cutoff, a=D h+R b, and gcd(h,b)=1, one has gcd(a,b)=gcd(D,b). This removes nonprimitive multiples, not real solutions. In the 24 rows through the collection threshold 2^101, 14 survive the stronger necessary gates. Three further primitive rows (727,13476), (660,1527), and (704,22784) have certified prime blocks occurring at exact valuation one and exceeding D.

Together with the two earlier rows, the literal obstruction now holds for 1≤|e|≤1499578102113291259989865212847 and |q|<2^40334. The first additional primitive row at cap+1 is (695,564), sign negative, D=r. It leaves the squarefree part of the stored 326-bit cofactor unknown. These are not prime factors of C; the two-square test on C is still UNKNOWN.

Run `python3 -I verify_batch_ecpp.py`, `python3 -I verify_batch_rows.py`, and `python3 -I verify_batch_cap.py` from this directory without optimization. The embedded PARI ECPP objects need no GP to replay. Exact norm, certificate, primitivity and successor-boundary code all passed independently.
