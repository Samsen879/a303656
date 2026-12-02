#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

int power(int base, int e, int p) {
    int out=1;
    for (; e; e/=2, base=base*base%p)
        if (e%2) out=out*base%p;
    return out;
}

int main() {
    constexpr int N=100000000;
    constexpr std::uint64_t R=256670809, M=1370627844;
    std::array<int,31> primes{};
    std::array<std::vector<unsigned char>,31> allowed;
    for (int i=0; i<31; ++i) {
        int p,t;
        assert(std::cin>>p>>t);
        assert(p>=5 && (!i || p>primes[i-1]));
        primes[i]=p;
        allowed[i].resize(p);
        for (int j=0;j<p;++j) {
            const int e=(R+M*j)%p;
            const auto s=1-5LL*e;
            const int d=((4LL*e*(t+4)-s*s)%p+p)%p;
            allowed[i][j]=(d==0 || power(d,(p-1)/2,p)==1) && (p==5 || e!=0);
        }
    }
    int extra;
    assert(!(std::cin>>extra));
    std::array<int,31> survived{};
    int last=-1;
    for (int j=0;j<N;++j) {
        for (int i=0;i<31;++i) {
            if (i==30) {
                assert(last==-1);
                last=j;
            }
            if (!allowed[i][j%primes[i]]) break;
            ++survived[i];
        }
    }
    assert(last==79060463 && survived[29]==1 && survived[30]==0);
    for (int i=0;i<31;++i) std::cout<<primes[i]<<' '<<survived[i]<<'\n';
    std::cout<<"visited "<<N<<" last "<<last<<" lower "<<R+M*N<<'\n';
}