// From wd3-20261227: mkdir -p .work && TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/inert.cpp -o .work/inert && timeout 4800 .work/inert 4000000000 .work/inert.bin
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sys/resource.h>
#include <vector>
using namespace std;
using u32 = uint32_t;
using u64 = uint64_t;
using Clock = chrono::steady_clock;
struct Row {u32 p,h,g;};
static_assert(sizeof(Row)==12);

static u32 power(u64 x, u32 e, u32 p) {
    u64 y=1;
    while (e) {
        if (e&1) y=y*x%p;
        e>>=1;
        if (e) x=x*x%p;
    }
    return y;
}

struct Factors {
    u32 f[10]{};
    unsigned length=0;
    void add(u32 q) {
        assert(length<10 && (!length || q>f[length-1]));
        f[length++]=q;
    }
    Row orders(u32 p) {
        u32 m=(p-1)/2, h=m, g=m, part=m;
        for (unsigned j=0; j<length; ++j) {
            u32 q=f[j]; assert(part%q==0);
            do {part/=q;} while (part%q==0);
        }
        if (part>1) add(part);
        for (unsigned j=0; j<length; ++j) {
            u32 q=f[j];
            while (h%q==0 && power(9,h/q,p)==1) h/=q;
            while (g%q==0 && power(25,g/q,p)==1) g/=q;
        }
        assert(h>1 && g>1 && m%h==0 && m%g==0);
        // Also check the sign used to stratify the random-square model.
        assert(power(9,h,p)==1);
        u32 sign=power(5,g,p);
        assert(sign==((p%5==2 || p%5==3)?p-1:1));
        return {p,h,g};
    }
};

int main(int argc, char** argv) {
    assert(argc==3);
    u64 hi=stoull(argv[1]);
    assert(hi>=8 && hi<=4000000000ull && hi%4==0);
    u32 little=1;
    assert(*reinterpret_cast<uint8_t*>(&little)==1);
    rlimit lim{512ull<<20,512ull<<20};
    if(setrlimit(RLIMIT_AS,&lim)) return 2;
    auto start=Clock::now();
    vector<u32> primes;
    for (u32 q=3; u64(q)*q<=hi; q+=2) {
        bool prime=true;
        for (u32 r:primes) {
            if (r*r>q) break;
            if (q%r==0) {prime=false; break;}
        }
        if (prime) primes.push_back(q);
    }
    ofstream out(argv[2],ios::binary);
    assert(out);
    unsigned rows=0, equal=0, neg=0, upper=0;
    const u32 span=1u<<16;
    for (u32 a=1; a<hi/4; a+=span) {
        const u32 b=min(a+span,u32(hi/4));
        vector<uint8_t> composite(b-a);
        vector<Factors> table(b-a);
        for (u32 q:primes) {
            if (u64(q)*q>=4*b) break;
            // p=4i+3. Begin marking at p>=q*q so that p=q survives.
            u32 lower=max(a,(q*q-3+3)/4);
            u32 root=(q%4==1?3*q-3:q-3)/4;
            u32 first=lower+(root+q-lower%q)%q;
            for (u32 i=first;i<b;i+=q) composite[i-a]=1;
            // m=2i+1. For q>sqrt(m) we may encounter the last factor here.
            first=a+((q-1)/2+q-a%q)%q;
            for (u32 i=first;i<b;i+=q) if (!composite[i-a]) table[i-a].add(q);
        }
        vector<Row> buf; buf.reserve(b-a);
        for (u32 i=a;i<b;++i) if (!composite[i-a]) {
            Row x=table[i-a].orders(4*i+3);
            buf.push_back(x);
            ++rows;
            equal+=x.h==x.g;
            neg+=x.h==x.g && (x.p%5==2 || x.p%5==3);
            upper+=x.p>2000000000u;
        }
        out.write(reinterpret_cast<const char*>(buf.data()),buf.size()*sizeof(Row));
        assert(out.good());
        if ((a-1)%(1u<<27)==0 || b==hi/4) {
            rusage u{}; getrusage(RUSAGE_SELF,&u);
            cerr<<"p<="<<4*b<<" rows "<<rows<<" equal "<<equal<<" signed "<<neg
                <<" upper2b "<<upper<<" seconds "<<chrono::duration<double>(Clock::now()-start).count()
                <<" maxRSS_KiB "<<u.ru_maxrss<<"\n";
        }
    }
    out.close(); assert(out.good());
}
