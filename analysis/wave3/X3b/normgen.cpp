#include <algorithm>
#include <array>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <set>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Integer = std::uint64_t;
using Pair = std::array<int, 2>;
using Triple = std::array<int, 3>;

bool prime(Integer n) {
    if (n < 2 || n % 2 == 0) return n == 2;
    for (Integer d = 3; d * d <= n; d += 2) {
        if (n % d == 0) return false;
    }
    return true;
}

Integer power(Integer a, Integer k, Integer modulus) {
    Integer result = 1;
    while (k > 0) {
        if (k % 2) result = result * a % modulus;
        a = a * a % modulus;
        k /= 2;
    }
    return result;
}

int residue(int x, int m) {
    return (x % m + m) % m;
}

Pair sorted_pair(int a, int b) {
    return {std::min(a, b), std::max(a, b)};
}

std::set<Triple> orbit_representatives(int m) {
    std::vector<int> inverses(m);
    for (int x = 1; x < m; ++x) inverses[x] = power(x, m - 2, m);

    // This is the orbit with two diagonal pairs.
    std::set<Triple> reps{{0, 1, 1}};
    for (int c = 0; c < m; ++c) {
        for (int d = c; d < m; ++d) {
            if (c == 0 && d == 1) continue;
            Pair rep = std::min(Pair{c, d},
                                sorted_pair(residue(1 - c, m), residue(1 - d, m)));
            if (c != d) {
                const int inverse = inverses[d - c];
                rep = std::min(rep, sorted_pair(residue(-c * inverse, m),
                                               residue((1 - c) * inverse, m)));
                rep = std::min(rep, sorted_pair(residue(d * inverse, m),
                                               residue((d - 1) * inverse, m)));
            }
            reps.insert({1, rep[0], rep[1]});
        }
    }
    return reps;
}

struct Modulus {
    Integer q;
    Integer inverse;
    mpz_class previous_product;
    std::vector<Integer> powers;
};

std::vector<Modulus> moduli(int m) {
    // With nonnegative norm, a CRT modulus strictly greater than this bound suffices.
    const mpz_class bound = mpz_class(1) << (2 * (m - 1));
    mpz_class product = 1;
    std::vector<Modulus> result;
    Integer q = ((Integer(1) << 31) - 2) / (2 * m) * (2 * m) + 1;
    while (product <= bound) {
        for (; q > 2 && !prime(q); q -= 2 * m) {}
        if (q <= 2) throw std::runtime_error("insufficient split moduli");
        Integer root = 1;
        for (Integer a = 2; root == 1; ++a) {
            root = power(a, (q - 1) / m, q);
        }
        std::vector<Integer> powers(m, 1);
        for (int j = 1; j < m; ++j) powers[j] = powers[j - 1] * root % q;
        const Integer inverse = power(mpz_fdiv_ui(product.get_mpz_t(), q), q - 2, q);
        result.push_back({q, inverse, product, std::move(powers)});
        product *= static_cast<unsigned long>(q);
        q -= 2 * m;
    }
    return result;
}

Integer norm_mod(int m, const Triple& triple, const Modulus& mod) {
    const auto [b, c, d] = triple;
    Integer product = 1;
    for (int j = 1; j < m; ++j) {
        const Integer root_sum = (1 + mod.powers[j * b % m] + 2 * mod.q
                                  - mod.powers[j * c % m] - mod.powers[j * d % m]) % mod.q;
        product = product * root_sum % mod.q;
    }
    return product;
}

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    const int m = std::stoi(argv[1]);
    if (m < 5 || m > 1000 || !prime(m)) return 2;
    const auto mod = moduli(m);
    for (const auto& triple : orbit_representatives(m)) {
        mpz_class norm = 0;
        for (const auto& item : mod) {
            const Integer r = norm_mod(m, triple, item);
            const Integer existing = mpz_fdiv_ui(norm.get_mpz_t(), item.q);
            const Integer digit = ((r + item.q - existing) % item.q) * item.inverse % item.q;
            norm += item.previous_product * static_cast<unsigned long>(digit);
        }
        if (norm <= 0 || norm > (mpz_class(1) << (2 * (m - 1)))) {
            throw std::runtime_error("norm outside the proven interval");
        }
        std::cout << triple[0] << '\t' << triple[1] << '\t' << triple[2] << '\t' << norm << '\n';
    }
}
