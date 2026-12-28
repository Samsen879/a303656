// Here: bash code/triad.sh 0 8
// Dyadic prices for all three families, m>=32, from the stored order stream.
#include "packed.hpp"
#include <gmpxx.h>
#include <array>
#include <iostream>
#include <unordered_map>
#include <numeric>
#include <chrono>
#include <ctime>
#include <sys/resource.h>
using namespace packed;
using namespace std;
using U=__uint128_t;
using Z=mpz_class;
constexpr Word cut=32;
constexpr U unit=U(1)<<80;
Z lift(U x){return Z(Word(x))+(Z(Word(x>>64))<<64);}
unsigned lg(Word n){return 63-__builtin_clzll(n);}
Z pw(const Z& n,unsigned e){
    Z v;mpz_pow_ui(v.get_mpz_t(),n.get_mpz_t(),e);return v;
}
struct Sum{
    Word cnt=0;
    U h=0;
    void add(Word p){cnt++;h+=unit/p;}
    void join(const Sum& r){cnt+=r.cnt;h+=r.h;}
};
using Map=unordered_map<Word,Sum>;
struct Bin{
    Word cnt=0,num=0,arg=0;
    Z lo=0,hi=0,peak=0;
    void add(Word m,unsigned t,const Sum& h,unsigned u,unsigned v){
        // I(m)=(4/3)^u 2^v.  F=floor(2^30 (1+I(m)^3/2^29) m^(19t/20)).
        Z den=pw(Z(3),3*u);
        Z nume=(den<<30)+(Z(1)<<(1+6*u+3*v));
        Z p=pw(Z(m),19*t)*pw(nume,20),q=pw(den,20),n=p/q,f;
        mpz_root(f.get_mpz_t(),n.get_mpz_t(),20);
        chk(f>0&&pw(f,20)*q<=p&&p<pw(f+1,20)*q);
        Z a=lift(h.h)*f;
        lo+=a;hi+=(lift(h.h)+h.cnt)*(f+1);
        num++;cnt+=h.cnt;
        if(a>peak||(a==peak&&m<arg)){peak=a;arg=m;}
    }
    void out(int j,int i,int k){
        if(!cnt)return;
        cout<<j<<','<<i<<','<<k<<','<<cnt<<','<<num<<','<<lo<<','<<hi<<','<<peak<<','<<arg<<'\n';
    }
};
vector<unsigned> primes;
struct Cell{Word m;unsigned u,v;};
vector<Cell> ds;
void divisors(Word x){
    ds.clear();ds.push_back({1,0,0});
    auto attach=[&](Word t,unsigned e){
        auto n=ds.size();
        Word a=1;
        for(unsigned i=1;i<=e;i++){
            a*=t;
            for(size_t k=0;k<n;k++)ds.push_back({ds[k].m*a,ds[k].u+(t<=31),ds[k].v+(t>31)});
        }
    };
    for(Word t:primes){
        if(t*t>x)break;
        if(x%t)continue;
        unsigned e=0;
        do{x/=t;e++;}while(x%t==0);
        attach(t,e);
    }
    if(x>1)attach(x,1);
}
struct Panel{
    array<Map,3> price;
    Word n=0;
    void add(Entry r){
        n++;
        if(r.a>=cut)price[0][r.a].add(r.p);
        if(r.b>=cut)price[1][r.b].add(r.p);
        if(min(r.a,r.b)>=cut){
            Word c=gcd(r.a,r.b);
            if(c>=cut)price[2][c].add(r.p);
        }
    }
    void close(int j){
        if(!n)return;
        cout<<"total,"<<j<<','<<n<<'\n';
        for(int i=0;i<3;i++){
            struct Value{Sum s;unsigned u=0,v=0;};
            unordered_map<Word,Value> V;
            for(const auto& [x,h]:price[i]){
                divisors(x);
                for(auto z:ds)if(z.m>=cut){
                    auto& y=V[z.m];
                    y.s.join(h);y.u=z.u;y.v=z.v;
                }
            }
            price[i].clear();
            Bin r[39];
            for(const auto& [m,v]:V)r[lg(m)].add(m,i==2?2:1,v.s,v.u,v.v);
            for(int k=5;k<39;k++)r[k].out(j,i,k);
        }
        n=0;
    }
};
int main(int argc,char**argv){
    chk(argc==3);
    Word lo=stoul(argv[1]),hi=stoul(argv[2]);chk(lo<hi&&hi<=256);
    auto start=chrono::steady_clock::now();
    vector<unsigned char>b(1<<19,1);
    for(Word t=3;t<b.size();t+=2)if(b[t]){
        primes.push_back(t);
        for(Word k=t*t;k<b.size();k+=t)b[k]=0;
    }
    Panel w[39],sel;
    Word ctr[packed::count]{};
    for(Word i=lo;i<hi;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry r=f.next();
                chk(r.p<(1ULL<<39)&&r.a<=r.p/2&&r.b<=r.p/2&&(r.a&r.b&1));
                w[lg(r.p)].add(r);ctr[s]++;
                if(r.q<=31)sel.add(r);
            }
        }
        Word k=i?lg(border(i)):0;
        if(!i)for(int j=23;j<31;j++)w[j].close(j);
        else if(i+1==hi||lg(border(i+1))!=k)w[k].close(k);
        if((i+1)%8==0||i+1==hi)cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    sel.close(0);
    cout<<"counts";for(auto x:ctr)cout<<","<<x;cout<<'\n';
    struct rusage z{};getrusage(RUSAGE_SELF,&z);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<z.ru_maxrss<<endl;
}
