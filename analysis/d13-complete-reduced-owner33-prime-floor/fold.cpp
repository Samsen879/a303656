#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <gmpxx.h>

using u64 = uint64_t;
#if !defined(__LP64__)
#error A 64-bit unsigned long is required by the GMP scalar multiplication below.
#endif
constexpr u64 step = 16416, first = 296728557121, head = 30247667, tail = 409707;

mpz_class fold(const mpz_class& m, u64 i, u64 n, u64 stride, bool reverse, u64 offset=first) {
    mpz_class r=1, block=1;
    unsigned fill=0;
    for (u64 k=0;k<n;++k) {
        const auto idx=i+stride*(reverse ? n-1-k : k);
        mpz_mul_ui(block.get_mpz_t(),block.get_mpz_t(),offset+step*idx);
        if (++fill==96) {
            r=(r*block)%m;
            block=1;
            fill=0;
        }
    }
    return (r*block)%m;
}

int main() {
    std::string hex;
    if(!(std::cin>>hex))return 2;
    mpz_class m(hex,16);
    if(m<=1 || mpz_sizeinbase(m.get_mpz_t(),2)!=4074)
        throw std::runtime_error("unexpected stock size");
    mpz_class unit;
    const auto unit_check=[&](const mpz_class& a) {
        mpz_gcd(unit.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t());
        if(unit!=1)throw std::runtime_error("nonunit stock product");
    };
    const auto a=fold(m,0,head,1,false);
    const auto b=fold(m,head,tail,1,false);
    mpz_class cross=1;
    std::cout<<"reverse head lanes";
    for(u64 lane=0;lane<4;++lane) {
        const auto v=fold(m,lane,(head-1-lane)/4+1,4,true);
        unit_check(v);
        std::cout<<" "<<v.get_ui();
        cross=(cross*v)%m;
    }
    std::cout<<"\n";
    if(a!=cross||b!=fold(m,head,tail,1,true))throw std::runtime_error("fold disagreement");
    unit_check(a);
    unit_check(b);
    const auto short_b=fold(m,head,tail-1,1,true);
    unit_check(short_b);
    if(short_b==b)throw std::runtime_error("endpoint control failed");
    std::cout<<"head "<<head<<" "<<a.get_ui()<<" 1\n";
    std::cout<<"tail "<<tail<<" "<<b.get_ui()<<" 1\n";
    constexpr u64 prefix_start=1+step, prefix=(first-prefix_start)/step;
    const auto before=fold(m,0,prefix,1,false,prefix_start);
    const auto before_rev=fold(m,0,prefix,1,true,prefix_start);
    if(before!=before_rev)throw std::runtime_error("prefix fold disagreement");
    unit_check(before);
    std::cout<<"prefix "<<prefix<<" "<<before.get_ui()<<" 1\n";
}
