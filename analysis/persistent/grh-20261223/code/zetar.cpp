// Replay here: bash code/zetar.sh 30
// Lower endpoints for the smoothed harmonic sum. All primes in (5,2^n].
#include <iostream>
#include <vector>
#include <array>
#include <cstdint>
#include <algorithm>
#include <cassert>
#include <numeric>
#include <ctime>
#include <sys/resource.h>
using namespace std;
using Q=uint64_t;
using W=__uint128_t;
constexpr Q one=Q(1)<<52;
constexpr W big=W(1)<<64;
constexpr int amb[4]={16,20,23,25};
#ifdef JOINT_RES
constexpr unsigned cap=63;
constexpr bool extra(unsigned a,unsigned b){return a==b;}
#else
constexpr unsigned cap=41;
constexpr bool extra(unsigned a,unsigned b){return a==1&&b==1;}
#endif
struct Item{unsigned u,v; Q count=0; array<W,4> fee={};};
Q lp(Q a,Q b){
    // 1<=a/b<=2. 17 odd terms in 2*atanh((a-b)/(a+b)).
    Q z=(W(a-b)<<52)/(a+b),t=z,r=0;
    for(unsigned i=1;i<=33;i+=2){
        r+=2*(t/i);
        t=(W(t)*z)>>52;t=(W(t)*z)>>52;
    }
    return r;
}
const Q ln2=lp(2,1);
Q pw(Q a,Q n,unsigned p){
    Q b=1;
    while(n){
        if(n&1)b=b*a%p;
        n>>=1;a=a*a%p;
    }
    return b;
}
string decimal(W n){
    if(n<10)return string(1,'0'+unsigned(n));
    return decimal(n/10)+char('0'+unsigned(n%10));
}
int main(int argc,char**argv){
    assert(argc==2);
    unsigned n=stoul(argv[1]);assert(16<=n&&n<=31);
    unsigned lim=1u<<n;
    vector<int> sieve(65536,1);
    vector<unsigned> primes;
    for(unsigned t=2;t<sieve.size();t++)if(sieve[t]){
        primes.push_back(t);
        if(t<256)for(size_t d=t*t;d<sieve.size();d+=t)sieve[d]=0;
    }
    vector<Item> V[cap+1];
    for(unsigned m=3;m<=cap;m+=2)
        for(unsigned a=1;a<=m;a+=2)if(m%a==0)
            for(unsigned b=1;b<=m;b+=2)if(m%b==0&&(lcm(a,b)==m||extra(a,b)))V[m].push_back({a,b});
    unsigned w=1u<<20;
    Q count=0,all=0;
    for(unsigned L=0;L<lim;L+=w){
        unsigned R=min(lim,L+w);
        vector<unsigned char> h(R-L,1);
        if(!L)h[0]=h[1]=0;
        for(unsigned t:primes){
            if(Q(t)*t>=R)break;
            for(Q k=max(Q(t)*t,Q((L+t-1)/t)*t);k<R;k+=t)h[k-L]=0;
        }
        all+=accumulate(h.begin(),h.end(),Q());
        for(unsigned p=L+3;p<R;p+=4)if(h[p-L]){
            count++;
            if(p<=5)continue;
            bool done=false;
            array<Q,4> fee={};unsigned A[cap+1]={},B[cap+1]={};
            A[1]=B[1]=1;
            for(unsigned m=3;m<=cap;m+=2)if((p-1)%m==0){
                if(!done){
                    unsigned b=31-__builtin_clz(p);
                    Q l=lp(p,1u<<b);
                    for(int i=0;i<4;i++){
                        unsigned j=amb[i];
                        if(b<j)fee[i]=big/p;
                        else fee[i]=(W(one+l+(b-j)*ln2)<<(12+j))/(Q(p)*p);
                    }
                    for(int i=1;i<4;i++)assert(fee[i-1]<=fee[i]);
                    done=true;
                }
                for(Item &r:V[m]){
                    unsigned a=r.u,b=r.v;
                    if(!A[a])A[a]=pw(9,(p/2)/a,p)==1?1:2;
                    if(A[a]!=1)continue;
                    if(!B[b])B[b]=pw(25,(p/2)/b,p)==1?1:2;
                    if(B[b]!=1)continue;
                    r.count++;
                    for(int i=0;i<4;i++)r.fee[i]+=fee[i];
                }
            }
        }
    }
    cout<<"range,"<<n<<","<<all<<","<<count<<","<<ln2<<"\n";
    for(unsigned m=3;m<=cap;m+=2)for(auto r:V[m]){
        cout<<m<<","<<r.u<<","<<r.v<<","<<r.count;
        for(int i=0;i<4;i++)cout<<","<<decimal(r.fee[i]);
        cout<<"\n";
    }
    rusage mem{};getrusage(RUSAGE_SELF,&mem);
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<mem.ru_maxrss<<"\n";
}
