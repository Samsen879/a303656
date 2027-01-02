// Here: bash code/hgfloor.sh 17 1 362 0
// Finite check for the low end of (1595). All gcds are of explicit integer powers.
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <ctime>
#include <gmpxx.h>
#include <numeric>
#include <stdexcept>
#include <vector>
#include <sys/resource.h>
using namespace std;
using Z=mpz_class;
using I=unsigned long;
using Clock=chrono::steady_clock;
static void check(bool b){if(!b)throw logic_error("hg consistency");}
Z power(I b,I u){
    Z z;
    mpz_ui_pow_ui(z.get_mpz_t(),b,u);return z;
}
Z part(I x,I h,int sign){
    // Keep the component on which ord(x^2)=h and x^h=sign.
    vector<pair<I,int>> ds{{h,1}};
    for(I k=3,t=h;k<=t;k+=2){
        if(t%k)continue;
        size_t n=ds.size();
        for(size_t i=0;i<n;i++){
            auto [d,s]=ds[i];ds.emplace_back(d/k,-s);
        }
        do{t/=k;}while(t%k==0);
    }
    Z a=1,b=1;
    for(auto [d,s]:ds){
        if(s==1)a*=power(x,d)-sign;
        else b*=power(x,d)-sign;
    }
    check(a>0&&b>0&&a%b==0);
    return a/b;
}
Z scan(const Z& m,I b,I lo,I hi,bool verify){
    check(lo<=hi&&lo%2==1&&hi%2==1&&m>=1);
    if(m==1)return 1;
    Z y=b,z=1,t;
    mpz_powm_ui(y.get_mpz_t(),y.get_mpz_t(),lo,m.get_mpz_t());
    const I step=b*b;
    for(I g=lo;g<=hi;g+=2){
        // z <- z*(b^g-1), y <- b^(g+2), both modulo m.
        t=z*y-z;
        mpz_mod(z.get_mpz_t(),t.get_mpz_t(),m.get_mpz_t());
        t=y*step;
        mpz_mod(y.get_mpz_t(),t.get_mpz_t(),m.get_mpz_t());
        if(z==0)break;
    }
    if(verify){
        Z r=1;
        for(I u=hi;u>=lo;u-=2){
            r=(r*(power(b,u)-1))%m;
            if(u==lo)break;
        }
        check(z==r);
    }
    Z out=gcd(z,m);
    return out;
}
int main(int argc,char**argv){
    check(argc==5);
    I k=stoul(argv[1]),first=stoul(argv[2]),stop=stoul(argv[3]),J=stoul(argv[4]);
    check(k>=10&&k<=35&&first%2==1&&first<stop&&stop<=1+(1ul<<((k+1)/2)));
    check(J<=226);
    I B=1ul<<k;
    bool verify=J==0;
    check(!verify||k<=17);
    Z level=power(2,J);
    I rows=0,used=0,large=0,peak=0,steps=0;
    auto start=Clock::now();
    printf("range,%lu,%lu,%lu,%lu\n",k,first,stop,J);
    // u is the smaller order, break ties in favor of 9. Its companion v is odd.
    for(I u=first;u<stop&&u*u<B;u+=2)for(I x:{3ul,5ul}){
        I b=x==3?25:9;
        I top=(B-1)/u;if(top%2==0)top--;
        I low=u+(x==3?0:2);if(top<low)continue;
        // An odd multiple of any v<=top lies above top/3.
        I lo=top/3+1;lo+=1-lo%2;lo=max(low,lo);
        check(lo<=top&&lo%2==1&&lo*3>top);
        for(int sign:{-1,1}){
            if((u%3==0&&x==3&&sign==1)||(u%5==0&&x==5&&sign==-1))continue;
            Z m=part(x,u,sign);
            rows++;
            if(m<=level)continue;
            ++used;steps+=(top-lo)/2+1;
            Z z=scan(m,b,lo,top,verify&&top<=1500);
            I bits=mpz_sizeinbase(z.get_mpz_t(),2);
            peak=max(peak,bits);
            if(z>1){
                check(bits<=8192);
                printf("hit,%lu,%lu,%d,%s\n",u,x,sign,z.get_str().c_str());
            }
            large+=z>level;
        }
        if(x==5&&(u-first)%128==0){
            fflush(stdout);
            fprintf(stderr,"u %lu used %lu steps %lu CPU %.3f\n",u,used,steps,clock()/double(CLOCKS_PER_SEC));
        }
    }
    printf("totals,%lu,%lu,%lu,%lu,%lu\n",rows,used,steps,peak,large);
    rusage r{};getrusage(RUSAGE_SELF,&r);
    fprintf(stderr,"CPU %.3f wall %.3f RSS %ld\n",clock()/double(CLOCKS_PER_SEC),
            chrono::duration<double>(Clock::now()-start).count(),r.ru_maxrss);
}
