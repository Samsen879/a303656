// Here: bash code/crossold.sh 0 1
#pragma once
#include "critical.hpp"
namespace crossdata {
using critical::u64;
using critical::u128;
using critical::Stream;
using critical::put;
static constexpr u64 version=2026122902;
static inline bool accept(const Entry&e,int j) {
    u128 P=u128(e.a)*e.b;
    if(P>=1000000||10000*P*P>(e.p>>1))return true;
    if(j<=38)return false; // C^6 > X implies 10000 P^2 > X for j<=38.
    return critical::big(std::gcd(e.a,e.b),j);
}
struct Group {
    std::vector<Entry> sel;
    void collect(const Entry&e){sel.push_back(e);}
    Stream encode(u64 lo,u64 hi,u64 labels,bool sample) {
        chk(sel.size()<=labels&&sel.size()<(1ull<<23));
        std::sort(sel.begin(),sel.end(),[](const Entry&a,const Entry&b){return a.p<b.p;});
        Stream s;
        for(u64 v:{version,lo,hi,labels,u64(sample),u64(sel.size())})put(s.b,v);
        u64 p=0;
        for(auto&e:sel){
            chk(e.p>p&&e.p%4==3&&e.p>border(lo)&&e.p<=border(hi)&&e.q>1);
            chk((e.p/2)%e.a==0&&(e.p/2)%e.b==0);
            int j=63-__builtin_clzll(e.p);
            chk(j>=23&&j<=43&&accept(e,j));
            put(s.b,(e.p>>2)-(p>>2));p=e.p;
            u64 c=std::gcd(e.a,e.b);
            put(s.b,c>>1);put(s.b,(e.a/c)>>1);put(s.b,(e.b/c)>>1);
        }
        return s;
    }
};
}
