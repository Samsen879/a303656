// Exact AP product modulo a retained stock, omitting certified composites.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <vector>
#include <gmpxx.h>

namespace {
struct SieveClass {
    unsigned step;
    unsigned residue;
};

bool is_small_prime(unsigned value) {
    if (value < 2) return false;
    for (unsigned d = 2; d*d <= value; ++d) {
        if (value % d == 0) return false;
    }
    return true;
}

std::vector<SieveClass> sieve_classes(unsigned order) {
    std::vector<SieveClass> classes;
    for (unsigned p = 2; p <= 127; ++p) {
        if (!is_small_prime(p) || order % p == 0) continue;
        unsigned residue = 0;
        while ((1 + residue*order) % p != 0) ++residue;
        classes.push_back({p,residue});
    }
    return classes;
}
}

int main(int argc, char** argv) {
    if (argc != 4 || std::numeric_limits<unsigned long>::digits < 64) return 2;
    const unsigned order = static_cast<unsigned>(std::stoul(argv[1]));
    const uint64_t cap = std::stoull(argv[2]);
    const unsigned batch = static_cast<unsigned>(std::stoul(argv[3]));
    if (order <= 127 || order >= 100000 || cap <= order || cap >= (1ULL<<48)
        || batch == 0 || batch > 1024) return 2;
    mpz_class modulus;
    if (!(std::cin >> std::hex >> modulus) || modulus <= 1) return 2;

    const uint64_t last_index = (cap-1)/order;
    constexpr uint64_t width = 32768;
    std::array<uint8_t,width> composite;
    const auto classes = sieve_classes(order);
    mpz_class residue = 1;
    mpz_class product = 1;
    uint64_t kept = 0;
    unsigned filled = 0;
    for (uint64_t start = 1; start <= last_index; start += width) {
        const uint64_t count = std::min(width,last_index+1-start);
        std::fill_n(composite.begin(),count,0);
        for (const auto& [p,j] : classes) {
            const uint64_t first = (j+p-(start%p))%p;
            for (uint64_t i = first; i < count; i += p) composite[i] = 1;
        }
        for (uint64_t i = 0; i < count; ++i) {
            if (composite[i]) continue;
            const unsigned long address = 1+(start+i)*order;
            mpz_mul_ui(product.get_mpz_t(),product.get_mpz_t(),address);
            ++kept;
            if (++filled == batch) {
                residue = (residue*product)%modulus;
                product = 1;
                filled = 0;
            }
        }
    }
    residue = (residue*product)%modulus;
    mpz_class common;
    mpz_gcd(common.get_mpz_t(),residue.get_mpz_t(),modulus.get_mpz_t());
    std::cout << last_index << ' ' << kept << ' '
              << std::hex << residue << ' ' << common << '\n';
}
