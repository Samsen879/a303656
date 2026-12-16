// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/antichain.cpp -lgmpxx -lgmp -o .work/antichain && timeout 480 .work/antichain 12345 -1 1 10000000
#define SPLIT_AS_LIBRARY
#include "split21.cpp"
#include <numeric>
#include <vector>

using I=unsigned long;
static constexpr I prime1=1000000007,prime2=1000000009;

// The product uses integers 3^i-s or 5^j-t (odd exponents).
// s=1 or t=-1 allows a smaller search for the *inert* part.
vector<I> frontier(I H,int s,int t){
    I avoid=2*(s==1?3:1)*(t==-1?5:1);
    I step=s==-1?3:t==1?5:7;
    vector<I> a;
    for(I i=1;i<=H;i+=2)if(i*step>H&&gcd(avoid,i)==1)a.push_back(i);
    if(H<=6000){
        for(I i=1;i<=H;i+=2)if(gcd(avoid,i)==1){
            bool hit=false;
            for(I j:a)if(j%i==0){hit=true;break;}
            require(hit);
        }
    }
    return a;
}

Z tree(const vector<I>&a,I l,I u,I v,int sign){
    if(l==u)return 1;
    if(l+1==u){
        Z z=power(v,a[l]);
        z-=sign;
        return z;
    }
    I m=(l+u)/2;
    Z A=tree(a,l,m,v,sign),B=tree(a,m,u,v,sign);
    A*=B;
    return A;
}

void saturate(Z&c,I Y){
    if(c==1||Y<2)return;
    Z L;
    mpz_primorial_ui(L.get_mpz_t(),Y);
    Z d=gcd(L,c);L=0;
    while(d!=1){
        mpz_divexact(c.get_mpz_t(),c.get_mpz_t(),d.get_mpz_t());
        // Keep k copies of each removed factor, k doubling at zero cost in c.
        d*=d;
        d=gcd(d,c);
    }
}

void cert(I H,int s,int t,I Y){
    auto initial=Clock::now();beginStage=initial;
    auto a=frontier(H,s,t);
    I checksum=accumulate(a.begin(),a.end(),0ul);
    bytesM=1+checksum/5;
    Z A=tree(a,0,a.size(),3,s);record("A");
    Z B=tree(a,0,a.size(),5,t);record("B");
    auto h=mpz_sizeinbase(A.get_mpz_t(),2),g=mpz_sizeinbase(B.get_mpz_t(),2);
    auto a1=mpz_fdiv_ui(A.get_mpz_t(),prime1),a2=mpz_fdiv_ui(A.get_mpz_t(),prime2);
    auto b1=mpz_fdiv_ui(B.get_mpz_t(),prime1),b2=mpz_fdiv_ui(B.get_mpz_t(),prime2);
    cout<<"H,s,t,Y,count,sum,a_bits,b_bits,a1,a2,b1,b2,c_bits,c1,c2,cofactor\n";
    cerr<<"pre-gcd "<<H<<" "<<s<<" "<<t<<" "<<Y<<" "<<a.size()<<" "<<checksum<<" "
        <<h<<" "<<g<<" "<<a1<<" "<<a2<<" "<<b1<<" "<<b2<<endl;
    if(B>=A){
        if(H<=6000){Z f=B%A;blocked(B,A);require(B==f);}
        else blocked(B,A);
    }
    record("reduce");
    Z C=gcd(A,B);
    record("gcd");
    if(H<=6000){
        Z V=tree(a,0,a.size(),5,t);
        require(C==gcd(A,V));
    }
    require(C>0);
    cout<<H<<","<<s<<","<<t<<","<<Y<<","<<a.size()<<","<<checksum<<","<<h<<","<<g<<","
        <<a1<<","<<a2<<","<<b1<<","<<b2<<","<<mpz_sizeinbase(C.get_mpz_t(),2)<<","
        <<mpz_fdiv_ui(C.get_mpz_t(),prime1)<<","<<mpz_fdiv_ui(C.get_mpz_t(),prime2)<<",";
    saturate(C,Y);
    require(mpz_sizeinbase(C.get_mpz_t(),2)<4000000);
    cout<<C<<endl;
    record("strip");
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"total "<<chrono::duration<double>(Clock::now()-initial).count()
        <<" max "<<maximum<<" ratio "<<(double)maximum/bytesM<<" rssKiB "<<ru.ru_maxrss<<"\n";
}

int main(int argc,char**argv){
    if(argc!=5)throw invalid_argument("H s t Y");
    I H=stoul(argv[1]),Y=stoul(argv[4]);
    int s=stoi(argv[2]),t=stoi(argv[3]);
    require(H>=7&&H<=115001&&(s==1||s==-1)&&(t==1||t==-1)&&Y<=10000000&&Y>=2);
    const unsigned long cap=H<=20000?640:7780;
    rlimit lim{cap<<20,cap<<20};require(!setrlimit(RLIMIT_AS,&lim));
    mp_set_memory_functions(newblock,changeblock,release);
    cert(H,s,t,Y);
}
