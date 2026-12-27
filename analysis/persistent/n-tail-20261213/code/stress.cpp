// Here: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/stress.cpp -o .work/stress && .work/stress 400000000 20000000000 5000 3000 > .work/stress20.csv
// Common enumerator. Main only locates high diagonal entries, stress_sum.cpp uses the same prime sieve.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cmath>
#include <iostream>
#include <numeric>
#include <queue>
#include <stdexcept>
#include <vector>
#include <sys/resource.h>
using namespace std;
using u32=uint32_t;using u64=uint64_t;using u128=__uint128_t;
void check(bool t){if(!t)throw logic_error("stress");}
const u32 block=1<<20;
struct Candidate{
    u64 r;
    uint16_t primes[14];
    uint16_t count;
};
struct Hit {
    double score;
    u64 p,h,g;
    bool operator<(const Hit& x)const {return score>x.score;}
};
u64 power(u64 x,u64 e,u64 p){
    u64 u=1;
    for(;e>0;e/=2){
        if(e%2)u=(u128)u*x%p;
        x=(u128)x*x%p;
    }
    return u;
}
u64 order(const Candidate& t,u64 a,u64 p){
    u64 n=(p-1)/2;
    for(int i=0;i<t.count;i++){
        u64 q=t.primes[i];
        while(n%q==0&&power(a,n/q,p)==1)n/=q;
    }
    return n;
}
double score(const Candidate& t,u64 h,u64 g){
    u64 H=max(h,g),d=lcm(h,g);
    if(H==d)return 0;
    double val=(double)d/H/H;
    for(u32 k=t.count;k>0;k--){
        u64 v=t.primes[k-1];
        if(d%v)continue;
        if(v<=31)val*=4./3;
        do{val/=v;d/=v;}while(d%v==0);
        for(u32 j=0;j<k-1;j++)if(d%t.primes[j]==0)val*=t.primes[j]<=31?4./3:2.;
        return val;
    }
    throw logic_error("factor");
}
template <class Collector>
void visit(u64 lo,u64 hi,u32 B,Collector& out){
    check(lo%4==0&&lo>=1000&&lo<hi&&hi<=2000000000000ull&&100<=B&&B<=65000);
    rlimit lim{1200ull<<20,1200ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    u32 P=max(B,(u32)sqrtl(hi)+3);
    check((u64)P*P>hi);
    vector<u32> primes;vector<bool> sieve(P+1);
    for(u32 i=3;i<=P;i+=2)if(!sieve[i]){
        primes.push_back(i);
        if(i<=P/i)for(u32 j=i*i;j<=P;j+=2*i)sieve[j]=true;
    }
    vector<u32> index(block);
    vector<Candidate> cs;
    vector<u64> ps;
    u64 count=0,n=0;
    auto start=chrono::steady_clock::now();
    auto seconds=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    for(u64 base=lo/4;base<=(hi-3)/4;base+=block){
        const u32 size=min((u64)block,(hi-3)/4-base+1);
        fill(index.begin(),index.end(),0);
        u64 p0=4*base+3;
        for(u64 q:primes){
            if(q*q>=p0+4*size)break;
            // Start at the first p=3 mod 4 in our interval divisible by q.
            u64 j=(((q%4==3?q:3*q)-3)/4+q-base%q)%q;
            if(p0+4*j==q)j+=q;
            for(;j<size;j+=q)index[j]=~0u;
        }
        ps.clear();cs.clear();
        for(u32 j=0;j<size;j++)if(index[j]==0){
            index[j]=ps.size();
            u64 p=p0+4*j;
            ps.push_back(p);
            Candidate c{};c.r=(p-1)/2;
            cs.push_back(c);
        }
        count+=ps.size();
        for(u64 q:primes){
            if(q>B)break;
            for(u64 j=((q-1)/2+q-base%q)%q;j<size;j+=q)if(index[j]!=~0u){
                auto& c=cs[index[j]];
                check(c.r%q==0&&c.count<14);
                c.primes[c.count++]=q;
                do {c.r/=q;}while(c.r%q==0);
            }
        }
        for(u32 i=0;i<ps.size();i++)if(cs[i].r==1){
            n++;
            out.include(cs[i],ps[i]);
        }
        if(((base-lo/4)/block)%1000==999)cerr<<"to "<<p0+4*size-1<<" count "<<n<<" wall "<<seconds()<<endl;
    }
    out.finish(count,n);
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"wall,KiB "<<seconds()<<" "<<r.ru_maxrss<<endl;
}
#ifndef STRESS_LIBRARY
struct Locator{
    priority_queue<Hit> pq;
    u32 keep;
    u64 m=0,z=0;
    void include(const Candidate& t,u64 p){
        u64 h=order(t,9,p);
        if(h*23>(p-1)/2)return;
        m++;
        u64 g=order(t,25,p);
        if(g*23>(p-1)/2)return;
        z++;
        double v=score(t,h,g);
        if(v<=0||(pq.size()>=keep&&v<=pq.top().score))return;
        pq.push({v,p,h,g});if(pq.size()>keep)pq.pop();
    }
    void finish(u64 count,u64 n){
        vector<Hit> result;
        while(!pq.empty()){result.push_back(pq.top());pq.pop();}
        reverse(result.begin(),result.end());
        cout<<"p,h,g\n";
        double sum=0;
        for(const auto& e:result){cout<<e.p<<","<<e.h<<","<<e.g<<"\n";sum+=e.score;}
        cerr<<"prime,smooth,first,both,retained,sum "<<count<<" "<<n<<" "<<m<<" "<<z<<" "<<result.size()<<" "<<sum<<endl;
    }
};
int main(int argc,char **argv){
    if(argc!=5)throw invalid_argument("lo hi smooth_base max_rows");
    u64 lo=stoull(argv[1]),hi=stoull(argv[2]);u32 B=stoul(argv[3]),keep=stoul(argv[4]);
    check(lo%4==0&&lo>=1000&&lo<hi&&hi<=2000000000000ull&&100<=B&&B<=65000&&keep<=80000&&keep>=10);
    Locator finder;
    finder.keep=keep;
    visit(lo,hi,B,finder);
}
#endif
