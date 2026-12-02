#include <gmpxx.h>
#include <iostream>
#include <string>
int main() {
    mpz_class d,g;
    std::string hex;
    if (!(std::cin >> d >> g >> hex)) return 2;
    mpz_class M(hex,16), n=15*g*d, a=2, b=38, z;
    for (long i=mpz_sizeinbase(n.get_mpz_t(),2)-1; i>=0; --i) {
        z=(a*b-38)%M;
        if (mpz_tstbit(n.get_mpz_t(),i)) { a=z; b=(b*b-2)%M; }
        else { a=(a*a-2)%M; b=z; }
    }
    --a;
    mpz_gcd(z.get_mpz_t(),M.get_mpz_t(),a.get_mpz_t());
    std::cout << z << '\n';
}
