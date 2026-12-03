#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>

using Word = unsigned long;
static_assert(std::numeric_limits<Word>::digits >= 64);

mpz_class forward_product(Word first, Word stride, Word length,
                          const mpz_class& modulus) {
    mpz_class product = 1;
    for (Word index = 0; index < length; ++index) {
        mpz_mul_ui(product.get_mpz_t(), product.get_mpz_t(), first + stride * index);
        if ((index + 1) % 32 == 0) product %= modulus;
    }
    product %= modulus;
    return product;
}

mpz_class tree_product(Word first, Word stride, Word length) {
    if (length == 0) return 1;
    if (length == 1) return mpz_class(first);
    Word left = length / 2;
    return tree_product(first, stride, left) *
           tree_product(first + stride * left, stride, length - left);
}

mpz_class parity_product(Word first, Word stride, Word length,
                         const mpz_class& modulus) {
    mpz_class product = 1;
    for (Word end = length; end > 0;) {
        Word size = std::min(end, 96UL);
        end -= size;
        product *= tree_product(first + stride * end, stride, size);
        product %= modulus;
    }
    return product;
}

mpz_class gcd_of(const mpz_class& a, const mpz_class& b) {
    mpz_class result;
    mpz_gcd(result.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
    return result;
}

void recover(Word first, Word stride, Word length, const mpz_class& hint,
             const mpz_class& modulus) {
    if (hint == 1 || length == 0) return;
    if (length == 1) {
        // A composite term could share a proper factor with a stock.
        if (mpz_divisible_ui_p(modulus.get_mpz_t(), first))
            std::cout << ' ' << first;
        return;
    }
    Word left = length / 2;
    for (const auto& [begin, size] : std::array{
             std::array<Word, 2>{first, left},
             std::array<Word, 2>{first + stride * left, length - left}}) {
        auto sub = gcd_of(forward_product(begin, stride, size, hint), hint);
        recover(begin, stride, size, sub, modulus);
    }
}

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    const std::string mode = argv[1];
    if (mode != "forward" && mode != "retile") return 2;
    try {
        std::string hex;
        Word stride, p0, size, lo, hi;
        if (!(std::cin >> hex >> p0 >> stride >> size >> lo >> hi) ||
            p0 < 2 || stride == 0 || lo >= hi || hi > size ||
            (size - 1) > (std::numeric_limits<Word>::max() - p0) / stride)
            throw std::runtime_error("invalid lane batch");
        mpz_class modulus(hex, 16);
        if (modulus <= 1) throw std::runtime_error("invalid stock");
        constexpr Word tile = 65536;
        for (Word begin = lo; begin < hi;) {
            Word end = begin + std::min(tile, hi - begin);
            Word first = p0 + begin * stride;
            Word length = end - begin;
            mpz_class product;
            if (mode == "forward") {
                product = forward_product(first, stride, length, modulus);
            } else {
                auto even_length = (length + 1) / 2;
                auto odd_length = length / 2;
                product = parity_product(first, 2 * stride, even_length, modulus);
                product *= parity_product(first + stride, 2 * stride, odd_length, modulus);
                product %= modulus;
                if (even_length + odd_length != length)
                    throw std::runtime_error("invalid parity lengths");
            }
            auto common = gcd_of(product, modulus);
            std::cout << begin << ' ' << end << ' ' << first << ' '
                      << p0 + (end - 1) * stride << ' ' << product.get_str(16)
                      << ' ' << common.get_str(16);
            if (mode == "forward") {
                recover(first, stride, length, common, modulus);
            } else if (common != 1) {
                // Independent leaf recovery. Only nonunit tiles reach this loop.
                for (Word j = 0; j < length; ++j) {
                    Word value = first + stride * j;
                    if (mpz_divisible_ui_p(modulus.get_mpz_t(), value))
                        std::cout << ' ' << value;
                }
            }
            std::cout << std::endl;
            begin = end;
        }
    } catch (const std::exception& ex) {
        std::cerr << ex.what() << '\n';
        return 1;
    }
}
