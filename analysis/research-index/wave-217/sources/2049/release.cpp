#include <algorithm>
#include <cstdint>
#include <iostream>
#include <tuple>
#include <unordered_map>
#include <vector>

using U=uint64_t;
using W=uint32_t;
using S=int64_t;
struct Atom {int e; W r,m; S lo,hi;};
struct State {W r,w,v,code; S lo,hi;};
W p,J;

void gen(const std::vector<Atom>& a,size_t i,State s,
         std::vector<State>& out) {
    if (i==a.size()) {
        out.push_back(s);
        return;
    }
    auto q=a[i];
    std::vector<W> r(q.e+1,1),w(q.e+1,1);
    for (int j=1;j<=q.e;++j) {
        r[j]=U(r[j-1])*q.r%p;
        w[j]=U(w[j-1])*q.m%J;
    }
    for (int j=0;j<=q.e;++j)
        gen(a,i+1,{W(U(s.r)*r[j]%p),W(U(s.w)*w[j]%J),
                   W(U(s.v)*w[q.e-j]%J),s.code*(q.e+1)+j,
                   s.lo+j*q.lo,s.hi+j*q.hi},out);
}

int main() {
    int n;
    if (!(std::cin>>p>>J)) return 1;
    std::vector<State> sides[2];
    S width=0;
    for (int side=0;side<2;++side) {
        std::cin>>n;
        std::vector<Atom> a(n);
        size_t size=1;
        for (auto& q:a) {
            std::cin>>q.e>>q.r>>q.m>>q.lo>>q.hi;
            if (side) width+=q.e*(q.hi-q.lo);
            size*=q.e+1;
        }
        sides[side].reserve(size);
        gen(a,0,{1,1,1,0,0,0},sides[side]);
    }
    auto &L=sides[0],&R=sides[1];
    auto by=[](State a,State b){
        return std::tie(a.r,a.lo)<std::tie(b.r,b.lo);
    };
    std::sort(R.begin(),R.end(),by);
    std::vector<W> offset(p+1);
    size_t i=0;
    for (W v=0;v<=p;++v) {
        while (i<R.size()&&R[i].r<v) ++i;
        offset[v]=i;
    }
    int cases;
    std::cin>>cases;
    for (int c=0;c<cases;++c) {
        int m;
        std::cin>>m;
        std::unordered_multimap<W,W> need;
        for (int j=0;j<m;++j) {
            W t,d;
            std::cin>>t>>d;
            need.emplace(t,d);
        }
        for (int b=0;b<4;++b) {
            W target,g,h;
            S lo,hi;
            std::cin>>target>>g>>h>>lo>>hi;
            U projected=0,hits=0;
            for (auto x:L) {
                W v=U(x.r)*target%p;
                auto end=R.begin()+offset[v+1];
                auto j=std::lower_bound(R.begin()+offset[v],end,
                              State{v,0,0,0,lo-x.hi-width,0},by);
                U ga=U(g)*x.w%J,hs=U(h)*x.v%J;
                for (;j!=end&&j->lo<=hi-x.lo;++j) {
                    if (j->hi+x.hi<lo) continue;
                    ++projected;
                    W key=(ga*j->w+hs*j->v)%J;
                    auto range=need.equal_range(key);
                    for (auto f=range.first;f!=range.second;++f) {
                        ++hits;
                        std::cout<<c<<' '<<b<<' '<<x.code<<' '
                                 <<j->code<<' '<<f->second<<'\n';
                    }
                }
            }
            std::cerr<<c<<' '<<b<<' '<<projected<<' '<<hits<<'\n';
        }
    }
}

