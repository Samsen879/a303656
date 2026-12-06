#include <algorithm>
#include <bit>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>

using U = uint64_t;
using List = std::vector<U>;
using Supports = std::vector<List>;

U root(U n) {
    U r = U(std::sqrt(static_cast<long double>(n)));
    while ((r+1)*(r+1)<=n) ++r;
    while (r*r>n) --r;
    return r;
}

List primes_to(U limit) {
    std::vector<bool> composite(limit+1);
    List primes;
    for (U p=2;p<=limit;++p) {
        if (composite[p]) continue;
        primes.push_back(p);
        for (U q=p*p;q<=limit;q+=p) composite[q]=true;
    }
    return primes;
}

Supports residual(U n,const std::set<U>& shifts,const List& primes) {
    Supports F;
    for (U h:shifts) {
        U r=n-h;
        while (r%2==0) r/=2;
        if (r%4==3) continue;
        bool odd=false;
        while (r%3==0) { r/=3; odd=!odd; }
        if (odd) continue;
        List S;
        for (U p:primes) {
            if (p*p>r) break;
            bool parity=false;
            while (r%p==0) { r/=p; parity=!parity; }
            if (p%4==3 && parity) S.push_back(p);
        }
        if (r%4==3) S.push_back(r);
        assert(!S.empty());
        F.push_back(S);
    }
    return F;
}

bool cover(const Supports& F,unsigned k,List& chosen) {
    if (F.empty()) return true;
    if (!k) return false;
    const List& A=*std::min_element(F.begin(),F.end(),
        [](const List& a,const List& b){return a.size()<b.size();});
    for (U p:A) {
        Supports next;
        for (const List& S:F)
            if (std::find(S.begin(),S.end(),p)==S.end()) next.push_back(S);
        chosen.push_back(p);
        if (cover(next,k-1,chosen)) return true;
        chosen.pop_back();
    }
    return false;
}

int main() {
    const U H=2312,upper=354074066,len=1<<16;
    std::set<U> shifts;
    for (U a=1;a<H;a*=3)
        for (U b=1;a+b<H;b*=5) shifts.insert(a+b);
    assert(shifts.size()==37);
    const U pad=H-*shifts.begin();
    const List primes=primes_to(root(upper-*shifts.begin()));
    U survivors=0,segments=0,words=0,marks=0;

    for (U lo=0;lo<=upper-H;lo+=len) {
        ++segments;
        U hi=std::min(lo+len-1,upper-H),top=hi+pad;
        std::vector<U> bits((top-lo)/64+2);
        for (U x=0;2*x*x<=top;++x) {
            U q=x*x,low=lo>q?lo-q:0;
            U y=root(low);
            if (y*y<low) ++y;
            y=std::max(x,y);
            for (U z=q+y*y;z<=top;z+=2*y+1,++y) {
                U i=z-lo;
                bits[i/64]|=U(1)<<(i%64);
                ++marks;
            }
        }
        for (U w=0;64*w<=hi-lo;++w) {
            ++words;
            U m=bits[w];
            for (U h:shifts) {
                if (!m) break;
                U s=64*w+H-h,v=s/64,b=s%64;
                U aligned=bits[v]>>b;
                if (b) aligned|=bits[v+1]<<(64-b);
                m&=~aligned;
            }
            U remain=hi-lo+1-64*w;
            if (remain<64) m&=(U(1)<<remain)-1;
            while (m) {
                U t=lo+64*w+std::countr_zero(m),n=H+t;
                m&=m-1;
                ++survivors;
                List chosen;
                auto F=residual(n,shifts,primes);
                unsigned k=0;
                while (k<=4 && !cover(F,k,chosen)) ++k;
                if (k<=4) {
                    for (U x=0;2*x*x<=t;++x) {
                        U y=root(t-x*x);
                        if (x*x+y*y==t) {
                            std::cout<<"witness "<<n<<" "<<x<<" "<<y<<"\n";
                            std::cout<<"reserves";
                            for (U p:chosen) std::cout<<" "<<p;
                            std::cout<<"\n";
                            std::cout<<"survivors segments words marks "
                                     <<survivors<<" "<<segments<<" "
                                     <<words<<" "<<marks<<"\n";
                            return 0;
                        }
                    }
                    return 2;
                }
                std::cout<<"fails "<<n<<" "<<F.size()<<"\n";
            }
        }
    }
    return 1;
}

