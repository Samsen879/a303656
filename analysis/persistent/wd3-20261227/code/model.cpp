// From wd3-20261227: mkdir -p .work && TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/model.cpp -lgmpxx -lgmp -o .work/model && timeout 4800 .work/model 4000000000 .work/inert.bin .work/model
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <sys/resource.h>
#include <vector>
#include <gmpxx.h>
using namespace std;
using u32=uint32_t;
using u64=uint64_t;
using u128=__uint128_t;
using Clock=chrono::steady_clock;
struct Row {u32 p,h,g;};
static_assert(sizeof(Row)==12);

string decimal(u128 n) {
    string s;
    do {s.push_back('0'+n%10);n/=10;} while(n);
    reverse(s.begin(),s.end());
    return s;
}

// Bins are disjoint, summation to cumulative values is done in Python.
constexpr u32 Dend[]={2001,10000,30000,50000,100000};
constexpr u32 Ebeg[]={1,2,3,10,30,100,1000};
constexpr u32 Pend[]={100000,1000000,10000000,100000000,1000000000,2000000000,4000000000u};
constexpr pair<unsigned,unsigned> theta[]={{0,1},{1,20},{1,10},{1,6},{1,5},{1,4},{1,3},{2,5},{1,2},{3,5}};
constexpr unsigned NT=size(theta);
struct Tally {
    u64 n=0, hits=0;
    u128 exact=0, rough=0;
    void add(u64 q, bool h, u64 r=0) {
        ++n; hits+=h;
        exact+=q; rough+=r;
    }
};
// "sign" 0=split p, 1=inert and 5 square, 2=inert and 5 nonsquare.
Tally dtab[size(Dend)][size(Ebeg)][64][3];
Tally ptab[size(Pend)][NT][64][3];
u64 primebins[size(Pend)][3]{};

// For a/b = theta and e = (p-1)/(2d), precompute the last integer p
// for which d^b <= p^(b-a). The LHS/RHS ratio grows strictly with p.
mpz_class power(u32 x,unsigned n) {
    mpz_class z;
    mpz_ui_pow_ui(z.get_mpz_t(),x,n);
    return z;
}
struct Thresholds {
    vector<u32> last[NT];
    size_t e[NT]{};
    explicit Thresholds(u32 hi) {
        last[0]={0,hi};
        for(unsigned t=1;t<NT;++t) {
            auto [a,b]=theta[t];
            auto& vec=last[t];
            vec.push_back(0);
            for(u32 j=1;vec.back()<hi;++j) {
                u32 lo=max(vec.back(),u32(1)), up=hi;
                auto c=power(2*j,b);
                auto ok=[&](u32 p) {return power(p-1,b)<=power(p,b-a)*c;};
                while(lo<up) {
                    u32 mid=lo+(up-lo+1)/2;
                    if(ok(mid)) lo=mid;
                    else up=mid-1;
                }
                assert(ok(lo) && (lo==hi || !ok(lo+1)));
                vec.push_back(lo);
            }
        }
    }
    void advance(u32 p) {
        for(unsigned t=0;t<NT;++t)
            while(last[t][e[t]]<p) ++e[t];
    }
    unsigned bucket(u32 index) const {
        return unsigned(upper_bound(begin(e),end(e),index)-begin(e)-1);
    }
};

struct Divisor {
    u32 d,phi,low,high;
    bool sf;
    unsigned mask() const {
        return 1u + (sf?2u:0u) + (sf && low>7?4u:0u)
            + (sf && low>31?8u:0u) + (sf && low>7 && high<=251?16u:0u)
            + (sf && low>31 && high<=997?32u:0u);
    }
};
struct Factors {
    u32 f[10]{};
    unsigned length=0;
    void add(u32 q) {
        assert(length<10 && (!length || q>f[length-1]));
        f[length++]=q;
    }
    // Enumerate odd divisors once, carrying phi and squarefreeness.
    void enumerate(u32 m,vector<Divisor>& ds) const {
        u32 rem=m>>__builtin_ctz(m);
        ds.clear(); ds.push_back({1,1,0,0,true});
        for(unsigned i=0; i<length || rem>1; ++i) {
            u32 q=i<length?f[i]:rem;
            assert(q>1 && rem%q==0);
            size_t count=ds.size();
            u32 qv=1;
            do {
                rem/=q;
                qv*=q;
                u32 phi=qv-qv/q;
                for(size_t j=0;j<count;++j) {
                    auto z=ds[j];
                    ds.push_back({qv*z.d,phi*z.phi,z.low?z.low:q,q,z.sf && qv==q});
                }
            } while(rem%q==0);
        }
        assert(ds.back().d==(m>>__builtin_ctz(m)));
    }
};
u64 scaled(u32 n,u32 d) {
    return u64(((u128(n)*n)<<64)/(u64(d)*d));
}

