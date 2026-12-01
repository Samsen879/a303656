#include <algorithm>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>

using U = uint64_t;
using S = int64_t;
struct Atom { int e; U a; S lo,hi; };
struct State { U a,s,code; S lo,hi; };
using Record = std::pair<U,U>;
U mod;

U mul(U a,U b) { return (__uint128_t)a*b%mod; }

void generate(const std::vector<Atom>& v,size_t i,State s,
              std::vector<State>& out) {
    if (i==v.size()) {
        out.push_back(s);
        return;
    }
    auto x=v[i];
    std::vector<U> p(x.e+1,1);
    for (int j=1;j<=x.e;++j) p[j]=mul(p[j-1],x.a);
    for (int j=0;j<=x.e;++j)
        generate(v,i+1,{mul(s.a,p[j]),mul(s.s,p[x.e-j]),
                 s.code*(x.e+1)+j,s.lo+j*x.lo,s.hi+j*x.hi},out);
}

int main() {
    U n,t;
    if (!(std::cin>>mod>>n>>t)) return 1;
    std::vector<U> targets(t);
    for (auto& x:targets) std::cin>>x;
    std::vector<Record> plus(n);
    for (auto& x:plus) std::cin>>x.first>>x.second;
    std::sort(plus.begin(),plus.end());

    constexpr unsigned bins=1u<<19;
    U step=(mod+bins-1)/bins;
    std::vector<unsigned> offset(bins+1);
    size_t pos=0;
    for (unsigned b=0;b<=bins;++b) {
        while (pos<plus.size() && plus[pos].first<step*b) ++pos;
        offset[b]=pos;
    }

    std::vector<State> sides[2];
    S width=0;
    for (int side=0;side<2;++side) {
        std::cin>>n;
        std::vector<Atom> a(n);
        for (auto& x:a) {
            std::cin>>x.e>>x.a>>x.lo>>x.hi;
            if (side) width+=x.e*(x.hi-x.lo);
        }
        generate(a,0,{1,1,0,0,0},sides[side]);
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
                U r=(mul(ga,i->a)+mul(hs,i->s))%mod;
                for (auto target:targets) {
                    U w=(target+mod-r)%mod;
                    auto end=plus.begin()+offset[w/step+1];
                    auto j=std::lower_bound(plus.begin()+offset[w/step],
                                            end,Record{w,0});
                    for (;j!=end && j->first==w;++j) {
                        ++hits;
                        std::cout<<ix<<' '<<x.code<<' '<<i->code
                                 <<' '<<j->second<<'\n';
                    }
                }
            }
        }
        std::cerr<<ix<<' '<<intervals<<' '<<hits<<'\n';
    }
}
