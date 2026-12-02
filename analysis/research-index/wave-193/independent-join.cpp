#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

using U=uint64_t;
using A=std::array<U,3>;
U M,Q;
U mul(U x,U y) {return (__uint128_t)x*y%M;}
U power(U x,int k) { U a=1; while(k--) a=mul(a,x); return a; }
struct Block {int b,e,off,width; U x,y;};
std::vector<A> terms;
std::vector<Block> blocks;

// Stop at every valid assignment, then choose the next changed position.
// Each subset of changed positions has its unique increasing description.
void walk(int start,int budget,A cur) {
    terms.push_back(cur);
    for(int j=start;j<(int)blocks.size();++j) {
        auto b=blocks[j];
        U mask=((U(1)<<b.width)-1)<<b.off;
        for(int e=0;e<=b.e;++e) {
            int step=e-b.b;
            if(!step || std::abs(step)>budget) continue;
            U f=power(step>0?b.x:b.y,std::abs(step));
            U g=power(step>0?b.y:b.x,std::abs(step));
            walk(j+1,budget-std::abs(step),
                 {mul(cur[0],f),mul(cur[1],g),(cur[2]&~mask)|(U(e)<<b.off)});
        }
    }
}
std::vector<A> side(int budget) {
    int n; std::cin>>n;
    blocks.clear(); terms.clear();
    int off=0;
    A base{1,1,0};
    for(int j=0;j<n;++j) {
        Block b; std::cin>>b.b>>b.e>>b.x>>b.y;
        b.off=off; b.width=b.e==2?2:1; off+=b.width;
        if(off>64 || mul(b.x,b.y)!=1 || b.b<0 || b.b>b.e) std::exit(2);
        base[0]=mul(base[0],power(b.x,b.b));
        base[1]=mul(base[1],power(b.y,b.b));
        base[2]|=U(b.b)<<b.off;
        blocks.push_back(b);
    }
    walk(0,budget,base);
    return std::move(terms);
}
int main() {
    int bcap,nbranches;
    if(!(std::cin>>M>>Q>>bcap>>nbranches) || !Q || M%Q) return 1;
    auto left=side(bcap);
    auto right=side(bcap);
    bool dense=Q<=6000000;
    std::vector<uint32_t> begin,order;
    std::vector<std::pair<U,uint32_t>> sorted;
    std::vector<uint8_t> r29(right.size());
    if(dense) {
        begin.assign(Q+1,0);
        for(auto r:right) ++begin[r[0]%Q+1];
        for(size_t k=1;k<begin.size();++k) begin[k]+=begin[k-1];
        auto put=begin;
        order.resize(right.size());
        for(size_t i=0;i<right.size();++i) {
            auto j=put[right[i][0]%Q]++;
            order[j]=i;
            r29[j]=right[i][0]%29;
        }
    } else {
        for(uint32_t i=0;i<right.size();++i) sorted.emplace_back(right[i][0]%Q,i);
        std::sort(sorted.begin(),sorted.end());
    }
    std::vector<std::array<U,2>> li;
    for(auto l:left) li.push_back({l[1]%Q,l[0]%29});
    U keys=0,hits=0,probes=0,pairs=0;
    for(int h=0;h<nbranches;++h) {
        int m; std::cin>>m;
        keys+=m;
        std::map<U,std::vector<U>> goal;
        for(int j=0;j<m;++j) {U v; std::cin>>v; goal[v%Q].push_back(v);}
        for(auto& [r,vs]:goal) {
            std::sort(vs.begin(),vs.end());
            probes+=left.size();
            std::array<uint32_t,29> permitted{};
            for(int a=0;a<29;++a) for(int b=0;b<29;++b)
                if(std::any_of(vs.begin(),vs.end(),[&](U v){return v%29==U(a*b%29);}))
                    permitted[a]|=uint32_t(1)<<b;
            for(size_t i=0;i<left.size();++i) {
                U residue=(__uint128_t)r*li[i][0]%Q;
                auto keep=[&](uint32_t j) {
                    if(std::binary_search(vs.begin(),vs.end(),mul(left[i][0],right[j][0]))) {
                        ++hits;
                        std::cout<<h<<' '<<left[i][2]<<' '<<right[j][2]<<'\n';
                    }
                };
                if(dense) {
                    uint32_t mask=permitted[li[i][1]];
                    uint32_t from=begin[residue],to=begin[residue+1];
                    pairs+=to-from;
                    for(uint32_t j=from;j<to;++j) if((mask>>r29[j])&1) keep(order[j]);
                } else {
                    auto lo=std::lower_bound(sorted.begin(),sorted.end(),std::pair<U,uint32_t>{residue,0});
                    auto hi=std::upper_bound(sorted.begin(),sorted.end(),std::pair<U,uint32_t>{residue,UINT32_MAX});
                    pairs+=hi-lo;
                    for(;lo!=hi;++lo) keep(lo->second);
                }
            }
        }
    }
    std::cout<<"counts "<<left.size()<<' '<<right.size()<<' '<<keys<<' '<<hits<<' '<<probes<<' '<<pairs<<'\n';
}
