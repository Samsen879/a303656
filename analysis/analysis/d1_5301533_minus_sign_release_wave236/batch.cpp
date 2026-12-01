#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <tuple>
#include <vector>

using U = uint64_t;
using S = int64_t;
struct Atom { int e; U r, ri; S lo, hi; };
struct State { U r, code; S lo, hi; };
struct Query { U r, id; S lo, hi; };
U mod;

U mul(U a, U b) { return (__uint128_t)a*b%mod; }

void enumerate(const std::vector<Atom>& a, size_t i, State x,
               std::vector<State>& out, bool inverse) {
    if (i == a.size()) {
        out.push_back(x);
        return;
    }
    auto q = a[i];
    U r = inverse ? q.ri : q.r;
    x.code *= q.e+1;
    for (int k = 0; k <= q.e; ++k) {
        enumerate(a,i+1,x,out,inverse);
        x.r = mul(x.r,r);
        ++x.code;
        x.lo += q.lo;
        x.hi += q.hi;
    }
}

int main() {
    int n;
    if (!(std::cin >> mod >> n)) return 1;
    std::vector<Query> queries(n);
    for (auto& q : queries) std::cin >> q.r >> q.id >> q.lo >> q.hi;
    std::vector<State> sides[2];
    S width = 0;
    for (int i = 0; i < 2; ++i) {
        std::cin >> n;
        std::vector<Atom> a(n);
        U count = 1;
        for (auto& q : a) {
            std::cin >> q.e >> q.r >> q.ri >> q.lo >> q.hi;
            if (i) width += q.e*(q.hi-q.lo);
            count *= q.e+1;
        }
        sides[i].reserve(count);
        enumerate(a,0,{1,0,0,0},sides[i],i==0);
    }
    auto &L=sides[0], &R=sides[1];
    auto by=[](State a, State b) {
        return std::tie(a.r,a.lo)<std::tie(b.r,b.lo);
    };
    std::sort(R.begin(),R.end(),by);
    constexpr unsigned bins=1u<<21;
    U step=(mod+bins-1)/bins;
    std::vector<unsigned> offset(bins+1);
    assert(R.size()<(1ULL<<32));
    size_t j=0;
    for (unsigned b=0;b<=bins;++b) {
        while (j<R.size() && R[j].r<step*b) ++j;
        offset[b]=j;
    }
    for (auto x : L) for (auto q : queries) {
        U v=mul(x.r,q.r);
        auto end=R.begin()+offset[v/step+1];
        auto i=std::lower_bound(R.begin()+offset[v/step],end,
                               State{v,0,q.lo-x.hi-width,0},by);
        for (;i!=end && i->r==v && i->lo<=q.hi-x.lo;++i)
            if (i->hi+x.hi>=q.lo)
                std::cout<<q.id<<' '<<x.code<<' '<<i->code<<'\n';
    }
}