void save(const string& prefix) {
    ofstream d(prefix+"_d.csv"), p(prefix+"_p.csv"), n(prefix+"_n.csv");
    d<<"d_hi,e_lo,mask,sign,trials,exact_q64,rough_q64\n";
    p<<"p_hi,theta,mask,sign,trials,exact_q64,observed\n";
    n<<"p_hi,sign,primes\n";
    for(unsigned s=0;s<3;++s) {
        for(unsigned i=0;i<size(Pend);++i)
            n<<Pend[i]<<","<<s<<","<<primebins[i][s]<<"\n";
        for(unsigned f=1;f<64;++f) {
            for(unsigned i=0;i<size(Dend);++i) for(unsigned j=0;j<size(Ebeg);++j) {
                auto x=dtab[i][j][f][s];
                if(x.n) d<<Dend[i]<<","<<Ebeg[j]<<","<<f<<","<<s<<","<<x.n<<","
                         <<decimal(x.exact)<<","<<decimal(x.rough)<<"\n";
            }
            for(unsigned i=0;i<size(Pend);++i) for(unsigned j=0;j<NT;++j) {
                auto x=ptab[i][j][f][s]; auto [a,b]=theta[j];
                if(x.n) p<<Pend[i]<<","<<a<<"/"<<b<<","<<f<<","<<s<<","<<x.n<<","
                         <<decimal(x.exact)<<","<<x.hits<<"\n";
            }
        }
    }
    d.close(); p.close(); n.close(); assert(d && p && n);
}

int main(int argc,char** argv) {
    assert(argc==4);
    u64 limit=stoull(argv[1]);
    assert(limit>=8 && limit<=4000000000ull && limit%4==0);
    u32 hi=limit;
    string prefix=argv[3];
    rlimit lim{512ull<<20,512ull<<20};
    if(setrlimit(RLIMIT_AS,&lim)) return 2;
    ifstream input(argv[2],ios::binary);
    ofstream overlap(prefix+"_overlap.csv");
    assert(input && overlap);
    overlap<<"p,d,sign\n";
    auto start=Clock::now();
    Thresholds thresholds(hi);
    vector<u32> primes;
    for(u32 q=3;u64(q)*q<=hi;q+=2) {
        bool prime=true;
        for(u32 r:primes) {
            if (r*r>q) break;
            if (q%r==0) {prime=false;break;}
        }
        if(prime) primes.push_back(q);
    }
    const u32 span=1u<<16;
    vector<Divisor> ds;
    u64 pc=0, ic=0, eq=0, seen=0;
    // Independent full odd-prime sieve: p=2m+1, excluding 3 and 5.
    for (u32 a=3; a<hi/2; a+=span) {
        const u32 b=min(a+span,hi/2);
        vector<uint8_t> composite(b-a);
        vector<Factors> table(b-a);
        for(u32 q:primes) {
            if(u64(q)*q>=2*b) break;
            u32 lower=max(a,q*q/2);
            u32 first=lower+((q-1)/2+q-lower%q)%q;
            for(u32 m=first;m<b;m+=q) composite[m-a]=1;
            if(q*q>=b) continue;
            first=a+(q-a%q)%q;
            for(u32 m=first;m<b;m+=q) if(!composite[m-a]) table[m-a].add(q);
        }
        for(u32 m=a;m<b;++m) if(!composite[m-a]) {
            u32 p=2*m+1;
            bool inert=m&1;
            unsigned s=inert?1u+unsigned(p%5==2 || p%5==3):0;
            unsigned pi=lower_bound(begin(Pend),end(Pend),p)-begin(Pend);
            ++primebins[pi][s]; ++pc;
            u32 actual=0;
            if(inert) {
                Row r{};
                input.read(reinterpret_cast<char*>(&r),sizeof(r));
                assert(input && r.p==p && r.h>1 && r.g>1 && m%r.h==0 && m%r.g==0);
                ++ic;
                if(r.h==r.g) {
                    actual=r.h; ++eq;
                    if(actual<=100000) overlap<<p<<","<<actual<<","<<s<<"\n";
                }
                thresholds.advance(p);
            }
            table[m-a].enumerate(m,ds);
            for(size_t z=1;z<ds.size();++z) {
                auto x=ds[z];
                if(!inert && x.d>100000) continue;
                u32 e=m/x.d;
                unsigned f=x.mask();
                u64 q=scaled(x.phi,m);
                if(x.d<=100000) {
                    unsigned di=lower_bound(begin(Dend),end(Dend),x.d)-begin(Dend);
                    unsigned ei=upper_bound(begin(Ebeg),end(Ebeg),e)-begin(Ebeg)-1;
                    dtab[di][ei][f][s].add(q,false,scaled(x.d,p-1));
                }
                if(inert) {
                    auto ti=thresholds.bucket(e);
                    bool hit=x.d==actual;
                    seen+=hit;
                    ptab[pi][ti][f][s].add(q,hit);
                }
            }
        }
        if((a-3)%(1u<<28)==0 || b==hi/2) {
            rusage u{}; getrusage(RUSAGE_SELF,&u);
            cerr<<"p<="<<2*b<<" primes>=7 "<<pc<<" inert "<<ic<<" equal "<<eq
                <<" seconds "<<chrono::duration<double>(Clock::now()-start).count()
                <<" maxRSS_KiB "<<u.ru_maxrss<<"\n";
        }
    }
    assert(seen==eq);
    char extra;
    input.read(&extra,1); assert(input.eof() && !input.bad());
    overlap.close(); assert(overlap);
    save(prefix);
}
