// Replay here: mkdir -p .work && TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/exterior.cpp -o .work/exterior && .work/exterior 10000000 20000000 > .work/ex20.txt
// Integer (9) bounds, native lcm positive majorant, and a Schur diagnostic on a p-window.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <vector>

using namespace std;
using u32=uint32_t;
using u64=uint64_t;
using u128=__uint128_t;
constexpr u64 grid=10000000000000000000ull;
constexpr u64 egrid=1000000000000000ull;
string decimal(u128 n) {
    string s;
    do {s+=char('0'+n%10);n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
void check(bool v) {if(!v) throw logic_error("failed certificate invariant");}
u64 ceil_div(u128 a,u64 b) {
    u128 q=a ? (a-1)/b+1 : 0;
    check(q<=numeric_limits<u64>::max());
    return (u64)q;
}
u32 power(u32 a, u32 k, u32 p) {
    u64 x=1,b=a;
    for(;k;k>>=1) {
        if(k&1) x=x*b%p;
        b=b*b%p;
    }
    return (u32)x;
}
struct Row {
    u32 top,p,h,g,m,n,r,H;
    uint8_t head,tail;
    u64 weight;
    bool operator<(const Row& y) const {
        return top<y.top || (top==y.top && (r<y.r || (r==y.r && p<y.p)));
    }
};
struct Sums {
    u128 size=0,lower=0,extra=0,root=0;
};
// Sqrt estimates are corrected and certified by integer comparisons.
u64 root_floor(u128 n) {
    check(n<=(u128(1)<<120));
    u64 r=(u64)sqrtl((long double)n);
    while((u128)r*r>n) --r;
    while((u128)(r+1)*(r+1)<=n) ++r;
    return r;
}
u64 root_ceil(u128 n) {return n?1+root_floor(n-1):0;}
u64 upper_weight(u32 h,u32 g,u32 H) {
    u64 v=root_floor((u128)H*H*h*g);
    check(v!=0);
    return root_ceil(((u128(1)<<96)-1)/v+1);
}
array<u64,65536> root_cache;
u128 dyad(u64 m,u64 x,u64 y) {
    u64 f=m<root_cache.size()?root_cache[m]:root_ceil((u128)m<<48);
    auto t=(u128)x*y;
    check(t && f && t<=(~u128(0))/f);
    return ((t*f-1)>>56)+1;
}
struct Part {
    Sums a[21][21]{};
    void add(int i,int j,u64 den,u64 larger,u64 common) {
        check(i>=0 && j>=0 && i+j<=20 && den && larger && common && (u128)common*den>=larger);
        auto& v=a[i][j];
        v.size++;
        v.lower+=grid/den;
        v.extra+=(u128)grid*common/larger;
    }
};
struct Band {
    u64 primes=0,groups=0,maxsize=0;
    Part diag,pair;
    u128 schur=0,schur_lower=0;
    void print(int k) const {
        cout<<"band "<<k<<" "<<primes<<" "<<groups<<" "<<maxsize<<" "<<decimal(schur)<<"\n";
        if(schur_lower) cout<<"schur_floor "<<k<<" "<<decimal(schur_lower)<<"\n";
        for(int i=0;i<=20;i++) for(int j=0;j+i<=20;j++) for(int t=0;t<2;t++) {
            const auto& v=(t ? pair : diag).a[i][j];
            if(!v.size && !v.root) continue;
            cout<<"bin "<<k<<" "<<i<<" "<<j<<" "<<t<<" "<<decimal(v.size)<<" "<<decimal(v.lower)<<" "<<decimal(v.extra)<<" "<<decimal(v.root)<<"\n";
        }
    }
};
int band(u32 q) { return q==3 ? 0 : q<=31 ? 1 : q<=97 ? 2 : q<=997 ? 3 : q<=9973 ? 4 : 5; }
constexpr int nb=6;
Band bins[nb];
vector<u32> spf;
vector<bool> composite;
inline u32 first(u32 n) {check(n>1 && n%2==1);u32 f=spf[n/2];return f?f:n;}
inline pair<int,int> counts(u32 r) {
    int a=0,b=0;
    while(r>1) {
        u32 q=first(r);
        (q<=31?a:b)++;
        do {r/=q;} while(r%q==0);
    }
    return {a,b};
}
u32 order(u32 a,u32 p) {
    u32 k=(p-1)/2, t=k;
    while(t>1) {
        u32 q=first(t);
        while(k%q==0 && power(a,k/q,p)==1) k/=q;
        do { t/=q; } while(t%q==0);
    }
    // all surviving prime factors must fail the one-step deletion test
    check(power(a,k,p)==1);
    for(t=k;t>1;) {
        u32 q=first(t);
        check(power(a,k/q,p)!=1);
        do {t/=q;} while(t%q==0);
    }
    return k;
}
u32 strip(u32 n,u32 q) {while(n%q==0)n/=q; return n;}
// Normalize the row sum for r by the empty-support product G. Each update rounds upwards.
u64 row_bound(u32 r,u64 G,bool upper) {
    u64 y=G;
    while(r>1) {
        u32 q=first(r), a=0;
        u64 pp=1, v=q<=31?4:2,w=q<=31?3:1;
        do { r/=q; ++a; pp*=q; }while(r%q==0);
        // I(q)*((a+1)*(q-1)+1) / (pp*(q-1+I(q)))
        u128 num=(u128)y*v*((a+1ull)*(q-1)+1);
        u64 den=pp*(w*(q-1)+v);
        y=upper?ceil_div(num,den):(u64)(num/den);
    }
    return y;
}
#ifndef ORDERS_LIBRARY
int main(int argc,char** argv) {
    if(argc<3 || argc>4) throw invalid_argument("exclusive lower bound, inclusive upper bound[, 'dump' or 'schur']");
    const u32 lo=stoul(argv[1]),hi=stoul(argv[2]);
    string mode=argc==4?argv[3]:"direct";
    check(hi>lo && lo>=3 && hi<=400000000 && (mode=="direct" || mode=="schur" || (mode=="dump" && hi<=200000)));
    rlimit cap={1700ul<<20,1700ul<<20};
    if(setrlimit(RLIMIT_AS,&cap)) throw runtime_error("limit");
    for(u64 i=0;i<root_cache.size();i++) root_cache[i]=root_ceil((u128)i<<48);
    auto t0=chrono::steady_clock::now();
    auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
    composite.assign(hi/2+1,false); spf.assign(hi/4+1,0);
    for(u32 i=3;i<=hi/i;i+=2) if(!composite[i/2]) {
        for(u32 j=i*i;j<=hi;j+=2*i) {
            composite[j/2]=true;
            if(j<=hi/2 && !spf[j/2]) spf[j/2]=i;
        }
    }
    vector<Row> a;
    a.reserve(hi/23+1000);
    for(u32 p=7;p<=hi;p+=4) if(p>lo && !composite[p/2]) {
        const u32 h=order(9,p), g=order(25,p);
        const u64 D=(u64)h/gcd(h,g)*g;
        check(D>1 && (p-1)%(2*D)==0);
        u32 top=0,t=(u32)D;
        while(t>1) { top=first(t); t/=top; }
        const u32 m=strip(h,top), n=strip(g,top), r=strip((u32)D,top), H=max(h,g);
        auto [head,tail]=counts(r);
        check((u64)m/gcd(m,n)*n==r && D/r==max(h/m,g/n) && D%H==0);
        if(mode=="dump") cout<<"prime "<<p<<" "<<h<<" "<<g<<" "<<top<<" "<<m<<" "<<n<<" "<<r<<"\n";
        a.push_back({top,p,h,g,m,n,r,H,(uint8_t)head,(uint8_t)tail,upper_weight(h,g,H)});
    }
    sort(a.begin(),a.end());
    u64 pairs=0;
    for(size_t i=0,j=0;i<a.size();i=j) {
        j=i+1;
        while(j<a.size() && a[j].top==a[i].top) j++;
        pairs+=(u64)(j-i)*(j-i-1)/2;
    }
    cerr<<"p-window "<<lo<<" "<<hi<<", rows "<<a.size()<<", unordered pairs "<<pairs<<", generating time "<<elapsed()<<endl;
    cout<<"input "<<lo<<" "<<hi<<" "<<a.size()<<" "<<pairs<<" "<<grid<<" "<<egrid<<" "<<mode<<endl;
    u64 G=egrid,F=egrid;
    u32 prev=3;
    for(size_t from=0,to=0;from<a.size();from=to) {
        const u32 ell=a[from].top;
        for(;prev<ell;prev+=2) if(!composite[prev/2]) {
            u64 den=(prev<=31?3ull:1ull)*(prev-1);
            G+=ceil_div((u128)G*(prev<=31?4:2),den);
            F+=(u64)((u128)F*(prev<=31?4:2)/den);
            check(F<=G && G<5000ull*egrid);
        }
        to=from+1;
        while(to<a.size() && a[to].top==ell) to++;
        Band& z=bins[band(ell)];
        z.primes+=to-from;z.groups++;z.maxsize=max(z.maxsize,(u64)(to-from));
        for(size_t i=from,j=i;i<to;i=j) {
            u64 A=0,B=0;
            const u32 r=a[i].r;
            for(j=i;j<to && a[j].r==r;j++) {
                const Row& p=a[j];
                u32 L=max(p.h/p.m,p.g/p.n);
                z.diag.add(p.head,p.tail,(u64)p.H*L,(u64)p.H*p.H,r);
                z.diag.a[p.head][p.tail].root+=dyad((u64)p.m*p.n,p.weight,p.weight);
                u64 term=ceil_div((u128)r*egrid,p.H);
                check(A<=numeric_limits<u64>::max()-term); A+=term; B+=(u64)((u128)r*egrid/p.H);
            }
            u64 R=row_bound(r,G,true),S=row_bound(r,F,false);
            check(S<=R && B<=A);
            z.schur_lower+=(((u128)B*S/egrid)*B)/egrid;
            z.schur+=ceil_div((u128)ceil_div((u128)A*R,egrid)*A,egrid);
        }
        if(mode=="schur") continue;
        for(size_t i=from;i<to;i++) {
            const Row& x=a[i];
            for(size_t j=from;j<i;j++) {
                const Row& y=a[j];
                u32 u=gcd(x.m,y.m), v=gcd(x.n,y.n), d=gcd(x.r,y.r);
                const u32 P=max(x.h/u,x.g/v),Q=max(y.h/u,y.g/v);
                const u64 den=max((u64)y.H*P,(u64)x.H*Q);
                auto [b,c]=counts(d);
                z.pair.add(x.head+y.head-b,x.tail+y.tail-c,den,(u64)x.H*y.H,d);
                u32 rr=(u32)((u64)u/gcd(u,v)*v);
                auto [bc,cc]=rr==d?pair<int,int>(b,c):counts(rr);
                check(bc<=b && cc<=c);
                z.pair.a[x.head+y.head-bc][x.tail+y.tail-cc].root+=dyad((u64)u*v,x.weight,y.weight);
            }
        }
    }
    for(int k=0;k<nb;k++) bins[k].print(k);
    rusage u{}; getrusage(RUSAGE_SELF,&u);
    cerr<<"done in "<<elapsed()<<"s peak KiB="<<u.ru_maxrss<<endl;
}
#endif
