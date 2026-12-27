// Replay: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/pentagon.cpp -lgmpxx -lgmp -o .work/penta && .work/penta 1 17
// gcd(Phi_{5*3^k}(-3),Phi_{5*3^k}(5)) for 1<=k<=18.
#include <gmpxx.h>
#include <chrono>
#include <iostream>
#include <stdexcept>
#include <sys/resource.h>
using namespace std;
mpz_class phi15(unsigned long base, int sign, unsigned long n) {
    mpz_class x,y;
    mpz_ui_pow_ui(x.get_mpz_t(),base,n);
    if(sign<0)x=-x;
    // (x^10+x^5+1)/(x^2+x+1) = x^8-x^7+x^5-x^4+x^3-x+1
    mpz_class z=x*x;
    {
        mpz_class t=z*x;
        mpz_class u=t*x;
        y=(u-t+1)*u+(t-u)+1-x;
        // y currently x^8-x^7+x^3-x+1
        y+=(x-1)*u;
    }
    if(n<=6561) {
        mpz_class b=z*z*x;
        if(y*(z+x+1)!=b*b+b+1) throw logic_error("cyclotomic");
    }
    return y;
}
int main(int argc,char** argv) {
    if(argc!=3)throw invalid_argument("first last");
    int first=stoi(argv[1]),last=stoi(argv[2]);
    if(first<1 || last<first || last>18)throw invalid_argument("range");
    rlimit cap{4200ul<<20,4200ul<<20};
    if(setrlimit(RLIMIT_AS,&cap))throw runtime_error("memory");
    unsigned long n=1;
    cout<<"k,h,g,gcd,bits3,bits5\n";
    for(int k=1;k<=last;++k,n*=3) if(k>=first) {
        auto start=chrono::steady_clock::now();
        mpz_class a=phi15(3,-1,n),b=phi15(5,1,n);
        mpz_class t=gcd(a,b);
        if(mpz_sizeinbase(t.get_mpz_t(),2)>50000)throw runtime_error("unexpected output");
        cout<<k<<","<<15*n<<","<<15*n<<","<<t<<","<<mpz_sizeinbase(a.get_mpz_t(),2)<<","<<mpz_sizeinbase(b.get_mpz_t(),2)<<endl;
        rusage ru{};
        getrusage(RUSAGE_SELF,&ru);
        cerr<<k<<" "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"s "<<ru.ru_maxrss<<"KiB\n";
    }
}
