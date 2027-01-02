// Here: bash code/dualrows.sh 0 32 0
#include "packed.hpp"
#include <iostream>
#include <string>
#include <numeric>
#include <chrono>
#include <ctime>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using B=__uint128_t;
using U=Word;
static string wide(B x){
    string s;do{s+=char('0'+x%10);x/=10;}while(x);
    reverse(s.begin(),s.end());return s;
}
#include "splitrows.hpp"
#include "paircash.hpp"
struct Acc {
    U p=0,pairs=0;
    B lo=0,hi=0;
    void add(U n,B l,B h){
        if(!n)return;
        chk(l<=h&&l>0&&hi+h>=hi&&pairs+n>=pairs);
        p++;pairs+=n;lo+=l;hi+=h;
    }
    void save()const{cout<<" "<<p<<" "<<pairs<<" "<<wide(lo)<<" "<<wide(hi);}
};
#ifndef DUALROW_TYPES
struct Sums {
    Acc small,large,other;
    U n=0;
    void accept(const Entry&e,int j){
        static constexpr U T[]={15,17,19,22,24,28,31,35,40,45,50,57,64,72,82,92};
        chk(23<=j&&j<=38);
        n++;
        U X=1ull<<j,C=gcd(e.a,e.b);
        B P=B(e.a)*e.b;
        auto big=[&](B v){return v>=1000000||20000*v*v>X;};
        auto high=[&](U v){return v>=128||v*v*v*v*v*v>X;};
        if(!high(C)&&!big(P))return;
        U m=(B(X)<<32)/e.p;
        chk((1ull<<31)<=m&&m<1ull<<32);
        if(high(C)){
            U a=0,b=0,c=0,d=0;
            for(U v:SplitRows::divs(C))if(high(v)){
                if(v>T[j-23]){a+=v;b++;}
                else{c+=v;d++;}
            }
            chk(b+d>0&&((b>0)==(C>T[j-23])));
            small.add(d,B(c)*m,B(c)*(m+1));
            large.add(b,B(a)*m,B(a)*(m+1));
        }
        if(big(P)){
            U z=0;B r=0;auto v=SplitRows::divs(e.b);
            for(U u:SplitRows::divs(e.a))for(U w:v){
                B q=B(u)*w;
                if(big(q)){
                    U y=PairCash::root(q<<40);
                    chk(r+y>=r);r+=y;z++;
                }
            }
            chk(z>0&&r+z>=r&&r+z<=B(-1)/(m+1));
            other.add(z,r*m,(r+z)*(m+1));
        }
    }
};
int main(int argc,char**argv){
    chk(argc==4);
    unsigned a=stoul(argv[1]),b=stoul(argv[2]);
    U limit=stoull(argv[3]);
    chk(a<b&&b<=256&&(!limit||(a==0&&b==1&&10000000<limit&&limit<=(1u<<24))));
    auto start=chrono::steady_clock::now();
    Sums data[39]{};
    for(unsigned i=a;i<b;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();
                if(limit&&e.p>limit)continue;
                data[63-__builtin_clzll(e.p)].accept(e,63-__builtin_clzll(e.p));
            }
        }
        if(i%8==7)cerr<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    for(int j=23;j<=38;j++)if(data[j].n){
        auto&r=data[j];
        cout<<j<<" "<<r.n;r.small.save();r.large.save();r.other.save();cout<<"\n";
    }
    rusage mem{};getrusage(RUSAGE_SELF,&mem);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" RSS "<<mem.ru_maxrss<<endl;
}
#endif
