// From wd3-20261227: mkdir -p .work && TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/cyclo.cpp -lgmpxx -lgmp -o .work/cyclo && timeout 9600 .work/cyclo 1 100000 >.work/cyclo.csv
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <string>
#include <sys/resource.h>
#include <vector>
#include <gmpxx.h>
using namespace std;
using Clock = chrono::steady_clock;

// Factor d.  For odd d, Phi_d(25)=Phi_d(5)*Phi_d(-5) up to sign.
vector<unsigned> squarefree_primes(unsigned d) {
    vector<unsigned> f;
    for (unsigned i=3; i<=d/i; i+=2) {
        if (d%i==0) {
            f.push_back(i);
            do { d/=i; } while(d%i==0);
        }
    }
    if (d>1) f.push_back(d);
    return f;
}

// |Phi_d( sign * base )| with d odd, via Möbius inversion.
mpz_class cyclo(unsigned base, int sign, unsigned d, const vector<unsigned>& f) {
    mpz_class num=1, den=1, z;
    for (unsigned mask=0; mask < (1u<<f.size()); ++mask) {
        unsigned n=d;
        for (unsigned j=mask; j; j&=j-1) n/=f[__builtin_ctz(j)];
        mpz_ui_pow_ui(z.get_mpz_t(), base, n);
        z-=sign;
        if (__builtin_parity(mask)) den*=z;
        else num*=z;
    }
    assert(num>0 && den>0);
    // Exact division is checked by multiply-back on each row.
    mpz_class out;
    mpz_divexact(out.get_mpz_t(), num.get_mpz_t(), den.get_mpz_t());
    assert(out*den==num);
    return out;
}

int main(int argc, char** argv) {
    assert(argc==3);
    rlimit lim{1ull<<30,1ull<<30};
    if(setrlimit(RLIMIT_AS,&lim)) return 2;
    unsigned lo=stoul(argv[1]), hi=stoul(argv[2]);
    assert(1<=lo && lo<=hi && hi<=1000000);
    auto start=Clock::now();
    unsigned seen=0, nonunit=0;
    cout<<"d,gcd9_25,gcd9_minus5\n";
    for (unsigned d=lo|1u; d<=hi; d+=2) {
        auto f=squarefree_primes(d);
        auto a=cyclo(9,1,d,f), b=cyclo(25,1,d,f);
        mpz_class g=gcd(a,b);
        if (g!=1) {
            auto c=cyclo(5,-1,d,f);
            assert(b==c*cyclo(5,1,d,f));
            mpz_class neg=gcd(a,c);
            assert(g%neg==0);
            cout<<d<<","<<g<<","<<neg<<"\n";
            ++nonunit;
        }
        ++seen;
        if (seen%5000==0 || d+2>hi) {
            cout.flush(); assert(cout.good());
            rusage usage{}; getrusage(RUSAGE_SELF,&usage);
            cerr<<"upto "<<d<<" rows "<<seen<<" nonunit "<<nonunit
                <<" seconds "<<chrono::duration<double>(Clock::now()-start).count()
                <<" maxRSS_KiB "<<usage.ru_maxrss<<"\n";
        }
    }
}
