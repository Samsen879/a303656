// From the GRH directory: bash code/lowdirect_floor.sh
// Directed lower bounds for a guaranteed unused part of the two-endpoint sieve.
#include <algorithm>
#include <array>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace {
using U=std::uint64_t;
constexpr int R=15015, marks[]={17,19,23}, primes[]={3,5,7,11,13};
constexpr U unit=U(1)<<44;
void check(bool b) { if (!b) throw std::logic_error("floor"); }
bool prime(int p) {
    for (int t=2;t*t<=p;++t) if (p%t==0) return false;
    return true;
}
void generate(int h,int m) {
    int size=R*(m?m:1);
    std::vector<U> T(size),H(size),Y(size);
    std::vector<int> next(size),cl(size);
    for (int a=0;a<size;++a) {
        int z=2*a+1;
        if (std::gcd(z,R)==1 && (!m || z%m==0)) T[a]=unit;
        for (int i=0;i<5;++i) if (a%primes[i]==0) cl[a]|=1<<i;
        if (m && a%m==0) cl[a]=-1;
    }
    for (int p=3;p<=239;p+=2) if (prime(p)) {
        bool skip=p==m;
        for (int i=0;i<h;++i) if (p==marks[i]) skip=true;
        if (!skip) {
            for (int a=0;a<size;++a) next[a]=a*p%size;
            std::fill(H.begin(),H.end(),0);
            for (U x=1;x<(U(1)<<40);x*=p) {
                for (int a=0;a<size;++a) {
                    int z=next[a];
                    Y[a]=(T[z]+H[z])/p;
                }
                H.swap(Y);
            }
            for (int a=0;a<size;++a) {
                U add=(R%p==0 && a%p==0)?H[a]:(p<=31?4*H[a]/3:2*H[a]);
                T[a]+=add;
                check(T[a]<(U(1)<<51));
            }
        }
        if (p<23) continue;
        std::array<U,32> minimum;
        minimum.fill(~U(0));
        for (int a=0;a<size;++a) if (cl[a]>=0)
            minimum[cl[a]]=std::min(minimum[cl[a]],T[a]);
        for (int b=1;b<32;b*=2)
            for (int i=0;i<32;++i) if (!(b&i))
                minimum[i]=std::min(minimum[i],minimum[i|b]);
        std::cout<<"profile "<<h<<' '<<m<<' '<<p;
        for (U v:minimum) { check(v!=~U(0)); std::cout<<' '<<v; }
        std::cout<<'\n';
    }
}
}
int main() {
    for (int h=0;h<=3;++h) {
        generate(h,0);
        if (h<3) generate(h,marks[h]);
    }
    std::cerr<<"lowdirect floor CPU "<<double(std::clock())/CLOCKS_PER_SEC<<" s\n";
}
