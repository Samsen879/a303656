// Here: bash code/needle.sh 0 64 12
// Candidate family for (226). Every successful label includes a primality proof.
#include <algorithm>
#include <array>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using U=unsigned long;
using Z=mpz_class;
constexpr U ps[]={3,5,7};
void check(bool b){if(!b)throw logic_error("single-coordinate check");}
Z power(U a,Z const& b,Z const& p){
    Z x=a;
    mpz_powm(x.get_mpz_t(),x.get_mpz_t(),b.get_mpz_t(),p.get_mpz_t());
    return x;
}
Z order(U a,Z e,Z const& p){
    for(U l:ps)while(e%l==0&&power(a,e/l,p)==1)e/=l;
    return e;
}
U expmod(U a,U e,U p){
    U x=1;
    while(e){if(e&1)x=x*a%p;a=a*a%p;e/=2;}
    return x;
}
int main(int argc,char**argv){
    check(argc==4);int a0=stoi(argv[1]),a1=stoi(argv[2]),b=stoi(argv[3]);
    check(a0>=0&&a0<a1&&a1<=400&&1<=b&&b<=25);
    U J=1ul<<(b-1);
    vector<U> sieve;
    for(U p=11;p<=8191;p+=2){
        bool prime=true;
        for(U l=3;l*l<=p;l+=2)if(p%l==0){prime=false;break;}
        if(prime)sieve.push_back(p);
    }
    Z low=Z(1)<<a0,upper=Z(1)<<a1,base=35;
    for(int i=0;i<20;i++)base*=3;
    vector<Z> ds;
    for(Z x=base;x<upper;x*=3)
      for(Z y=x;y<upper;y*=5)
        for(Z d=y;d<upper;d*=7)if(d>=low)ds.push_back(d);
    sort(ds.begin(),ds.end());
    check(!ds.empty()&&adjacent_find(ds.begin(),ds.end())==ds.end());
    cerr<<"D "<<ds.size()<<" candidates "<<ds.size()*J<<endl;
    cout<<"D,C,p,h,g\n";
    U probes=0,good=0,trial=0;
    vector<unsigned char> mark(J);
    for(const Z& d:ds){
        check(d>4*J);
        fill(mark.begin(),mark.end(),0);
        for(U p:sieve){
            U v=mpz_fdiv_ui(d.get_mpz_t(),p);
            U rem=(p-(2*v+1)%p)*expmod((4*v)%p,p-2,p)%p;
            check(((4*rem+2)*v+1)%p==0);
            for(U j=rem;j<J;j+=p)mark[j]=1;
        }
        for(U j=0;j<J;j++)if(!mark[j]){
            probes++;U C=2*j+1;
            Z n=d*(2*C)+1;
            if(power(3,d,n)!=n-1||power(5,d,n)!=1)continue;
            trial++;
            bool prime=true;
            for(U l:ps){
                Z a=power(9,d/l,n)-1,b=power(25,d/l,n)-1;
                if(gcd(n,gcd(a,b))!=1){prime=false;break;}
            }
            if(!prime)continue;
            Z h=order(9,d,n),g=order(25,d,n);
            check(lcm(h,g)==d);
            cout<<d<<","<<C<<","<<n<<","<<h<<","<<g<<"\n";good++;
        }
        if(probes%(1ul<<24)<J/4&&J>20000)
            cerr<<"probes "<<probes<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"probes "<<probes<<" simultaneous "<<trial<<" certified "<<good
        <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" peak KiB "<<ru.ru_maxrss<<endl;
}
