// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/split21.cpp -lgmpxx -lgmp -o .work/split && .work/split check 15
// Signed h=3^k split and the signed lower h. Independent integer tasks: .work/split {-1|0|1} k
#include <gmpxx.h>
#include <chrono>
#include <iostream>
#include <cstdlib>
#include <cstring>
#include <stdexcept>
#include <sys/resource.h>
using namespace std;
using Z=mpz_class;
using Clock=chrono::steady_clock;

static size_t current=0,peak=0,maximum=0;
void allocated(size_t n){
    current+=n;
    if(current>peak)peak=current;
    if(current>maximum)maximum=current;
}
void* newblock(size_t n){
    allocated(n);
    if(auto p=malloc(n))return p;
    abort();
}
void* changeblock(void*p,size_t m,size_t n){
    current-=m;
    allocated(n);
    if(auto q=realloc(p,n))return q;
    abort();
}
void release(void*p,size_t n){current-=n;free(p);}
void require(bool v){if(!v)throw logic_error("certificate failure");}
static Clock::time_point beginStage;
static size_t bytesM=0;
static bool quiet=false;
void record(const char* msg){
    if(quiet)return;
    auto now=Clock::now();
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<msg<<" time "<<chrono::duration<double>(now-beginStage).count()<<" peak "<<peak
        <<" ratio "<<(double)peak/bytesM<<" end "<<(double)current/bytesM<<" rssKiB "<<ru.ru_maxrss<<"\n";
    beginStage=now;
    peak=current;
}
Z power(unsigned long a,unsigned long n){
    Z z;
    mpz_ui_pow_ui(z.get_mpz_t(),a,n);
    return z;
}
Z tower_modulus(int s,unsigned long n){
    Z M=power(3,n);
    M+=1;
    if(s>0)M+=power(3,(n+1)/2);
    if(s<0)M-=power(3,(n+1)/2);
    return M;
}
// Replace just the most significant n+w limbs by that prefix mod M.
// No read from H via the mpz interface while its writable limbs are active.
void blocked(Z& H,const Z& M,unsigned long divs=5){
    require(H>=0&&M>0&&divs>0);
    const size_t n=mpz_size(M.get_mpz_t()),w=(n+divs-1)/divs;
    size_t len=mpz_size(H.get_mpz_t());
    if(len<n)return;
    Z rem;
    auto buf=mpz_limbs_modify(H.get_mpz_t(),len);
    while(len>=n){
        size_t k=len>n+w?len-(n+w):0;
        mpz_t prefix;
        mpz_roinit_n(prefix,buf+k,len-k);
        mpz_mod(rem.get_mpz_t(),prefix,M.get_mpz_t());
        size_t used=mpz_size(rem.get_mpz_t());
        require(used<=n);
        if(used)memcpy(buf+k,mpz_limbs_read(rem.get_mpz_t()),used*sizeof(*buf));
        len=k+used;
        while(len&&!buf[len-1])--len;
        if(!k)break;
    }
    mpz_limbs_finish(H.get_mpz_t(),len);
    require(H>=0&&H<M);
}
void blocked_test() {
    gmp_randclass gen(gmp_randinit_mt);
    gen.seed(21337);
    unsigned long cases=0;
    for(unsigned long b:{1ul,7ul,63ul,64ul,65ul,191ul,192ul,193ul,500ul,8195ul,20000ul})
    for(int j=0;j<5;++j){
        Z M=gen.get_z_bits(b);M+=1;
        Z x=gen.get_z_bits((j+1)*b+201);
        Z v=M<<((b/64+3)*GMP_NUMB_BITS);
        for(Z H:{Z(0),Z(1),Z(M-1),M,Z(M+1),x,v,Z(v+1),Z(v-1),Z(v*x),Z(v+M*M)}){
            Z expected=H%M;
            for(unsigned long d:{1ul,2ul,4ul,5ul,7ul,32ul}){
                Z y=H;blocked(y,M,d);require(y==expected);cases++;
            }
        }
    }
    cerr<<"checked "<<cases<<" exact reductions\n";
}
unsigned long residue(const Z& x){return mpz_fdiv_ui(x.get_mpz_t(),1000000007);}
void check(int k,int s,bool fast) {
    unsigned long n=1;
    for(int j=1;j<k;j++)n*=3;
    auto initial=Clock::now();beginStage=initial;
    Z M=tower_modulus(s,n);
    bytesM=mpz_size(M.get_mpz_t())*sizeof(mp_limb_t);
    auto bits=mpz_sizeinbase(M.get_mpz_t(),2);
    auto m=residue(M);
    record("modulus");
    Z R;
    {
        Z V;
        {
            Z Y=power(5,n);
            record("power");
            blocked(Y,M);
            V=Y;
            record("reduce5");
        }
        {
            Z H=V*V;
            record("square");
            blocked(H,M);
            V=H;
            record("reduce25");
        }
        {
            Z H=V*V;
            if(!s){H+=V;H+=1;}
            record("poly");
            blocked(H,M);
            R=H;
            record("reducePoly");
        }
        if(s){
            // The second copy of the modulus costs less than one full
            // multiplication. Release M during the largest FFT product.
            Z().swap(M);
            Z H=R*V;
            Z().swap(V);
            if(H==0)H=tower_modulus(s,n);
            H-=1;
            record("mul");
            M=tower_modulus(s,n);
            require(m==residue(M)&&mpz_sizeinbase(M.get_mpz_t(),2)==bits);
            record("rebuild");
            blocked(H,M);
            R=H;
            record("reduceProd");
        }
    }
    Z C=gcd(M,R);
    record("gcd");
    require(C>0&&mpz_sizeinbase(C.get_mpz_t(),2)<=100000);
    Z e=1;
    if(s){
        Z w(25);
        mpz_powm_ui(w.get_mpz_t(),w.get_mpz_t(),n,C.get_mpz_t());
        e=gcd(C,w*w+w+1);
    }
    if(!fast){
        Z X=power(3,n),V=power(25,n);
        Z F=V*V+V+1;
        if(s)F*=V-1;
        require(F%M==R&&gcd(F,M)==C);
        if(s)require(e==gcd(M,V*V+V+1));
        require(tower_modulus(1,n)*tower_modulus(-1,n)==X*X-X+1);
        require(tower_modulus(0,n)==X+1);
    }
    cout<<k<<","<<s<<","<<bits<<","<<C<<","<<e<<","<<m<<","<<residue(R)<<endl;
    if(!quiet){
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<"total "<<chrono::duration<double>(Clock::now()-initial).count()
            <<" max "<<maximum<<" ratio "<<(double)maximum/bytesM<<" rssKiB "<<ru.ru_maxrss<<"\n";
    }
}
#ifndef SPLIT_AS_LIBRARY
int main(int argc,char**argv){
    if(argc!=3)throw invalid_argument("sign k");
    quiet=string(argv[1])=="check";
    int k=stoi(argv[2]);
    require(k>=1&&k<=(quiet?16:21));
    const unsigned long cap=k>=20?7860:2600;
    rlimit lim{cap<<20,cap<<20};
    require(!setrlimit(RLIMIT_AS,&lim));
    mp_set_memory_functions(newblock,changeblock,release);
    cout<<"k,sign,bits,C,e,Mmod,Rmod\n";
    if(quiet){
        blocked_test();
        for(int j=1;j<=k;j++)for(int s=-1;s<=1;s++)check(j,s,false);
    }else{
        int s=stoi(argv[1]);
        require(s>=-1&&s<=1);
        check(k,s,true);
    }
}
#endif
