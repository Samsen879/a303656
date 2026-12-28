// Here: bash code/pairmoment.sh 0 32
// Outward rational brackets for sum max(C^(7/4), (AB)^(2/3)), by floor(log2 p).
#include "packed.hpp"
#include <iostream>
#include <string>
#include <numeric>
#include <chrono>
#include <ctime>
#include <sys/resource.h>
using namespace packed;
using namespace std;
using U=__uint128_t;
string digits(U x){
    string s;
    do{s+=char('0'+x%10);x/=10;}while(x);
    reverse(s.begin(),s.end());return s;
}
constexpr Word unit=1024,K=4096;
struct Span{Word lo,hi;};
Span root7[K+1],root2[K+1];
U pow0(U x,int n){U y=x;while(--n)y*=x;return y;}
Span near0(Word x,int a,int b){
    // floor and ceil of unit*x^(a/b).  Evaluate (y^2)^2 only for y<2^32.
    U z=pow0(x,a)*pow0(unit,b);
    Word l=0,r=Word(1)<<32;
    while(l+1<r){
        Word t=(l+r)/2;
        if(pow0(t,b)<=z)l=t;else r=t;
    }
    chk(l<(Word(1)<<31)||x==K);
    return {l,l+(pow0(l,b)!=z)};
}
struct Range{U a,b;};
template<int a,int b> Range lookup(U x,Span* tab){
    int m=0;
    U v=x;
    while(v>=K){m++;v>>=b;}
    int bits=a*m;
    chk(bits<90);
    Word top=Word(v)+((v<<(b*m))!=x);
    return {U(tab[Word(v)].lo)<<bits,U(tab[top].hi)<<bits};
}
struct Totals{
    U C0=0,C1=0,P0=0,P1=0,J0=0,J1=0;
    Word cnt=0,large=0,maxC=0,maxCp=0,maxPp=0;
    U maxP=0;
    void add(const Entry& t){
        Word c=gcd(t.a,t.b);U p=U(t.a)*t.b;
        auto x=lookup<7,4>(c,root7),y=lookup<2,3>(p,root2);
        cnt++;large+=c>=K||p>=K;
        C0+=x.a;C1+=x.b;P0+=y.a;P1+=y.b;
        J0+=max(x.a,y.a);J1+=max(x.b,y.b);
        if(c>maxC||(c==maxC&&t.p<maxCp)){maxC=c;maxCp=t.p;}
        if(p>maxP||(p==maxP&&t.p<maxPp)){maxP=p;maxPp=t.p;}
    }
    void dump(int j){
        if(!cnt)return;
        cout<<j<<","<<cnt<<","<<large;
        for(U x:{C0,C1,P0,P1,J0,J1})cout<<","<<digits(x);
        cout<<","<<maxC<<","<<maxCp<<","<<digits(maxP)<<","<<maxPp<<"\n";
    }
};
int main(int argc,char**argv){
    chk(argc==3);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);chk(0<=lo&&lo<hi&&hi<=256);
    auto start=chrono::steady_clock::now();
    for(Word i=0;i<=K;i++){root7[i]=near0(i,7,4);root2[i]=near0(i,2,3);}
    Totals w[39],sm;
    Word ctr[packed::count]{};
    for(int i=lo;i<hi;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry r=f.next();
                chk(r.a<r.p&&r.b<r.p);
                int j=63-__builtin_clzll(r.p);
                w[j].add(r);ctr[s]++;
                if(r.q<=31)sm.add(r);
            }
        }
        if((i+1)%8==0||i==hi-1)cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"counts";for(auto x:ctr)cout<<","<<x;cout<<"\n";
    for(int j=23;j<39;j++)w[j].dump(j);
    sm.dump(0);
    struct rusage z{};getrusage(RUSAGE_SELF,&z);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<z.ru_maxrss<<endl;
}
