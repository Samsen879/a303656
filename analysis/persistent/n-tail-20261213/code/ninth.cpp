// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/ninth.cpp -lgmpxx -lgmp -o .work/ninth && .work/ninth check 14
// Independent gcds for the split, equal-order part: .work/ninth label k
#define SPLIT_AS_LIBRARY
#include "split21.cpp"
#include <algorithm>

static const int branches[]={-1,1,-47,47,-2,2,-8,8,5};

Z directional(int label,unsigned long m) {
    int j=abs(label);
    if(j==8) {
        Z R=power(15,m);
        if(label>0)R-=1;
        else R+=1;
        return R;
    }
    if(j==2) {
        Z R=power(9,m),W=power(5,m);
        if(label>0)R-=W;
        else R+=W;
        return R;
    }
    if(j==1 || label==5) {
        Z R=power(label==5?25:5,m),U=power(3,m);
        if(label>0)R-=U;
        else R+=U;
        return R;
    }
    require(j==47);
    Z W=power(5,m),U=power(3,m);
    Z R=W*W;
    {
        Z T=U*W;
        if(label>0)R+=T;
        else R-=T;
    }
    W=0;
    R+=U*U;
    return R;
}

Z verify_ninth(int k,int label,bool fast) {
    unsigned long m=1;
    for(int i=2;i<k;i++)m*=3;
    auto start=Clock::now();
    beginStage=start;
    Z N=directional(label,m);
    require(N>0);
    bytesM=mpz_size(N.get_mpz_t())*sizeof(mp_limb_t);
    auto len=mpz_sizeinbase(N.get_mpz_t(),2);
    auto n0=residue(N);
    record("modulus");
    Z R;
    {
        Z x=power(3,3*m);
        record("power");
        blocked(x,N);
        R=x;
        record("reduceX");
    }
    {
        Z H=R*R;
        H+=R;
        H+=1;
        record("polynomial");
        Z().swap(R);
        blocked(H,N);
        R=H;
        record("reduceM");
    }
    Z C=gcd(N,R);
    record("gcd");
    require(C>0&&mpz_sizeinbase(C.get_mpz_t(),2)<=100000);
    if(!fast){
        Z X=power(3,3*m);
        Z A=X*X+X+1;
        Z Y=power(25,3*m);
        Z F=Y*Y+Y+1;
        require(A%N==R&&gcd(N,A)==C&&F%C==0);
    }
    cout<<k<<","<<label<<","<<len<<","<<C<<","<<n0<<","<<residue(R)<<endl;
    if(!quiet){
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<"total "<<chrono::duration<double>(Clock::now()-start).count()
            <<" max "<<maximum<<" ratio "<<(double)maximum/bytesM<<" rssKiB "<<ru.ru_maxrss<<"\n";
    }
    return C;
}

int main(int argc,char**argv){
    if(argc!=3)throw invalid_argument("branch k");
    quiet=string(argv[1])=="check";
    int k=stoi(argv[2]);
    require(k>=2&&k<=(quiet?15:21));
    const unsigned long cap=k>=20?7860:(k==19?1200:320);
    rlimit lim{cap<<20,cap<<20};
    require(!setrlimit(RLIMIT_AS,&lim));
    mp_set_memory_functions(newblock,changeblock,release);
    cout<<"k,label,bits,C,Nmod,Rmod\n";
    if(quiet){
        unsigned long n=3;
        for(int t=2;t<=k;t++,n*=3){
            Z product=1;
            for(int a:branches) {
                Z c=verify_ninth(t,a,false);
                require(gcd(product,c)==1);
                product*=c;
            }
            Z x=power(3,n),y=power(25,n);
            Z A=x*x+x+1,B=y*y+y+1;
            require(gcd(A,B)==product);
        }
    }else{
        int a=stoi(argv[1]);
        require(find(begin(branches),end(branches),a)!=end(branches));
        verify_ninth(k,a,true);
    }
}
