// Replay: mkdir -p .work && TMPDIR="$PWD/.work" g++ -O3 -std=c++17 code/signed_tower.cpp -lgmpxx -lgmp -o .work/sign && .work/sign all 1 14
// Separate gcd oracles for h=3^k with -3 or 3 signed order, and g=3^k with h smaller.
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
mpz_class signed_modulus(int sign, unsigned long n) {
    if(!sign) {
        mpz_class a=power(9,n);
        a-=1;
        return a;
    }
    mpz_class x=power(3,n), m=x*x;
    if(sign<0) m-=x;
    else m+=x;
    m+=1;
    return m;
}
void check(int k, unsigned long n, int sign) {
    auto start=chrono::steady_clock::now();
    mpz_class M=signed_modulus(sign,n), C, e=1;
    auto bits=mpz_sizeinbase(M.get_mpz_t(),2);
    {
        mpz_class v;
        {
            auto z=power(25,n);
            mpz_mod(v.get_mpz_t(),z.get_mpz_t(),M.get_mpz_t());
        }
        mpz_class residue;
        {
            mpz_class square=v*v;
            if(!sign) {
                square+=v;
                square+=1;
            }
            mpz_mod(residue.get_mpz_t(),square.get_mpz_t(),M.get_mpz_t());
        }
        if(sign) {
            mpz_class cube=residue*v;
            cube-=1;
            mpz_mod(residue.get_mpz_t(),cube.get_mpz_t(),M.get_mpz_t());
        }
        mpz_class().swap(v);
        mpz_gcd(C.get_mpz_t(),M.get_mpz_t(),residue.get_mpz_t());
    }
    if(mpz_sizeinbase(C.get_mpz_t(),2)>1000000) throw runtime_error("unexpected C");
    if(sign){
        mpz_class v(25);
        mpz_powm_ui(v.get_mpz_t(),v.get_mpz_t(),n,C.get_mpz_t());
        e=gcd(v*v+v+1,C);
    }
    if(k<=12) {
        mpz_class v=power(25,n), u=v*v+v+1;
        mpz_class f=u;
        if(sign) f*=v-1;
        if(gcd(M,f)!=C || (sign && gcd(M,u)!=e)) throw runtime_error("check");
    }
    cout<<k<<","<<sign<<","<<C<<","<<e<<","<<bits<<endl;
    rusage usage{};
    getrusage(RUSAGE_SELF,&usage);
    cerr<<"k="<<k<<" sign="<<sign<<" s="<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" peak_KiB="<<usage.ru_maxrss<<endl;
}
int main(int argc,char** argv) {
    if(argc!=4) throw invalid_argument("mode [all|minus|plus|low], first, last");
    rlimit cap = {static_cast<rlim_t>(6900)<<20,static_cast<rlim_t>(6900)<<20};
    if(setrlimit(RLIMIT_AS,&cap)) throw runtime_error("setrlimit");
    string mode=argv[1];
    int a=stoi(argv[2]),b=stoi(argv[3]);
    if(a<1 || b<a || b>20 || (b>18 && (a!=b || mode=="all"))) throw invalid_argument("range");
    unsigned long n=1;
    cout<<"k,sign,C,e,bits"<<endl;
    for(int k=1;k<=b;++k,n*=3) if(k>=a) {
        if(mode=="all" || mode=="minus") check(k,n,-1);
        if(mode=="all" || mode=="plus") check(k,n,1);
        if(mode=="all" || mode=="low") check(k,n,0);
    }
}
