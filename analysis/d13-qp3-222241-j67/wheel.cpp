#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint64_t;
using I = std::int64_t;

U inverse(U a, U mod) {
    I r=static_cast<I>(mod), s=static_cast<I>(a%mod), x=0, y=1;
    while (s) {
        I q=r/s;
        I t=r-q*s; r=s; s=t;
        t=x-q*y; x=y; y=t;
    }
    if (r!=1) throw std::runtime_error("inverse is nonunit");
    return static_cast<U>((x+static_cast<I>(mod))%static_cast<I>(mod));
}

struct Wheel {
    U mod=1;
    std::vector<U> values{0};
};

Wheel read_wheel() {
    U count;
    if (!(std::cin>>count) || count==0 || count>16) throw std::runtime_error("invalid wheel count");
    Wheel result;
    for (U j=0;j<count;++j) {
        U p,n;
        if (!(std::cin>>p>>n) || p<2 || p>2000 || !n || n>=p ||
            result.mod>2200000000ULL/p || result.values.size()*n>1000000)
            throw std::runtime_error("wheel resource or modulus bound");
        std::vector<U> choices(n);
        for (auto &r:choices)
            if (!(std::cin>>r) || r>=p) throw std::runtime_error("wrong wheel residue");
        std::sort(choices.begin(),choices.end());
        if (std::adjacent_find(choices.begin(),choices.end())!=choices.end())
            throw std::runtime_error("duplicate wheel residue");
        U iv=inverse(result.mod,p);
        std::vector<U> next;
        next.reserve(result.values.size()*n);
        for (U a:result.values) for (U b:choices)
            next.push_back(a+result.mod*((b+p-a%p)*iv%p));
        result.values.swap(next);
        result.mod*=p;
    }
    return result;
}

struct Gate { U p; std::string mask; };

int main(int argc,char** argv) {
    if (argc!=3) return 2;
    std::string mode=argv[1], direction=argv[2];
    bool emit=mode=="emit";
    if (!emit && mode!="count") return 2;
    if (direction!="forward" && direction!="reverse") return 2;
    try {
        Wheel left=read_wheel(),right=read_wheel();
        U iv=inverse(left.mod,right.mod);
        if (direction=="reverse") {
            std::swap(left,right);
            iv=inverse(left.mod,right.mod);
        }
        for (auto &r:right.values) r=r*iv%right.mod;
        std::sort(right.values.begin(),right.values.end());
        U bands;
        if (!(std::cin>>bands) || bands>16 || bands==0) throw std::runtime_error("wrong native band count");
        for (U b=0;b<bands;++b) {
            U state,n,alpha,beta,ng;
            if (!(std::cin>>state>>n>>alpha>>beta>>ng) || !n ||
                n>left.mod*right.mod || ng>24) throw std::runtime_error("bad native band");
            if (direction=="reverse") std::swap(alpha,beta);
            if (alpha>=left.mod || beta>=right.mod) throw std::runtime_error("offset outside original modulus");
            beta=beta*iv%right.mod;
            std::vector<Gate> gates(ng);
            for (auto &g:gates)
                if (!(std::cin>>g.p>>g.mask) || g.p<2 || g.p>2000 || g.mask.size()!=g.p ||
                    g.mask.find_first_not_of("01")!=std::string::npos)
                    throw std::runtime_error("bad translated gate mask");
            std::vector<U> counts(ng+1,0), hits;
            const U m=left.mod,q=right.mod;
            auto begin=right.values.begin(), end=right.values.end();
            for (U base:left.values) {
                U a=(base+m-alpha)%m;
                if (a>=n) continue;
                U h=(n-1-a)/m;
                U z=(a*iv+beta)%q;
                U stop=z+h+1;
                auto visit=[&](auto first,auto last,U wrap) {
                    counts[0]+=static_cast<U>(last-first);
                    if (!emit) return;
                    for (auto it=first;it!=last;++it) {
                        U index=a+m*(*it+wrap-z);
                        if (index>=n) throw std::runtime_error("CRT index outside closed height");
                        U j=0;
                        while (j<ng && gates[j].mask[index%gates[j].p]=='1') ++counts[++j];
                        if (j==ng) hits.push_back(index);
                    }
                };
                auto from=std::lower_bound(begin,end,z);
                if (stop<=q) {
                    visit(from,std::lower_bound(from,end,stop),0);
                } else {
                    visit(from,end,0);
                    visit(begin,std::lower_bound(begin,end,stop-q),q);
                }
            }
            std::sort(hits.begin(),hits.end());
            if (std::adjacent_find(hits.begin(),hits.end())!=hits.end())
                throw std::runtime_error("duplicate selected index");
            std::cout<<state;
            for (U c:counts) std::cout<<' '<<c;
            std::cout<<" |";
            for (U h:hits) std::cout<<' '<<h;
            std::cout<<'\n';
        }
    } catch (const std::exception &e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}
