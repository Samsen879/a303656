// Replay from this directory: mkdir -p .work && TMPDIR="$PWD/.work" g++ -O3 -std=c++17 code/tower.cpp -lgmpxx -lgmp -o .work/tower && .work/tower 16
// G_k, Q_k and g_k. The only large gcd is for G_k. Project cyclotomic polynomials onto G_k exactly.
#include <gmpxx.h>
#include <chrono>
#include <iostream>
#include <stdexcept>
#include <sys/resource.h>

using namespace std;
mpz_class power(unsigned long b, unsigned long n) {
    mpz_class a;
    mpz_ui_pow_ui(a.get_mpz_t(),b,n);
    return a;
}
mpz_class projected_phi(unsigned long b, unsigned long n, const mpz_class& m) {
    mpz_class a(b);
    mpz_powm_ui(a.get_mpz_t(),a.get_mpz_t(),n/3,m.get_mpz_t());
    return (a*a+a+1)%m;
}
int main(int argc, char **argv) {
    const int last = argc > 1 ? stoi(argv[1]) : 16;
    const int first = argc > 2 ? stoi(argv[2]) : 1;
    mpz_class old = argc > 3 ? mpz_class(argv[3]) : mpz_class(8);
    if(first<1 || first>last || last>19 || (first!=1 && argc<=3)) throw invalid_argument("1 <= first <= last <= 19; give previous G if first>1");
    rlimit cap = {static_cast<rlim_t>(6900)<<20,static_cast<rlim_t>(6900)<<20};
    if(setrlimit(RLIMIT_AS,&cap)) throw runtime_error("setrlimit");
    cout<<"k,H,G,Q,g,big_bits"<<endl;
    unsigned long n = 1;
    for(int k=1; k<=last; ++k) {
        n*=3;
        if(k<first) continue;
        auto t = chrono::steady_clock::now();
        mpz_class G;
        size_t bits;
        {
            mpz_class a = power(9,n), b = power(25,n);
            a-=1; b-=1;
            bits = mpz_sizeinbase(b.get_mpz_t(),2);
            mpz_gcd(G.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
        }
        if(mpz_sizeinbase(G.get_mpz_t(),2)>1000000 || G%old!=0) throw runtime_error("unexpected G");
        mpz_class Q = G/old;
        mpz_class g = gcd(gcd(projected_phi(9,n,G),projected_phi(25,n,G)),G);
        if(gcd(Q,old)!=1 || Q%g!=0) throw runtime_error("bucket");
        if(k<=13) {
            mpz_class x=power(9,n/3),y=power(25,n/3);
            if(gcd(x*x+x+1,y*y+y+1)!=g) throw runtime_error("phi");
        }
        cout<<k<<","<<n<<","<<G<<","<<Q<<","<<g<<","<<bits<<endl;
        old=G;
        rusage u{};
        getrusage(RUSAGE_SELF,&u);
        cerr<<"k="<<k<<" time="<<chrono::duration<double>(chrono::steady_clock::now()-t).count()
            <<" peak_KiB="<<u.ru_maxrss<<endl;
    }
}
