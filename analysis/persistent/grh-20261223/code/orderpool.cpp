// Here: bash code/orderpool.sh 0 512
#define BRIDGE_44
#include "packed.hpp"
#include <chrono>
#include <cmath>
#include <ctime>
#include <iostream>
#include <fstream>
#include <numeric>
#include <sstream>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using U=Word;
using B=__uint128_t;
#include "crossdata.hpp"
static string wide(B a) {
    string s;
    do {s+=char('0'+a%10);a/=10;}while(a);
    reverse(s.begin(),s.end());return s;
}
static U root(B n) {
    U a=U(sqrt((double)n));
    chk(a<(U(1)<<63));
    while(B(a)*a>n)--a;
    while(B(a+1)*(a+1)<=n)++a;
    return a;
}
static U nested(U x,int e,int bits) {
    chk(x&&(e==2||e==5)&&bits<=30&&x<(U(1)<<44));
    // Each new square root is 1/2-Lipschitz on the normalized range [1,infty).
    // At most one more unit is lost per floor, so use a+2 as the upper endpoint.
    U a=root(B(x)<<(2*bits));
    for(int i=1;i<e;i++)a=root(B(a)<<bits);
    return a;
}
static void plusTo(B& a,B b) {chk(a+b>=a);a+=b;}
struct Grid {
    B lo=0,hi=0;
    void add(B a,B b) {chk(a<=b);plusTo(lo,a);plusTo(hi,b);}
    void out()const {cout<<" "<<wide(lo)<<" "<<wide(hi);}
};
struct Scale {
    U lo,hi;
    explicit Scale(U d) {
        U a=nested(d,5,30);chk(a<(U(1)<<32));
        lo=B(a)*a*a>>60;
        hi=(B(a+2)*(a+2)*(a+2)+(B(1)<<60)-1)>>60;
    }
    void add(Grid& g,U n,B a,B b)const {
        if(!n)return;
        chk(n<(1ull<<29)&&b>0&&a<=b&&b<(B(1)<<86));
        U x=n==1?1ull<<24:nested(n,2,24);
        U l=B(lo)*x>>28,h=(B(hi)*(x+2*(n>1))+(1ull<<28)-1)>>28;
        chk(h<(1ull<<42));
        g.add(a*l,b*h); // denominator 2^(62+26+14) = 2^102
    }
};
struct Tot {
    U n=0,m=0,high=0,both=0,ds=0,repeated=0,nPairs=0,nMany=0,nCross=0;
    U cm=0,cmr=0,mPairs=0,mMany=0,mCross=0,mcPairs=0;
    Grid full,base,zero,excess,ss;
    void out()const {
        cout<<"union "<<n<<" "<<m<<" "<<high<<" "<<both<<" "<<ds<<" "<<repeated
            <<" "<<nPairs<<" "<<nMany<<" "<<nCross<<endl;
        cout<<"largeC "<<cm<<" "<<cmr<<" "<<mPairs<<" "<<mMany<<" "<<mCross<<" "<<mcPairs<<endl;
        cout<<"Z102";full.out();base.out();zero.out();excess.out();cout<<endl;
        cout<<"S62";ss.out();cout<<endl;
    }
};
using Item=pair<U,U>;
static void evaluate(const vector<Item>& list,ostream& pairs) {
    Tot totals;
    for(size_t i=0,k;i<list.size();i=k) {
        U d=list[i].first,prev=0;
        B a=0;U first=0,last=0,m=0,h=0,ov=0;
        U jf=0,jl=0,mf=0,ml=0,same=0,local=0;
        k=i;
        while(k<list.size()&&list[k].first==d){
            U v=list[k++].second,c=v/(d+1),r=v%(d+1);
            U M=c*d,p=2*M+1,j=63-__builtin_clzll(p);
            chk(c>prev&&r&&d%r==0);prev=c;
            bool large=critical::big(c,j);
            B P=B(c)*c*r;
            bool high=P>=1000000||10000*P*P>M;
            chk(large||high);
            U t=root((B(1)<<124)/(B(d)*(d/r)));
            plusTo(a,t);
            if(high){h++;totals.ss.add(t,t+1);}
            if(k==i+1)jf=j;
            jl=j;
            if(large) {
                if(!m){first=p;mf=j;}
                if(ml!=j)local=0;
                ml=j;last=p;
                same+=local++;m++;ov+=high;
            }
        }
        U n=k-i;
        chk(n<(U(1)<<29));
        totals.n+=n;totals.m+=m;totals.high+=h;totals.both+=ov;
        totals.ds++;totals.repeated+=n>1;totals.nPairs+=n*(n-1)/2;
        totals.nMany=max(n,totals.nMany);totals.nCross+=jf!=jl;
        Scale scale(d);
        scale.add(totals.full,n,a,a+n);scale.add(totals.base,1,a,a+n);
        if(!m)continue;
        totals.cm++;totals.cmr+=m>1;totals.mPairs+=m*(m-1)/2;
        totals.mMany=max(m,totals.mMany);totals.mCross+=mf!=ml;
        totals.mcPairs+=m*(m-1)/2-same;
        U f=(U(1)<<62)/d;
        scale.add(totals.zero,m,B(m)*f,B(m)*(f+1));
        scale.add(totals.excess,m-1,B(m-1)*f,B(m-1)*(f+1));
        if(m>1) {
            pairs<<d<<" "<<m<<" "<<first<<" "<<last<<" "<<same;
            if(m>2)for(size_t u=i;u<k;u++){
                U c=list[u].second/(d+1),p=2*c*d+1;
                if(p>first&&p<last&&critical::big(c,63-__builtin_clzll(p)))pairs<<" "<<p;
            }
            pairs<<"\n";
        }
    }
    chk(totals.n==list.size()&&totals.n+totals.both==totals.m+totals.high);
    totals.out();
}
int main(int argc,char**argv) {
    chk(argc>=5);
    auto start=chrono::steady_clock::now();
    ofstream pairs(argv[1]);chk(pairs.good());
    U lo=stoull(argv[2]),limit=stoull(argv[3]),last=0,total=0;
    chk(lo<limit&&limit<=4096);
    for(int i=4;i<argc;i++){
        critical::Stream s;
        s.read(argv[i]);chk(s.get()==crossdata::version);
        s.get();s.get();s.get();chk(s.get()==0);
        U n=s.get();chk(n<(U(1)<<23));total+=n;
    }
    chk(total>0&&total<115000000);
    vector<Item> all,sample;all.reserve(total);
    for(int i=4;i<argc;i++){
        critical::Stream s;
        s.read(argv[i]);chk(s.get()==crossdata::version&&s.get()==lo);
        U end=s.get(),labels=s.get();
        chk(lo<end&&end<=limit&&s.get()==0);
        U n=s.get(),p=0;chk(n<=labels&&n<(U(1)<<23));
        for(U k=0;k<n;k++){
            U delta=s.get();chk(delta<(U(1)<<42));
            p=(((p>>2)+delta)<<2)+3;
            U c=2*s.get()+1,a=2*s.get()+1,b=2*s.get()+1,M=p>>1;
            chk(p>border(lo)&&p<=border(end)&&p>last&&p<(U(1)<<43));
            last=p;
            chk(M%c==0&&a<=M&&b<=M&&B(a)*b<=M&&gcd(a,b)==1);
            U d=M/c,r=a*b;
            chk(d>1&&d%r==0);
            all.emplace_back(d,c*(d+1)+r);
            if(limit==16&&p<(1ull<<24))sample.push_back(all.back());
        }
        chk(s.i==s.b.size());
        cout<<"part "<<lo<<" "<<end<<" "<<labels<<" "<<n<<"\n";
        lo=end;
    }
    chk(lo==limit&&all.size()==total);
    sort(all.begin(),all.end());evaluate(all,pairs);
    pairs.close();chk(pairs.good());
    if(!sample.empty()) {
        cout<<"test24"<<endl;
        sort(sample.begin(),sample.end());ostringstream dup;evaluate(sample,dup);
    }
    rusage m{};getrusage(RUSAGE_SELF,&m);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<m.ru_maxrss<<endl;
}
