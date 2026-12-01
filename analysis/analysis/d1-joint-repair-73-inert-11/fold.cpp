#include <algorithm>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

using U=uint64_t;
using S=int64_t;
struct Atom { int e; U square; S lo,hi; };
struct State { U a,s,code; S lo,hi; };
using Record=std::pair<U,U>;

U mod;
U mul(U a,U b) { return (__uint128_t)a*b%mod; }

// Each operation is invertible on uint64_t.
U mix(U x) {
    x ^= x >> 30;
    x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27;
    x *= 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

void gen(const std::vector<Atom>& v,size_t i,State s,
         std::vector<State>& out) {
    if (i==v.size()) {
        out.push_back(s);
        return;
    }
    auto x=v[i];
    std::vector<U> p(x.e+1,1);
    for (int j=1;j<=x.e;++j) p[j]=mul(p[j-1],x.square);
    for (int j=0;j<=x.e;++j)
        gen(v,i+1,{mul(s.a,p[j]),mul(s.s,p[x.e-j]),
                   s.code*(x.e+1)+j,s.lo+j*x.lo,s.hi+j*x.hi},out);
}

int main() {
    U n,t;
    if (!(std::cin>>mod>>n>>t)) return 1;
    std::vector<U> targets(t);
    for (auto& x:targets) std::cin>>x;
    std::vector<Record> plus;
    plus.reserve(n*t);
    for (U i=0;i<n;++i) {
        U r,c;
        std::cin>>r>>c;
        for (U v:targets) plus.emplace_back(mix((v+mod-r)%mod),c);
    }
    std::sort(plus.begin(),plus.end());
    constexpr unsigned bits=22,bins=1u<<bits,shift=64-bits;
    std::vector<unsigned> offset(bins+1);
    size_t j=0;
    for (unsigned b=0;b<bins;++b) {
        offset[b]=j;
        while (j<plus.size() && (plus[j].first>>shift)==b) ++j;
    }
    offset[bins]=j;

    std::vector<State> sides[2];
    S width=0;
    for (int side=0;side<2;++side) {
        std::cin>>n;
        std::vector<Atom> a(n);
        for (auto& x:a) {
            std::cin>>x.e>>x.square>>x.lo>>x.hi;
            if (side) width+=x.e*(x.hi-x.lo);
        }
        gen(a,0,{1,1,0,0,0},sides[side]);
    }

    auto &L=sides[0], &R=sides[1];
    auto by=[](State a,State b){return a.lo<b.lo;};
    std::sort(R.begin(),R.end(),by);
    std::cin>>n;
    for (U ix=0;ix<n;++ix) {
        U g,h;
        S lo,hi;
        std::cin>>g>>h>>lo>>hi;
        U intervals=0,hits=0;
        for (auto x:L) {
            U ga=mul(g,x.a),hs=mul(h,x.s);
            auto i=std::lower_bound(R.begin(),R.end(),
                         State{0,0,0,lo-x.hi-width,0},by);
            for (;i!=R.end() && i->lo<=hi-x.lo;++i) {
                if (i->hi+x.hi<lo) continue;
                ++intervals;
                U w=mix((mul(ga,i->a)+mul(hs,i->s))%mod);
                U b=w>>shift;
                auto end=plus.begin()+offset[b+1];
                auto j0=plus.begin()+offset[b];
                for (;j0!=end && j0->first<w;++j0) {}
                for (;j0!=end && j0->first==w;++j0) {
                    ++hits;
                    std::cout<<ix<<' '<<x.code<<' '<<i->code
                             <<' '<<j0->second<<'\n';
                }
            }
        }
        std::cerr<<ix<<' '<<intervals<<' '<<hits<<'\n';
    }
}
