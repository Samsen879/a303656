#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using i64=std::int64_t;
using i128=__int128_t;
constexpr int stop=100000000;
constexpr int step=10000000;
struct Quad { i64 a,b; };

i64 mod(i128 n,i64 q) {
    auto r=i64(n%q);
    return r<0?r+q:r;
}

// Independent coordinates a+bD in Z[D]/(D^2-38D+1).
Quad monomial(int k,i64 q) {
    Quad z{1,0};
    unsigned h=1u<<(31-__builtin_clz(static_cast<unsigned>(k)));
    for(;h;h>>=1) {
        auto a=z.a,b=z.b;
        i64 next_a=mod(i128(a)*a-i128(b)*b,q);
        i64 next_b=mod(i128(2)*a*b+i128(38)*b*b,q);
        if(k&h) z={mod(-next_b,q),mod(i128(next_a)+i128(38)*next_b,q)};
        else z={next_a,next_b};
    }
    return z;
}

int main() {
    std::array<bool,31> square{};
    for(int j=1;j<31;++j) square[j*j%31]=true;
    std::vector<int> base;
    for(int j=2;j<=10000;++j) {
        bool prime=true;
        for(int p:base) {
            if(p*p>j) break;
            if(j%p==0) { prime=false; break; }
        }
        if(prime) base.push_back(j);
    }
    std::array<int,10> counts{};
    std::vector<int> hits;
    for(int l=1;l<=stop;l+=step) {
        int r=std::min(l+step-1,stop);
        std::vector<bool> composite(r-l+1);
        for(int p:base) {
            if(i64(p)*p>r) break;
            i64 start=std::max(i64(p)*p,i64((l+p-1)/p)*p);
            for(i64 n=start;n<=r;n+=p) composite[n-l]=true;
        }
        for(int p=l+(3+4-l%4)%4;p<=r;p+=4) {
            if(p<=5 || p==31 || p==43 || composite[p-l] || square[p%31]) continue;
            // Reciprocity for 31 and 5, supplementary law for 2.
            ++counts[(p-1)/step];
            int l2=(p%8==1 || p%8==7)?1:-1;
            int l5=(p%5==1 || p%5==4)?1:-1;
            auto z=monomial(p-l2*l5,i64(p)*p);
            assert(z.a%p==1 && z.b%p==0);
            assert((z.a==1&&z.b==0)==(z.b==0));
            if(z.b==0) hits.push_back(p);
        }
    }
    assert((counts==std::array<int,10>{166256,151332,146726,143927,142004,140403,139064,137690,136904,136163}));
    assert(hits==std::vector<int>{643});
    int n=0;
    for(int k:counts) { n+=k; std::cout<<k<<" "; }
    std::cout<<"total "<<n<<" only "<<hits[0]<<"\n";
}
