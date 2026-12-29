// Here: g++ -O3 -std=c++17 code/ringfind.cpp -lgmpxx -lgmp -o .work/ringfind && timeout 1800 .work/ringfind
#include <gmpxx.h>
#include <iostream>
#include <array>
#include <cmath>
using namespace std;
using N=mpz_class;
const int qv[]={3,5,7,11,13,17,19};
array<int,7> a{};
N filt;
int m,lowBit,highBit;
unsigned long long visited=0,sift=0,pairs=0;
int got=0;
bool full(const N& d,const N& p){
    N e,b,r;
    for (int base:{9,25}){
        b=base;
        mpz_powm(r.get_mpz_t(),b.get_mpz_t(),d.get_mpz_t(),p.get_mpz_t());
        if (r!=1) return false;
        for(int i=0;i<=m;++i) if(a[i]){
            e=d/qv[i];
            mpz_powm(r.get_mpz_t(),b.get_mpz_t(),e.get_mpz_t(),p.get_mpz_t());
            if (gcd(N(r-1),p)!=1)return false;
        }
    }
    return true;
}
void scan(int i,N d){
    if(got||visited>=2500000)return;
    if(i<0){
        if(mpz_sizeinbase(d.get_mpz_t(),2)<=size_t(lowBit))return;
        ++visited;
        N p=2*d+1,t=6*d+1;
        if(gcd(N(p*t),filt)!=1)return;
        ++sift;
        // This is a speed filter only. full is the integer certificate.
        if(!mpz_probab_prime_p(p.get_mpz_t(),1)||!mpz_probab_prime_p(t.get_mpz_t(),1))return;
        ++pairs;
        if(!full(d,p)||!full(3*d,t))return;
        ++got;
        cout<<lowBit<<" "<<highBit<<" "<<qv[m]<<" "<<mpz_sizeinbase(d.get_mpz_t(),2)<<" "<<visited<<" "<<sift;
        for(int u=0;u<=m;u++)cout<<" "<<a[u];
        cout<<endl;
        return;
    }
    int b=0;
    // A positive exponent of 3 ensures that 3d has the same prime support.
    if(i==0){
        int lb=max(1,int((lowBit-int(mpz_sizeinbase(d.get_mpz_t(),2)))/log2(3.0))-2);
        while(b<lb){d*=3;++b;}
    }
    for(;!got&&visited<2500000&&mpz_sizeinbase(d.get_mpz_t(),2)<=size_t(highBit);++b,d*=qv[i]){
        a[i]=b;
        scan(i-1,d);
    }
}
int main(){
    mpz_primorial_ui(filt.get_mpz_t(),541);
    for(int lo:{391,239}){
        lowBit=lo;highBit=lo==391?451:283;
        for(m=2;m<6;++m){
            a.fill(0);a[m]=1;
            visited=sift=pairs=got=0;
            scan(m-1,N(qv[m]));
            cerr<<lo<<" top "<<qv[m]<<" tested "<<visited<<" after small "<<sift<<" probable pairs "<<pairs<<" hits "<<got<<endl;
            if(got)break;
        }
    }
}
