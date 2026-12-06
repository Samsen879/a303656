#include <algorithm>
#include <bit>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>

using U = uint64_t;

U root(U n) {
    U r = U(std::sqrt(static_cast<long double>(n)));
    while ((r+1)*(r+1) <= n) ++r;
    while (r*r > n) --r;
    return r;
}

int main() {
    const U H=2312, upper=354074066, len=1<<14;
    std::set<U> shifts;
    for (U a=1; a<H; a*=3)
        for (U b=1; a+b<H; b*=5) shifts.insert(a+b);
    assert(shifts.size()==37);

    const U pad=H-*shifts.begin();
    U segments=0, words=0, marks=0;
    for (U lo=0; lo<=upper-H; lo+=len) {
        ++segments;
        U hi=std::min(lo+len-1,upper-H), top=hi+pad;
        std::vector<U> bits((top-lo)/64+2);
        for (U x=0; 2*x*x<=top; ++x) {
            U q=x*x, low=lo>q ? lo-q : 0;
            U y=root(low);
            if (y*y<low) ++y;
            y=std::max(x,y);
            for (U z=q+y*y; z<=top; z+=2*y+1,++y) {
                U i=z-lo;
                bits[i/64]|=U(1)<<(i%64);
                ++marks;
            }
        }
        for (U w=0; 64*w<=hi-lo; ++w) {
            ++words;
            U m=bits[w];
            for (U h:shifts) {
                if (!m) break;
                U s=64*w+H-h, v=s/64, b=s%64;
                U aligned=bits[v]>>b;
                if (b) aligned|=bits[v+1]<<(64-b);
                m&=~aligned;
            }
            U remain=hi-lo+1-64*w;
            if (remain<64) m&=(U(1)<<remain)-1;
            if (m) {
                U t=lo+64*w+std::countr_zero(m);
                for (U x=0; 2*x*x<=t; ++x) {
                    U y=root(t-x*x);
                    if (x*x+y*y==t) {
                        std::cout<<H+t<<" "<<t<<" "<<x<<" "<<y<<"\n";
                        std::cout<<segments<<" "<<words<<" "<<marks<<"\n";
                        return 0;
                    }
                }
                return 2;
            }
        }
    }
    return 1;
}

