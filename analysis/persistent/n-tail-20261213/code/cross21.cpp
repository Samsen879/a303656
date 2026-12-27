// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/cross21.cpp -lgmpxx -lgmp -o .work/cross21 && timeout 240 .work/cross21 check 14
#define SPLIT_AS_LIBRARY
#include "split21.cpp"
Z single(int k,int part) {
    auto start=Clock::now();
    beginStage=start;
    unsigned long m=1;
    for(int i=2;i<k;i++)m*=3;
    Z N;
    {
        Z u=power(3,m);
        if(part==0) N=u-1;
        else N=u*u+u+1;
    }
    bytesM=mpz_size(N.get_mpz_t())*sizeof(mp_limb_t);
    auto len=mpz_sizeinbase(N.get_mpz_t(),2),n0=residue(N);
    record("modulus");
    Z r;
    {
        Z v;
        {
            Z w=power(5,m);
            blocked(w,N);
            v=w;
        }
        record("base");
        Z t;
        {
            Z z=v*v;
            Z().swap(v);
            blocked(z,N);
            t=z;
        }
        record("square");
        Z y;
        {
            Z z=t*t;
            blocked(z,N);
            y=z;
        }
        record("quartic");
        {
            Z z=y*t;
            Z().swap(y);
            Z().swap(t);
            blocked(z,N);
            y=z;
        }
        record("sixth");
        Z z=y*y;
        z+=y; z+=1;
        Z().swap(y);
        blocked(z,N);
        r=z;
        record("reduce");
    }
    Z C=gcd(N,r);
    record("gcd");
    require(C>0&&mpz_sizeinbase(C.get_mpz_t(),2)<=100000);
    if(quiet){Z v=power(25,3*m),f=v*v+v+1;require(f%N==r&&gcd(N,f)==C);}
    cout<<k<<","<<part<<","<<len<<","<<C<<","<<n0<<","<<residue(r)<<endl;
    if(!quiet){
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<"total "<<chrono::duration<double>(Clock::now()-start).count()
            <<" max "<<maximum<<" rssKiB "<<ru.ru_maxrss<<"\n";
    }
    return C;
}
int main(int argc,char** argv){
    if(argc!=3)throw invalid_argument("part k");
    quiet=string(argv[1])=="check";
    int part=quiet?0:stoi(argv[1]);
    int k=stoi(argv[2]);
    require((part==0||part==1)&&2<=k&&k<=(quiet?15:21));
    const unsigned long cap=k<=16?384:(part==0?3000:5740);
    rlimit lim{cap<<20,cap<<20};
    require(!setrlimit(RLIMIT_AS,&lim));
    mp_set_memory_functions(newblock,changeblock,release);
    cout<<"k,part,bits,C,Nmod,Rmod\n";
    if(!quiet)single(k,part);
    else for(int i=2;i<=k;i++) {
        Z c0=single(i,0),c1=single(i,1);
        unsigned long n=1;
        for(int j=1;j<i;j++)n*=3;
        Z A=power(3,n)-1,v=power(25,n);
        require(gcd(c0,c1)==1);
        require(c0*c1==gcd(A,v*v+v+1));
    }
}
