// Here: bash code/corridor.sh 24 31 3 7 10 39
// Inert 2CD+1 > 2^38, either C<2^b or p<=2^J. All tests are integer.
#include <algorithm>
#include <cstdint>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using U=unsigned long;
using Z=mpz_class;
void ensure(bool b){if(!b)throw logic_error("support invariant");}
Z modpow(U a,const Z&d,const Z&p){
    Z w=a;
    mpz_powm(w.get_mpz_t(),w.get_mpz_t(),d.get_mpz_t(),p.get_mpz_t());
    return w;
}
U power(U x,U e,U m){
    U y=1;
    while(e){if(e&1)y=y*x%m;x=x*x%m;e>>=1;}
    return y;
}
vector<U> primes,sieve;
U lq,hq;
Z low,high;
vector<Z> ord;
void orders(const Z&d,size_t start){
    if(low<=d&&primes[start]>=lq){
        ensure(ord.size()<500000);
        ord.push_back(d);
    }
    for(size_t i=start;i<primes.size();i++){
        Z t=d*primes[i];if(t>=high)break;
        orders(t,i);
    }
}
Z ordp(U a,Z e,const Z&p,const vector<U>&ps){
    for(U l:ps)while(e%l==0&&modpow(a,e/l,p)==1)e/=l;
    return e;
}
bool checkp(const Z&d,const Z&p,const vector<U>&ps){
    Z a=modpow(3,d,p);
    if(a!=1&&a!=p-1)return false;
    Z b=modpow(5,d,p);
    if(b!=1&&b!=p-1)return false;
    for(U l:ps){
        Z x=modpow(9,d/l,p)-1,y=modpow(25,d/l,p)-1;
        if(gcd(p,gcd(x,y))!=1)return false;
    }
    // Every prime factor is now 1 mod 2d. Test that progression to sqrt(p).
    for(Z w=2*d+1;w*w<=p;w+=2*d)if(p%w==0)return false;
    return true;
}
int main(int argc,char**argv){
    ensure(argc==7);int f=stoi(argv[1]),g=stoi(argv[2]),b=stoi(argv[5]),J=stoi(argv[6]);
    lq=stoul(argv[3]);hq=stoul(argv[4]);
    ensure(f>=20&&f<g&&g<=160&&lq>=3&&lq<=hq&&hq<=97);
    ensure(b>=0&&b<=20&&J>=38&&J<=54&&J<=f+30);
    low=Z(1)<<f;high=Z(1)<<g;
    for(U t=3;t<=8191;t+=2){
        bool ok=true;
        for(U u=3;u*u<=t;u+=2)if(t%u==0){ok=false;break;}
        if(ok){
            if(t<=hq)primes.push_back(t);
            sieve.push_back(t);
        }
    }
    orders(1,0);
    sort(ord.begin(),ord.end());
    ensure(ord.size()&&adjacent_find(ord.begin(),ord.end())==ord.end());
    U done=0,skipped=0,cnt=0,probes=0,hits=0,peak=0;
    const U needle=122037454035ul; // 35*3^20
    const U cap=1ul<<20;
    cerr<<"orders "<<ord.size()<<endl;
    vector<unsigned char> mark;
    vector<U> ps;
    cout<<"D,C,p,h,g\n";
    for(const Z&d:ord){
        ++done;
        Z a=((Z(1)<<37)+d-1)/d,m=((Z(1)<<(J-1))-1)/d;
        U bot=a.get_ui()|1,hi=max((1ul<<b)-1,m.get_ui());
        if(d<(Z(1)<<96)&&d%needle==0&&hi<cap){
            Z w=d;
            for(U t:{3,5,7})while(w%t==0)w/=t;
            if(w==1){skipped++;continue;}
        }
        if(bot>hi)continue;
        U n=(hi-bot+2)/2;
        ensure(n>0&&n<=(1ul<<28)&&bot+2*(n-1)<=hi&&bot+2*n>hi);
        peak=max(peak,n);cnt+=n;mark.assign(n,0);ps.clear();
        for(U t:sieve){
            U v=mpz_fdiv_ui(d.get_mpz_t(),t);
            if(!v){ensure(t<=hq);ps.push_back(t);continue;}
            if(n<512&&t>127)break;
            U u=(t-(2*(bot%t)*v+1)%t)*power((4*v)%t,t-2,t)%t;
            ensure(((4*u+2*(bot%t))*v+1)%t==0);
            for(U j=u;j<n;j+=t)mark[j]=1;
        }
        ensure(ps.size()&&ps.back()>=lq&&ps.back()<=hq);
        for(U i=0;i<n;i++)if(!mark[i]){
            U c=bot+2*i;Z p=d*(2*c)+1;
            probes++;
            if(!checkp(d,p,ps))continue;
            Z h=ordp(9,d,p,ps),y=ordp(25,d,p,ps);
            ensure(lcm(h,y)==d);
            cout<<d<<","<<c<<","<<p<<","<<h<<","<<y<<"\n";
            hits++;
        }
        if(done%500==0||n>=(1ul<<23)){
            cerr<<done<<" D "<<d<<" candidates "<<cnt<<" probes "<<probes
                <<" hits "<<hits<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"done "<<done<<" needle "<<skipped<<" total "<<cnt<<" probes "<<probes
        <<" hits "<<hits<<" peak block "<<peak<<" CPU "<<double(clock())/CLOCKS_PER_SEC
        <<" peak KiB "<<ru.ru_maxrss<<endl;
}
