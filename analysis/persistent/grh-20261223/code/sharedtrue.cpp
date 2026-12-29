// Here: bash code/sharedtrue.sh 4096
#define BRIDGE_44
#define BRIDGE_LOW 8
#define BRIDGE_FUSED
#define BRIDGE_FRAMES
#include "packed.hpp"
#include <array>
#include <ctime>
#include <numeric>
#include <iostream>
#include <unordered_map>
#include <gmpxx.h>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using B=__uint128_t;
using U=uint64_t;
using Z=mpz_class;
Z huge(B a){return (Z(U(a>>64))<<64)+U(a);}
void collect(U& s,U n){chk(!__builtin_add_overflow(s,n,&s));}
void gather(B& s,B n){chk(!__builtin_add_overflow(s,n,&s));}

constexpr U sieve[]={3,5,7,11,13,17};
vector<U> primes;
struct Cell{
    U v=0,n=0;
    B square=0;
    void take(U x){
        collect(v,x);collect(n,1);gather(square,B(x)*x);
    }
    void operator+=(const Cell& z){
        collect(v,z.v);collect(n,z.n);gather(square,z.square);
    }
};
using Index=unordered_map<U,Cell>;
struct Prime {
    U labels=0,kept=0;
    Index full;
    void take(Entry e){
        labels++;
        chk((e.p>>41)&&e.p<(1ull<<43)&&e.q>=3&&e.q<=997&&e.a&&e.b);
        if(gcd(e.a,e.b)>1)return;
        kept++;
        U m=e.p>>1,r=m,z=1,l=1,s=1;
        chk(m%e.a==0&&m%e.b==0&&m%e.q==0);
        do{r/=e.q;}while(r%e.q==0);
        auto dec=[&](U p){
            chk(p<e.q);
            if(p<=31){l*=4;s*=3;}else l*=2;
            do{if(p<=17)z*=p;r/=p;}while(r%p==0);
        };
        for(U p:primes){
            if(p*p>r)break;
            if(r%p==0)dec(p);
        }
        if(r>1){U p=r;dec(p);}
        chk(r==1&&l<=(1u<<22)&&s<=65536&&m%z==0);
        B x=(B(l)<<64)/(B(m)*s);
        chk(x>0&&x<(B(1)<<46));
        full[z].take(U(x));
    }
};
struct Pay{
    U pairs=0;
    Z lower=0,upper=0;
    void support(const Cell& c,U j){
        U v=c.v,n=c.n;
        B b=c.square;
        chk(v+n>=v&&v+n<(1ull<<62)&&n<=319363696);
        chk(b<=B(v)*v);
        collect(pairs,n*(n-1));
        lower+=huge(B(v)*v-b)*j;
        upper+=huge(B(v+n)*(v+n)-b-2*B(v)-n)*j;
    }
};
array<Prime,998> data_;
static void gen(U z,Index& t,const Cell& c,unsigned i=0,U d=1){
    if(i==6){
        chk(z==1);t[d]+=c;return;
    }
    U p=sieve[i],w=1;
    while(z%p==0){z/=p;w*=p;}
    for(U q=1;q<=w;q*=p)gen(z,t,c,i+1,d*q);
}
static void price(U q){
    auto& a=data_[q];
    Index t;
    for(auto& [z,c]:a.full)gen(z,t,c);
    array<Pay,64> out;
    for(auto& [d,x]:t){
        U z=d,j=1,bits=0;
        for(unsigned i=0;i<6;i++){
            U p=sieve[i];
            if(z%p){j*=4;continue;}
            bits|=1u<<i;z/=p;
            if(z%p)j*=3*p-4;
            else{
                j*=3*(p-1);
                do{z/=p;j*=p;}while(z%p==0);
            }
        }
        chk(z==1&&j<=4096*d&&d<(1ull<<42));
        out[bits].support(x,j);
    }
    if(a.kept)chk(t.at(1).n==a.kept);
    cout<<"q "<<q<<" "<<a.labels<<" "<<a.kept<<" "<<a.full.size()<<" "<<t.size()<<'\n';
    for(unsigned i=0;i<64;i++)if(out[i].pairs){
        auto& v=out[i];
        cout<<i<<" "<<v.pairs<<" "<<v.lower<<" "<<v.upper<<'\n';
    }
}
int main(int argc,char**argv){
    chk(argc==2);int n=stoi(argv[1]);chk(n==4096||n==3072);
    for(U p=3;p<=997;p+=2){
        bool ok=true;for(auto l:primes)if(p%l==0){ok=false;break;}
        if(ok)primes.push_back(p);
    }
    for(int i=1024;i<n;i++){
        Reader f(path(".work/lo",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<8;s++){
            f.start(s);
            while(f.left){
                auto e=f.next();chk(e.q<=997);data_[e.q].take(e);
            }
        }
        if(i%256==255)cerr<<"end "<<i+1<<" CPU "<<clock()/1e6<<endl;
    }
    for(auto p:primes)price(p);
    rusage ru{};chk(!getrusage(RUSAGE_SELF,&ru));
    cerr<<"CPU "<<clock()/1e6<<" RSS "<<ru.ru_maxrss<<endl;
}
