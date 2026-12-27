// From here: mkdir -p .work && TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/native.cpp -lgmpxx -lgmp -o .work/native && .work/native 10001
// Exact, odd D, all p>10^7 with lcm(ord_p 9,ord_p 25)=D. Output primitive products incl. split primes.
#include <gmpxx.h>
#include <chrono>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
int main(int argc, char** argv) {
    const int limit=argc>1?stoi(argv[1]):10001;
    const int start=argc>2?stoi(argv[2]):1;
    const int threshold=10000000;
    if(limit<start || start<1 || !(start%2) || limit>1000000)
        throw invalid_argument("odd starting index, 1<=start<=limit<=10^6");
    rlimit cap={1000ul<<20,1000ul<<20};
    if(setrlimit(RLIMIT_AS,&cap)) throw runtime_error("limit");
    auto t0=chrono::steady_clock::now();
    vector<mpz_class> full(limit+1);
    mpz_class a=9,b=25,t,x;
    // Only full[proper divisor] is needed, hence prefix values below start are still computed.
    cout<<"D,native_above_10000000"<<endl;
    int hit=0;
    for(int n=1;n<=limit;n+=2) {
        if(n>1) { a*=81; b*=625; }
        mpz_gcd(full[n].get_mpz_t(),(x=a-1).get_mpz_t(),(t=b-1).get_mpz_t());
        if(n<start) continue;
        if(full[n]%8!=0) throw runtime_error("2 part");
        x=full[n]/8;
        // Saturate all old factors, independently of extra valuations at n.
        auto strip=[&](const mpz_class& y) {
            while(x>1) {
                mpz_class v=gcd(x,y);
                if(v==1) break;
                x/=v;
            }
        };
        int r=n;
        for(int q=3;q*q<=r;q+=2) if(r%q==0) {
            strip(full[n/q]);
            while(r%q==0) r/=q;
        }
        if(r>1) strip(full[n/r]);
        // Every remaining prime factor is 1 mod 2n. Removing composite trial divisors is harmless.
        for(unsigned long p=2*n+1;x>1 && p<=threshold;p+=2*n) {
            while(mpz_divisible_ui_p(x.get_mpz_t(),p)) x/=p;
        }
        if(x>1) {
            if((x-1)%(2*n)!=0 || mpz_sizeinbase(x.get_mpz_t(),2)>50000) throw runtime_error("unexpected cofactor");
            cout<<n<<","<<x<<endl;
            hit++;
        }
        if(n%10000==1 && n>1) {
            double elapsed=chrono::duration<double>(chrono::steady_clock::now()-t0).count();
            cerr<<"D="<<n<<" time="<<elapsed<<" rows="<<hit<<endl;
        }
    }
    rusage u{}; getrusage(RUSAGE_SELF,&u);
    cerr<<"done through D="<<limit<<" in "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()
        <<"s, peak KiB="<<u.ru_maxrss<<endl;
}
