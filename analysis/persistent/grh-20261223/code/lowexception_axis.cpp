// Replay from the experiment directory: bash code/lowexception_axis.sh 255 1 256
// A local test for both orders smooth on the same fixed set of primes.
#include <algorithm>
#include <chrono>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using Z=mpz_class;
using I=unsigned long;
using Clk=chrono::steady_clock;
static_assert(sizeof(I)>=8);
static void check(bool cond){if(!cond)throw logic_error("axis check");}
static Z monomial(I x,I u,int s){Z z;mpz_ui_pow_ui(z.get_mpz_t(),x,u);return z-s;}
static Z primitive(I x,I u,int s,const vector<I>& factors){
    vector<pair<I,int>> d{{u,1}};
    for(auto t:factors){
        auto n=d.size();
        for(size_t i=0;i<n;i++){auto [k,a]=d[i];d.emplace_back(k/t,-a);}
    }
    Z a=1,b=1;
    for(auto [k,j]:d) (j==1?a:b)*=monomial(x,k,s);
    check(a>0&&b>0&&a%b==0);
    return a/b;
}
int main(int argc,char **argv){
    check(argc==4);
    I k=stoul(argv[1]),lo=stoul(argv[2]),hi=stoul(argv[3]);
    check(k>=10&&k<=255&&lo%2&&lo<hi&&hi<=131072&&hi-lo<=16384);
    vector<I> primes;
    Z top=Z(1)<<k,L=1;
    for(I t=3;t<=241;t+=2){
        bool ok=true;for(I a=3;a*a<=t;a+=2)if(t%a==0)ok=false;
        if(!ok)continue;
        primes.push_back(t);
        Z w=1;
        while(w*t<top)w*=t;
        L*=w;
    }
    auto start=Clk::now();
    I count=0,rows=0,run=0,nz=0,wider=0,wm=0,mm=0,bits=0;
    cout<<"range "<<k<<" "<<lo<<" "<<hi<<" Lbits "<<mpz_sizeinbase(L.get_mpz_t(),2)<<"\n";
    for(I u=lo;u<hi;u+=2){
        I z=u;vector<I> factors;
        for(I t:primes)if(z%t==0){factors.push_back(t);do{z/=t;}while(z%t==0);}
        if(z>1)continue;
        count++;
        for(I x:{3ul,5ul})for(int s:{-1,1}){
            if((x==3&&u%3==0&&s==1)||(x==5&&u%5==0&&s==-1))continue;
            rows++;
            Z m=primitive(x,u,s,factors);
            I h=mpz_sizeinbase(m.get_mpz_t(),2);bits+=h;mm=max(mm,h);
            if(h<=41)continue;
            run++;
            Z b=x==3?25:9;
            mpz_powm(b.get_mpz_t(),b.get_mpz_t(),L.get_mpz_t(),m.get_mpz_t());
            Z w=gcd(m,b-1);
            I j=mpz_sizeinbase(w.get_mpz_t(),2);
            wm=max(wm,j);
            if(w>1)nz++;
            if(j>41){
                wider++;check(j<=8192);
                cout<<"pass "<<u<<" "<<x<<" "<<s<<" "<<w<<"\n";
            }
        }
    }
    cout<<"end "<<count<<" "<<rows<<" "<<run<<" "<<nz<<" "<<wider<<" "<<wm<<" "<<mm<<" "<<bits<<"\n";
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<k<<" "<<lo<<" "<<hi<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(Clk::now()-start).count()<<" RSS "<<r.ru_maxrss<<"\n";
}
