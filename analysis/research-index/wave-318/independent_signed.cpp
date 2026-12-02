// Relative norm is produced independently by Python and provided as a modulus.
// Read n and J in hexadecimal and use binary powers of lambda with lambda^2=38lambda-1.
#include <array>
#include <cassert>
#include <gmpxx.h>
#include <iostream>
#include <string>

using Z = mpz_class;
using Pair = std::array<Z, 2>;

Z reduced(const Z &a, const Z &m) {
    Z r;
    mpz_mod(r.get_mpz_t(), a.get_mpz_t(), m.get_mpz_t());
    return r;
}

Pair multiply(const Pair &a, const Pair &b, const Z &m) {
    const Z x=a[0]*b[0], y=a[1]*b[1];
    const Z cross=(a[0]+a[1])*(b[0]+b[1]);
    return {reduced(x-y,m), reduced(cross-x+37*y,m)};
}

Z signed_gcd(const Z &n, const Z &m) {
    Pair answer={1,0}, power={0,1};
    for (std::size_t bit=0;bit<mpz_sizeinbase(n.get_mpz_t(),2);++bit) {
        if (mpz_tstbit(n.get_mpz_t(),bit)) {
            answer=multiply(answer,power,m);
        }
        power=multiply(power,power,m);
    }
    const Z trace=2*answer[0]+38*answer[1]-1;
    Z g;
    mpz_gcd(g.get_mpz_t(),trace.get_mpz_t(),m.get_mpz_t());
    return g;
}

int main() {
    std::string n_hex, j_hex;
    std::cin >> n_hex >> j_hex;
    const Z n(n_hex,16), j(j_hex,16);
    assert(n>0 && j>0);
    std::cout << signed_gcd(n,j) << " " << signed_gcd(275*n,j) << "\n";
}
