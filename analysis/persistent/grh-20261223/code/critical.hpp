// Replay: bash code/census.sh 128 129 sample
// Or: bash code/spaced.sh 4096 4100 census-sample
#pragma once
#include <fstream>
#include <tuple>
#include <zstd.h>
namespace critical {
using u64=uint64_t;
using u128=__uint128_t;
constexpr u64 scale=59049;
constexpr u64 floors[]={20943511,32636884,50859008,79255075,123505495,192462215};
constexpr u64 format=2026122901;
struct Hit{u64 a,b,w;};
using Bytes=std::vector<unsigned char>;
static inline bool rare(u128 p,u64 m){return p>=32768||p*p*p>m;}
static inline bool big(u64 c,int j){return c>=256||c*c*c*c*c*c>(1ull<<j);}
static inline bool trace(const Entry& e,int j){
    return u128(e.a)*e.b>floors[j-38]||big(std::gcd(e.a,e.b),j);
}
static inline std::vector<u64> divs(u64 n){
    std::vector<u64> a{1};
    auto take=[&](u64 p){
        auto k=a.size();
        for(u64 v=p;n%p==0;v*=p){
            n/=p;
            for(size_t i=0;i<k;i++)a.push_back(a[i]*v);
        }
    };
    for(u64 p=3;p*p<=n;p+=2)if(n%p==0)take(p);
    if(n>1)take(n);
    return a;
}
static inline u64 inflate(u64 n,const std::vector<u64>& primes){
    u64 w=scale;
    for(u64 p:primes)if(n%p==0){
        if(p<=31){chk(w%3==0);w=w/3*4;}
        else w*=2;
    }
    chk(w<=2048*scale);return w;
}
static inline std::vector<u64> primes(u64 m,u64 q){
    chk(q>1&&m%q==0);
    std::vector<u64> a{q};
    do{m/=q;}while(m%q==0);
    for(u64 p=3;p*p<=m;p+=2)if(m%p==0){
        a.push_back(p);do{m/=p;}while(m%p==0);
    }
    if(m>1)a.push_back(m);
    return a;
}
static inline void put(Bytes& b,u64 x){
    while(x>=128){b.push_back((x&127)+128);x>>=7;}
    b.push_back(x);
}
struct Stream {
    Bytes b;
    size_t i=0;
    u64 get(){
        u64 x=0;
        for(unsigned k=0;;k+=7){
            chk(k<=56&&i<b.size());
            auto c=b[i++];x|=u64(c&127)<<k;
            if(c<128){chk(!k||c);return x;}
        }
    }
    void read(const std::string& name){
        std::ifstream input(name,std::ios::binary|std::ios::ate);
        chk(input.good()&&input.tellg()>0&&input.tellg()<(1ll<<27));
        Bytes comp(input.tellg());input.seekg(0);
        input.read((char*)comp.data(),comp.size());chk(input.good());
        auto z=ZSTD_getFrameContentSize(comp.data(),comp.size());
        chk(z>0&&z<(1ll<<27));b.resize(z);i=0;
        chk(ZSTD_decompress(b.data(),z,comp.data(),comp.size())==z);
    }
    void write(const std::string& name){
        Bytes comp(ZSTD_compressBound(b.size()));
        auto z=ZSTD_compress(comp.data(),comp.size(),b.data(),b.size(),4);
        chk(!ZSTD_isError(z));
        std::ofstream out(name,std::ios::binary);
        out.write((const char*)comp.data(),z);out.close();chk(out.good());
        Stream test;test.read(name);chk(test.b==b);
    }
};
struct Census {
    std::vector<Hit> hits;
    std::vector<Entry> extra;
    u64 n=0,small=0,high=0;
    void add(const Entry& e,int j){
        u64 m=e.p>>1;
        u128 ab=u128(e.a)*e.b;
        if(!rare(ab,m))return;
        chk(j>=38&&j<=43&&e.p>>j==1&&e.p%4==3&&m%e.a==0&&m%e.b==0);
        n++;
        bool s=big(std::gcd(e.a,e.b),j),h=ab>floors[j-38];
        if(s||h)extra.push_back(e);
        small+=s;high+=h;
        auto p=primes(m,e.q),v=divs(e.b);
        for(u64 x:divs(e.a))for(u64 y:v)if(rare(u128(x)*y,m))
            hits.push_back({x,y,inflate(m/std::gcd(x,y),p)});
    }
    Stream encode(u64 lo,u64 hi,int j,u64 labels,bool sample){
        std::sort(hits.begin(),hits.end(),[](const Hit&a,const Hit&b){
            return std::tie(a.a,a.b)<std::tie(b.a,b.b);
        });
        std::sort(extra.begin(),extra.end(),[](const Entry&a,const Entry&b){return a.p<b.p;});
        Stream out;auto& b=out.b;
        for(u64 x:{format,lo,hi,u64(j),labels,u64(sample),n,u64(hits.size()),small,high,u64(extra.size())})put(b,x);
        u64 p=0;
        for(auto& e:extra){
            chk(e.p>p);
            put(b,(e.p>>2)-(p>>2));p=e.p;
            u64 c=std::gcd(e.a,e.b);
            put(b,c/2);put(b,e.a/c/2);put(b,e.b/c/2);put(b,e.q/2);
        }
        u64 a=0,y=0;
        for(size_t i=0;i<hits.size();){
            auto h=hits[i];u64 w=0;size_t t=i;
            do{chk(w+hits[t].w>w);w+=hits[t].w;++t;}
            while(t<hits.size()&&hits[t].a==h.a&&hits[t].b==h.b);
            if(h.a!=a)y=0;
            chk(h.a>=a&&h.b>y);
            put(b,(h.a>>1)-(a>>1));put(b,(h.b>>1)-(y>>1));
            put(b,t-i);put(b,w);
            a=h.a;y=h.b;i=t;
        }
        return out;
    }
    void save(const std::string& name,u64 lo,u64 hi,int j,u64 labels,bool sample){
        encode(lo,hi,j,labels,sample).write(name);
    }
};
} // namespace critical
