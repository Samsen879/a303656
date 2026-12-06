#include <gmpxx.h>

#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

static mpz_class operand(std::size_t words, std::uint64_t seed) {
    std::vector<std::uint64_t> limbs(words);
    for (auto &limb : limbs) {
        seed ^= seed << 13;
        seed ^= seed >> 7;
        seed ^= seed << 17;
        limb = seed;
    }
    limbs.back() |= std::uint64_t(1) << 63;
    mpz_class number;
    mpz_import(number.get_mpz_t(), words, -1, sizeof(std::uint64_t), 0, 0, limbs.data());
    return number;
}

int main() {
    constexpr std::size_t degree=32768, modulus_bits=1351;
    std::size_t shapes=0, product_words=0;
    for (std::size_t h=1;h<degree;h*=2) {
        std::size_t out=2*h==degree ? degree : 2*h+1;
        for (std::size_t target : {out, out-h-1}) {
            if (target==0) continue;
            std::size_t left=h+1,right=h+target,extra=0;
            for (std::size_t n=std::min(left,right);n;n>>=1) ++extra;
            std::size_t words=(2*modulus_bits+extra+63)/64;
            product_words=std::max(product_words,(left+right)*words);
            auto x=operand(left*words,0xfead0123456789c3ULL);
            {
                auto y=operand(right*words,0xabcdef0123459783ULL);
                x*=y;
            }
            std::vector<std::uint64_t> output((left+right)*words);
            std::size_t exported=0;
            mpz_export(output.data(),&exported,-1,sizeof(std::uint64_t),0,0,x.get_mpz_t());
            if (exported!=(left+right)*words || !output.back())
                throw std::runtime_error("invalid packed multiply shape");
            ++shapes;
        }
    }
    std::ifstream status("/proc/self/status");
    std::string name,line;
    std::size_t vmp=0,rssp=0;
    while (std::getline(status,line)) {
        if (line.rfind("VmPeak:",0)==0) vmp=std::stoull(line.substr(7));
        if (line.rfind("VmHWM:",0)==0) rssp=std::stoull(line.substr(6));
    }
    if (!vmp || !rssp) return 2;
    std::cout<<shapes<<" "<<product_words<<" "<<vmp<<" "<<rssp<<"\n";
}
