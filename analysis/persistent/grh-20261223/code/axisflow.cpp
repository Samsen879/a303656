// Replay here: bash code/axisflow.sh 0 32
// Read all labels, output exactly those with Y^5 > X, X=2^floor(log2 p).
#include "packed.hpp"
#include <gmpxx.h>
#include <zlib.h>
#include <algorithm>
#include <chrono>
#include <ctime>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using U=__uint128_t;
using Z=mpz_class;
Z wide(U x){Z z=Word(x>>64);z<<=64;z+=Word(x);return z;}
Z fifth(const Z&x){return x*x*x*x*x;}
Word threshold[39];
struct Row{
    Word n=0,s=0,ge=0,ext=0,large=0;
    bool add(Entry e, int j){
        ++n;
        Word M=e.p>>1,a=min(e.a,e.b),b=max(e.a,e.b);
        chk(a>=1&&b<=M);
        if(a<=threshold[j])return false;
        ++s;
        Word c=gcd(a,b);
        bool high=c>threshold[j];
        ge+=high;
        U P=U(a)*b;
        chk(P<(U(1)<<46)&&c<(1ull<<23));
        U z=P*P;
        if(!high){
            // X^(3/5) >= threshold[j]^3. Exact GMP in the undecided case.
            if(z<=U(M)*threshold[j]*threshold[j]*threshold[j])return false;
            if(fifth(wide(z))<=(fifth(Z(M))<<(3*j)))return false;
        }
        ++large;
        ext+=(z>U(M)*c*c*c&&a>c);
        return true;
    }
};
int main(int argc,char**argv){
    chk(argc==4);
    int l=stoi(argv[1]),r=stoi(argv[2]);chk(0<=l&&l<r&&r<=256);
    auto start=chrono::steady_clock::now();
    gzFile file=gzopen(argv[3],"wb1");chk(file);
    for(int j=23;j<39;j++){
        Word t=0;
        while(fifth(Z(t+1))<=(Z(1)<<j))++t;
        chk(t<=255);threshold[j]=t;
    }
    Row w[39];Word ctr[packed::count]{};
    for(int i=l;i<r;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                auto e=f.next();ctr[s]++;
                int j=63-__builtin_clzll(e.p);
                chk(j>=23&&j<39);
                if(w[j].add(e,j)){
                    chk(gzprintf(file,"%lu,%lu,%lu,%lu\n",e.p,e.q,e.a,e.b)>0);
                }
            }
        }
        if((i+1)%8==0||i==r-1)cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    chk(gzclose(file)==Z_OK);
    cout<<"counts";for(Word x:ctr)cout<<","<<x;cout<<"\n";
    for(int j=23;j<39;j++){
        auto &z=w[j];if(!z.n)continue;
        cout<<j<<","<<z.n<<","<<threshold[j]<<","<<z.s<<","<<z.ge<<","<<z.ext<<","<<z.large<<"\n";
    }
    struct rusage z{};getrusage(RUSAGE_SELF,&z);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<z.ru_maxrss<<endl;
}
