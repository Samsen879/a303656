# Any two inert failure primes are insufficient for every original integer n>1

For every n>1 and any palette of at most two inert primes, at
least one original active exponent pair has neither a Q4 failure
nor a failure at one of those primes. This does not say that the
remaining row is a sum of two squares: it might fail at a third
prime.

The proof splits at n=3126. Above it, 864 exact CRT residue
classes have integer Bezout witnesses on active original shifts.
Below it, 3,124 exact original representations cover n=2 through
3125. See [the proof](UNIFORM_TWO_PRIME_CERTIFICATE.md).

Run `python3 -I -B -O verify_two_prime_linear_certificate.py`.
The standard-library verifier checks every class and base
representation and rejects four malformed certificates. The
two included producer scripts can independently regenerate the
byte-pinned certificate. This is a separate all-height
compression of the K=2 case of the fixed-support research.
