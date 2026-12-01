#include <gmpxx.h>
#include <cassert>
#include <iostream>

mpz_class p3(unsigned n) {
    mpz_class x;
    mpz_ui_pow_ui(x.get_mpz_t(),3,n);
    return x;
}

int main() {
    const mpz_class T=p3(34884), W=185*(T*T+1);
    const mpz_class norms[2]={(W+306*T)/(26*26*17),
                             (W-306*T)/(8*8*17)/1372393753};
    for(const auto& n:norms) {
        mpz_class u, a, b, z=(n-1)/2, base=2;
        mpz_powm(u.get_mpz_t(),base.get_mpz_t(),z.get_mpz_t(),n.get_mpz_t());
        assert(u!=1 && u!=n-1);
        z=u-1;
        mpz_gcd(a.get_mpz_t(),z.get_mpz_t(),n.get_mpz_t());
        z=u+1;
        mpz_gcd(b.get_mpz_t(),z.get_mpz_t(),n.get_mpz_t());
        assert(a==1 && b==1 && !mpz_perfect_power_p(n.get_mpz_t()));
        std::cout << mpz_fdiv_ui(u.get_mpz_t(),4294967296UL) << std::endl;
    }
}

