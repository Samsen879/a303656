#include <gmpxx.h>
#include <iostream>

// Independent exact product modulo the residual stock, with no block
// interpolation. Deliberately keep the executable distinct from aggregate.cpp.
int main() {
    mpz_class residual, first;
    if (!(std::cin >> std::hex >> residual) || residual <= 0) return 1;
    unsigned count;
    unsigned total = 0;
    mpz_class product = 1;
    while (std::cin >> std::hex >> first >> std::dec >> count) {
        if (first <= 0 || !count) return 2;
        for (unsigned i = 0; i < count; ++i) {
            product *= first;
            ++first;
            product %= residual;
        }
        total += count;
    }
    if (!std::cin.eof()) return 3;
    mpz_class g;
    mpz_gcd(g.get_mpz_t(),product.get_mpz_t(),residual.get_mpz_t());
    std::cout << g.get_str(16) << ' ' << total << '\n';
}
