#include <gmpxx.h>
#include <iostream>
#include <string>

int main() {
    unsigned long bound;
    std::string x, y;
    if (!(std::cin >> bound >> x >> y)) return 1;
    mpz_class primorial;
    mpz_primorial_ui(primorial.get_mpz_t(), bound);
    for (const auto& text : {x, y}) {
        mpz_class n(text, 16), g, old;
        mpz_gcd(g.get_mpz_t(), n.get_mpz_t(), primorial.get_mpz_t());
        do {
            old = g;
            mpz_class square = g*g;
            mpz_gcd(g.get_mpz_t(), n.get_mpz_t(), square.get_mpz_t());
        } while (g != old);
        std::cout << g << '\n';
    }
}