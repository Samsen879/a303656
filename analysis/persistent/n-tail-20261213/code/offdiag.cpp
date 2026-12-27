// Replay: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/offdiag.cpp -lgmpxx -lgmp -o .work/offdiag && .work/offdiag check 14
// Independent branches: timeout 6950 .work/offdiag {-3|3|-6|6|0} 21
#define SPLIT_AS_LIBRARY
#include "split21.cpp"
#include <algorithm>
constexpr int labels[]={-3,3,-6,6,0};

Z offdiag_modulus(unsigned long m,int label) {
    if(label==0){
        Z Q=power(3,3*m);
        Q-=1;
        return Q;
    }
    Z W=power(5,m);
    if(abs(label)==3){
        W+=label>0?1:-1;
        return W;
    }
    require(abs(label)==6);
    Z Q=W*W;
    if(label>0) Q+=W;
    else Q-=W;
    Q+=1;
    return Q;
}

Z calculate(unsigned long m,int k,int label) {
    auto start=Clock::now();
    beginStage=start;
    Z N=offdiag_modulus(m,label);
    require(N>0);
    bytesM=mpz_size(N.get_mpz_t())*sizeof(mp_limb_t);
    auto len=mpz_sizeinbase(N.get_mpz_t(),2);
    auto n0=residue(N);
    record("modulus");
    Z x;
    {
        Z z=power(label==0?5:3,3*m);
        record("power");
        blocked(z,N);
        x=z;
        record("reduce");
    }
    if(label==0){
        Z z=x*x;
        record("square");
        blocked(z,N);
        x=z;
        record("reduce25");
    }
    Z r;
    {
        Z z=x*x;
        z+=x;
        z+=1;
        record("poly");
        Z().swap(x);
        blocked(z,N);
        r=z;
        record("reducePoly");
    }
    Z C=gcd(N,r);
    record("gcd");
    require(C>0&&mpz_sizeinbase(C.get_mpz_t(),2)<=100000);
    if(quiet){
        Z x0=power(label==0?25:3,3*m),A=x0*x0+x0+1;
        require(A%N==r && gcd(A,N)==C);
        if(label)require((power(25,3*m)-1)%N==0);
    }
    cout<<k<<","<<label<<","<<len<<","<<C<<","<<n0<<","<<residue(r)<<endl;
    if(!quiet){
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<"total "<<chrono::duration<double>(Clock::now()-start).count()
            <<" max "<<maximum<<" ratio "<<(double)maximum/bytesM<<" rssKiB "<<ru.ru_maxrss<<"\n";
    }
    return C;
}
int main(int argc,char**argv) {
    if(argc!=3)throw invalid_argument("branch k");
    quiet=string(argv[1])=="check";
    int label=quiet?0:stoi(argv[1]);
    require(find(begin(labels),end(labels),label)!=end(labels));
    int k=stoi(argv[2]);
    require(k>=2&&k<=(quiet?15:21));
    const unsigned long cap=k>=20?(abs(label)==3?3840:7860):(k==19?1200:320);
    rlimit lim{cap<<20,cap<<20};
    require(!setrlimit(RLIMIT_AS,&lim));
    mp_set_memory_functions(newblock,changeblock,release);
    cout<<"k,label,bits,C,Nmod,Rmod\n";
    unsigned long m=1;
    for(int t=2;t<=k;t++,m*=3) {
        if(quiet){
            Z prod=1;
            for(int j:labels){
                Z c=calculate(m,t,j);
                require(gcd(c,prod)==1);
                prod*=c;
            }
            Z X=power(3,3*m),Y=power(25,3*m);
            Z A=X*X+X+1,F=Y*Y+Y+1;
            require(prod==gcd(A,Y-1)*gcd(X-1,F));
        }
        else if(t==k)calculate(m,k,label);
    }
}
