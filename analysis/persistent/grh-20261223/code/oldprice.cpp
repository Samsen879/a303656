// Here: bash code/oldprice.sh 0 32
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
    return string(s.rbegin(),s.rend());
}
#include "holdcharge.hpp"
#ifdef ROW_SPLIT
#include "splitrows.hpp"
#include "paircash.hpp"
#endif
int main(int argc,char**argv){
    chk(argc==3);
    unsigned lo=stoul(argv[1]),hi=stoul(argv[2]);
    chk(lo<hi&&hi<=256);
    auto start=chrono::steady_clock::now();
    Account b[39]{};
#ifdef ROW_SPLIT
    SplitRows v[39]{};
    PairCash cash[39]{};
#endif
    Word n[39]{};
    int first=39,last=0;
    for(unsigned t=lo;t<hi;t++){
        Reader f(path(".work/p",t));
        chk(f.head.lo==border(t)&&f.head.hi==border(t+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();
                U M=e.p>>1;
                int j=63-__builtin_clzll(e.p);
                chk(j>=23&&j<39);
                ++n[j];
                if(first>j)first=j;
                if(last<j)last=j;
                U C=gcd(e.a,e.b),D=M/C,k=(e.a/C)*(e.b/C),h=D/k;
                U P=e.a*e.b;
                chk(B(e.a)*e.b==P&&h>0&&D==h*k&&M==D*C);
                int logs=126-__builtin_clzll(D)-__builtin_clzll(h);
                bool box=3*logs<5*j,high=P>1000000||P*P*10000>M;
                if(!box&&!high)continue;
                bool ca=C>=128||C*C*C*C*C*C>(1ull<<j);
                bool rare=P>=100000||P*P*P>M;
                bool act=P>=100000||P*P*P>(1ull<<j);
                chk((!rare||box)&&(!ca||act));
                b[j].pay(D,h,e.q,box,rare,act,ca||high);
#ifdef ROW_SPLIT
                if(rare)v[j].pay(e,j);
                if(ca||high)cash[j].pay(j,M,C,D,P,h,ca,high);
#endif
            }
        }
        if(t%8==7)cerr<<t+1<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    for(int j=first;j<=last;j++){
        export_fee(cout,b[j],j);
        cerr<<"j "<<j<<" count "<<n[j]<<endl;
    }
#ifdef ROW_SPLIT
    ofstream rows(".work/rowsold_"+to_string(lo)+"_"+to_string(hi)+".rows");
    for(int j=first;j<=last;j++)v[j].save(rows,j);
    rows.close();chk(rows.good());
    ofstream w(".work/rowsold_"+to_string(lo)+"_"+to_string(hi)+".cash");
    for(int j=first;j<=last;j++)cash[j].save(w,j);
    w.close();chk(w.good());
#endif
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<ru.ru_maxrss<<endl;
}
