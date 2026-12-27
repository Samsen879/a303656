// From here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/native_interval.cpp -lgmpxx -lgmp -o .work/native_interval && .work/native_interval 200003 300001 > .work/native300.csv
#include <gmpxx.h>
#include <chrono>
#include <iostream>
#include <stdexcept>
#include <sys/resource.h>
using namespace std;
using Z=mpz_class;
void require(bool b){if(!b)throw runtime_error("interval invariant");}
Z reduce(const Z &m,unsigned long a,unsigned long d){
    Z z=a;
    mpz_powm_ui(z.get_mpz_t(),z.get_mpz_t(),d,m.get_mpz_t());
    return z-1;
}
int main(int argc,char**argv){
    require(argc==3);
    unsigned long lo=stoul(argv[1]),hi=stoul(argv[2]),Y=10000000;
    require(lo>1&&lo%2&&hi>=lo&&hi%2&&hi<=1000000);
    rlimit lim{96ul<<20,96ul<<20};require(!setrlimit(RLIMIT_AS,&lim));
    Z a,b,u,v,j;
    mpz_ui_pow_ui(a.get_mpz_t(),9,lo);
    mpz_ui_pow_ui(b.get_mpz_t(),25,lo);
    const auto start=chrono::steady_clock::now();
    auto seconds=[&]{return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    cout<<"D,native_above_10000000\n";
    for(unsigned long d=lo;d<=hi;d+=2){
        if(d>lo){a*=81;b*=625;}
        j=gcd(u=a-1,v=b-1);
        require(j%8==0);
        j/=8;
        auto remove=[&](unsigned long t){
            if(j==1)return;
            const Z c=gcd(gcd(reduce(j,9,t),reduce(j,25,t)),j);
            if(c==1)return;
            Z old=c;
            do{j/=old;old=gcd(j,c);}while(old>1);
        };
        unsigned long s=d;
        for(unsigned long l=3;l<=s/l&&j>1;l+=2)if(s%l==0){
            remove(d/l);do{s/=l;}while(s%l==0);
        }
        if(s>1)remove(d/s);
        require((j-1)%(2*d)==0);
        for(unsigned long t=1+2*d;t<=Y&&j>1;t+=2*d)
            while(mpz_divisible_ui_p(j.get_mpz_t(),t))j/=t;
        if(j>1){
            require(j>Y&&(j-1)%(2*d)==0&&mpz_sizeinbase(j.get_mpz_t(),2)<=4000);
            cout<<d<<","<<j<<endl;
        }
        if((d-lo+2)%4000==0)cerr<<d<<" "<<seconds()<<"\n";
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"done "<<lo<<" "<<hi<<" "<<seconds()<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
