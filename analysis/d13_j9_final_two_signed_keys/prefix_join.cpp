#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using U = std::uint64_t;
using W = unsigned __int128;

static void require(bool ok, const char* why) {
    if (!ok) throw std::runtime_error(why);
}

static U mulmod(U a,U b,U p) {
    return static_cast<U>(static_cast<W>(a)*b%p);
}

static std::pair<U,U> count(U m,const std::vector<U>& left,U q,
                           const std::vector<U>& right,U inverse,U n,
                           U K,U ik,const std::vector<U>& targets) {
    require(mulmod(m,inverse,q)==1 && mulmod(m,ik,K)==1,"wrong CRT inverse");
    std::vector<U> scaled;
    std::vector<std::vector<U>> bins(K);
    for (U b : right) {
        const U v=mulmod(b,inverse,q);
        scaled.push_back(v);
        bins[v%K].push_back(v);
    }
    std::sort(scaled.begin(),scaled.end());
    for (auto& values : bins) std::sort(values.begin(),values.end());
    std::vector<U> target;
    for (U t : targets) target.push_back(t*ik%K);
    U raw=0,passed=0;
    for (U a : left) {
        if (a>=n) continue;
        const U max_k=(n-1-a)/m;
        const U shift=mulmod(a,inverse,q);
        const U end=shift+max_k+1;
        const U base=(shift%K+K-(a%K)*ik%K)%K;
        auto piece=[&](U lo,U hi,U wrap) {
            if (hi<=lo) return;
            raw+=std::lower_bound(scaled.begin(),scaled.end(),hi)-
                 std::lower_bound(scaled.begin(),scaled.end(),lo);
            const U offset=(base+K-wrap%K)%K;
            for (U t : target) {
                U index=t+offset;
                if (index>=K) index-=K;
                const auto& v=bins[index];
                if (v.empty() || v.back()<lo || v.front()>=hi) continue;
                passed+=std::lower_bound(v.begin(),v.end(),hi)-
                        std::lower_bound(v.begin(),v.end(),lo);
            }
        };
        piece(shift,std::min(q,end),0);
        if (end>q) piece(0,end-q,q);
    }
    return {raw,passed};
}

int main() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        U m,q,n,im,iq,K,km,kq,nt,nl,nr;
        require(bool(std::cin>>m>>q>>n>>im>>iq>>K>>km>>kq>>nt>>nl>>nr),"missing header");
        require(m>1 && q>1 && m<1000000000 && q<1000000000 && n>0 &&
                n<=m*q && (K==2639 || K==6467) && nt>0 && nt<=K && nl<=100000 && nr<=100000,
                "unsupported shape");
        auto values=[](U c,U bound) {
            std::vector<U> out(c);
            for(U& x:out) require(bool(std::cin>>x) && x<bound,"bad residue");
            std::sort(out.begin(),out.end());
            require(std::adjacent_find(out.begin(),out.end())==out.end(),"duplicated residue");
            return out;
        };
        const auto t=values(nt,K), x=values(nl,m), y=values(nr,q);
        const auto a=count(m,x,q,y,im,n,K,km,t);
        const auto b=count(q,y,m,x,iq,n,K,kq,t);
        require(a==b,"opposite prefix counts differ");
        std::cout<<a.first<<' '<<a.second<<'\n';
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}
