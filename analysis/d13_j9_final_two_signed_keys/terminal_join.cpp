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

struct Gate {
    U p, reciprocal;
    std::vector<bool> accepted;
    bool passes(U i) const {
        const U q=static_cast<U>((static_cast<W>(i)*reciprocal)>>64);
        U r=i-q*p;
        if (r>=p) r-=p;
        return accepted[r];
    }
};
struct Counts {
    U raw=0, passed=0;
    std::vector<U> terminal;
    bool operator==(const Counts&) const = default;
};

static Counts count(U m,const std::vector<U>& left,U q,
                           const std::vector<U>& right,U inverse,U n,
                           U K,U ik,const std::vector<U>& targets,const std::vector<Gate>& gates) {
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
    Counts result;
    for (U a : left) {
        if (a>=n) continue;
        const U max_k=(n-1-a)/m;
        const U shift=mulmod(a,inverse,q);
        const U end=shift+max_k+1;
        const U base=(shift%K+K-(a%K)*ik%K)%K;
        auto piece=[&](U lo,U hi,U wrap) {
            if (hi<=lo) return;
            result.raw+=std::lower_bound(scaled.begin(),scaled.end(),hi)-
                 std::lower_bound(scaled.begin(),scaled.end(),lo);
            const U offset=(base+K-wrap%K)%K;
            for (U t : target) {
                U index=t+offset;
                if (index>=K) index-=K;
                const auto& v=bins[index];
                if (v.empty() || v.back()<lo || v.front()>=hi) continue;
                const auto start=std::lower_bound(v.begin(),v.end(),lo);
                const auto stop=std::lower_bound(v.begin(),v.end(),hi);
                result.passed+=stop-start;
                for(auto it=start;it!=stop;++it) {
                    const U i=a+m*(*it+wrap-shift);
                    bool good=true;
                    for(const auto& gate:gates) {
                        if(!gate.passes(i)) {
                            good=false;
                            break;
                        }
                    }
                    if(good) result.terminal.push_back(i);
                }
            }
        };
        piece(shift,std::min(q,end),0);
        if (end>q) piece(0,end-q,q);
    }
    std::sort(result.terminal.begin(),result.terminal.end());
    require(std::adjacent_find(result.terminal.begin(),result.terminal.end())==
            result.terminal.end(),"duplicate terminal index");
    return result;
}

int main() {
    try {
        std::ios::sync_with_stdio(false);
        std::cin.tie(nullptr);
        U m,q,n,im,iq,K,km,kq,nt,nl,nr,ng;
        require(bool(std::cin>>m>>q>>n>>im>>iq>>K>>km>>kq>>nt>>nl>>nr>>ng),"missing header");
        require(m>1 && q>1 && m<1000000000 && q<1000000000 && n>0 &&
                n<=m*q && K==6467 && ng>=1 && ng<=20 && nt>0 && nt<=K && nl<=100000 && nr<=100000,
                "unsupported shape");
        auto values=[](U c,U bound) {
            std::vector<U> out(c);
            for(U& x:out) require(bool(std::cin>>x) && x<bound,"bad residue");
            std::sort(out.begin(),out.end());
            require(std::adjacent_find(out.begin(),out.end())==out.end(),"duplicated residue");
            return out;
        };
        const auto t=values(nt,K), x=values(nl,m), y=values(nr,q);
        std::vector<Gate> gates;
        for(U j=0;j<ng;++j) {
            U p; std::string word;
            require(bool(std::cin>>p>>word) && p>1 && p<1024 && word.size()==p,"invalid gate");
            Gate gate{p,static_cast<U>((static_cast<W>(1)<<64)/p),{}};
            for(char c:word) {
                require(c=='0'||c=='1',"invalid residue mask");
                gate.accepted.push_back(c=='1');
            }
            gates.push_back(std::move(gate));
        }
        const auto a=count(m,x,q,y,im,n,K,km,t,gates);
        const auto b=count(q,y,m,x,iq,n,K,kq,t,gates);
        require(a==b,"opposite exact terminal traversals differ");
        std::cout<<'['<<a.raw<<','<<a.passed<<",[";
        bool comma=false;
        for(U i:a.terminal) {
            if(comma) std::cout<<',';
            comma=true;
            std::cout<<i;
        }
        std::cout<<"]]\n";
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}
