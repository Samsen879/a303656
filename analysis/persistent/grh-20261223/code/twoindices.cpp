// From here: bash code/twoindices.sh 0 256
#include "packed.hpp"
#include <chrono>
#include <numeric>
#include <array>
#include <iostream>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using U=Word;
using Big=__uint128_t;
static U limit(int j,int exponent,int denominator){
    Big bound=Big(1)<<(j*exponent);
    auto power=[&](U n){Big r=1;for(int k=0;k<denominator;k++)r*=n;return r;};
    U n=1;
    while(power(n+1)<=bound)n++;
    return n;
}
// Strip the primes below X^.1. Their product is odd, the threshold is
// never an odd integer at j>=23. Return the unstripped part, or zero if
// we already found a medium divisor.
static inline U rest(U a,U low,U high){
    U m=1;
    for(auto k:{3u,5u,7u,11u,13u}){
        if(k>low)break;
        while(a%k==0){m*=k;if(m>low)return 0;a/=k;}
    }
    return a<=high?0:a;
}
static bool prime(U a){
    chk(a>=3&&a%2==1);
    for(U k=3;k*k<=a;k+=2)if(a%k==0)return false;
    return true;
}
struct Counts {
    U total=0,both=0,largeC=0,medium=0,shape=0;
    U low=0,high=0;
};
int main(int argc,char **argv){
    chk(argc==3);
    int begin=stoi(argv[1]),end=stoi(argv[2]);
    chk(begin>=0&&end<=256&&begin<end);
    rlimit lim{512ull<<20,512ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    array<Counts,39> w{};
    for(int i=23;i<=38;i++){
        w[i].low=limit(i,1,10);w[i].high=limit(i,2,5);
        chk(w[i].low<=13||w[i].low==14);
    }
    for(int i=begin;i<end;i++){
        Reader file(path(".work/p",i));
        chk(file.head.lo==border(i)&&file.head.hi==border(i+1));
        U n=0;
        for(int j=0;j<packed::count;j++){
            file.start(j);Entry prev{};
            while(file.left){
                Entry x=file.next();
                chk(prev<x);prev=x;n++;
                int bit=63-__builtin_clzll(x.p);
                chk(bit>=23&&bit<=38);
                Counts &s=w[bit];s.total++;
                if(min(x.a,x.b)<=s.low)continue;
                s.both++;
                U C=gcd(x.a,x.b);
                if(C>s.high){s.largeC++;continue;}
                U l=rest(x.a,s.low,s.high),t=rest(x.b,s.low,s.high);
                if(!l||!t||!prime(l)||!prime(t)){s.medium++;continue;}
                U M=x.p/2,h=M/x.a,g=M/x.b,u=x.a/l,v=x.b/t,b=M/(l*t);
                chk(l!=t&&x.q==max(l,t)&&C==gcd(u,v)&&b*l*t==M&&b==lcm(u,v)*gcd(h,g));
                s.shape++;
                cout<<"shape,"<<bit<<','<<x.p<<','<<l<<','<<t<<','<<u<<','<<v<<','<<C<<','<<gcd(h,g)<<'\n';
            }
        }
        chk(n==file.head.rows[packed::count]);
        if((i+1)%16==0||i+1==end)cerr<<"to "<<i+1<<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    for(int j=23;j<=38;j++)if(w[j].total){
        auto &s=w[j];chk(s.both==s.largeC+s.medium+s.shape);
        cout<<"window,"<<j<<','<<s.total<<','<<s.low<<','<<s.high<<','<<s.both<<','<<s.largeC<<','<<s.medium<<','<<s.shape<<'\n';
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"peak KiB "<<ru.ru_maxrss<<endl;
}
