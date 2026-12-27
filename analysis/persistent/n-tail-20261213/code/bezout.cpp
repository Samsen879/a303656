// Here: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/bezout.cpp -lgmpxx -lgmp -o .work/bezout && timeout 2600 .work/bezout 5 12
// The other run uses .work/bezout 3 17. Store only small residues of the Bezout coefficients.
#include <gmpxx.h>
#include <chrono>
#include <iostream>
#include <stdexcept>
#include <sys/resource.h>
using namespace std;
using Z=mpz_class;
void check(bool b){if(!b)throw logic_error("certificate check");}
unsigned long bits(const Z& a){return mpz_sizeinbase(a.get_mpz_t(),2);}
Z phi15_of_power(unsigned long u,bool minus,unsigned long n){
    Z x,x5,out,den;
    mpz_ui_pow_ui(x.get_mpz_t(),u,n);
    if(minus)x=-x;
    mpz_pow_ui(x5.get_mpz_t(),x.get_mpz_t(),5);
    den=x*x+x+1;
    out=x5*x5+x5+1;
    Z q;
    mpz_divexact(q.get_mpz_t(),out.get_mpz_t(),den.get_mpz_t());
    check(q>0&&q*den==out);
    return q;
}
int main(int argc,char** argv) {
    if(argc!=3)throw invalid_argument("base count");
    unsigned long t=stoul(argv[1]),last=stoul(argv[2]);
    check((t==3&&last<=17)||(t==5&&last<=12));
    rlimit cap{3700ul<<20,3700ul<<20};
    check(!setrlimit(RLIMIT_AS,&cap));
    cout<<"radix,k,D,gcd,bitsA,bitsB,bitsU,bitsV,Umod,Vmod\n";
    unsigned long n=1;
    for(unsigned long k=1;k<=last;k++,n*=t){
        auto start=chrono::steady_clock::now();
        Z A=phi15_of_power(3,true,n),B=phi15_of_power(5,false,n);
        Z U,V,G;
        mpz_gcdext(G.get_mpz_t(),U.get_mpz_t(),V.get_mpz_t(),A.get_mpz_t(),B.get_mpz_t());
        check(G>0&&bits(G)<=50000&&A%G==0&&B%G==0&&U*A+V*B==G);
        check(2*abs(U)*G<=B&&2*abs(V)*G<=A);
        cout<<t<<","<<k<<","<<15*n<<","<<G<<","<<bits(A)<<","<<bits(B)<<","
            <<bits(U)<<","<<bits(V)<<","<<mpz_fdiv_ui(U.get_mpz_t(),1000000007)
            <<","<<mpz_fdiv_ui(V.get_mpz_t(),1000000007)<<endl;
        rusage ru{};
        getrusage(RUSAGE_SELF,&ru);
        cerr<<t<<" "<<k<<" "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"s "<<ru.ru_maxrss<<"KiB\n";
    }
}
