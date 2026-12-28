// Here: bash code/ordbins.sh 0 32
#include "packed.hpp"
#include <chrono>
#include <ctime>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using Big=__uint128_t;
constexpr int K=39;
struct Counts{
    Word n=0,a=0,b=0,c=0,h=0;
};
Counts cells[K][K][K];
inline int lg(Word x){
    chk(x>0);return 63-__builtin_clzll(x);
}
int main(int argc,char**argv){
    chk(argc==3);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);chk(0<=lo&&lo<hi&&hi<=256);
    auto start=chrono::steady_clock::now();
    Word ctr[packed::count]{};
    for(int i=lo;i<hi;i++){
        Reader F(path(".work/p",i));
        chk(F.head.lo==border(i)&&F.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            F.start(s);
            while(F.left){
                const Entry v=F.next();
                const Word A=v.a,B=v.b,C=gcd(A,B),M=v.p>>1,P=A*B;
                chk(A&&B&&Big(A)*B==P);
                const Word D=M/C,k=(A/C)*(B/C),n=D/k;
                chk(C*D==M && n*k==D && v.p<=1ull<<39);
                int j=lg(v.p),d=lg(D),f=lg(n);
                chk(23<=j && j<K && f<=d && d<j);
                Counts&u=cells[j][d][f];
                ++u.n;++ctr[s];
                bool ca=C>=128 || C*C*C*C*C*C>(1ull<<j);
                bool prod=P>=1000000 || P*P*10000>M;
                if(n<k){++u.c;chk(prod);}
                else if(ca)++u.a;
                else if(prod)++u.b;
                if(ca)++u.h;
            }
        }
        if((i+1)%4==0||i==hi-1)cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"counts";for(auto x:ctr)cout<<","<<x;cout<<"\n";
    for(int j=23;j<K;j++)for(int d=0;d<j;d++)for(int f=0;f<=d;f++){
        auto q=cells[j][d][f];
        if(q.n)cout<<j<<","<<d<<","<<f<<","<<q.n<<","<<q.a<<","<<q.b<<","<<q.c<<","<<q.h<<"\n";
    }
    struct rusage z{};getrusage(RUSAGE_SELF,&z);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<z.ru_maxrss<<endl;
}
