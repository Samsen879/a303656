// Here: bash code/complete.sh 300001 524288 3 13
// Exact support test for inert primes with smooth common order. No bound on p.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <gmpxx.h>
#include <stdexcept>
#include <vector>
#include <sys/resource.h>
using namespace std;
using U=unsigned long;
using Z=mpz_class;
void check(bool v){if(!v)throw logic_error("common-order support");}
Z power(U b,U n){
    Z z;mpz_ui_pow_ui(z.get_mpz_t(),b,n);return z;
}
Z root(const Z&mod,U a,U d){
    Z b=a;
    mpz_powm_ui(b.get_mpz_t(),b.get_mpz_t(),d,mod.get_mpz_t());
    b-=1;
    return b;
}
Z panel(U d,const vector<U>&pr){
    Z a,b,r;
    if(d%3==0)a=power(3,d)+1;else a=power(9,d)-1;
    if(d%5==0)b=power(5,d)-1;else b=power(25,d)-1;
    mpz_gcd(r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
    check(mpz_even_p(r.get_mpz_t()));
    r>>=mpz_scan1(r.get_mpz_t(),0);
    for(U l:pr){
        if(r==1||l>d)break;
        if(d%l==0){
            Z x=gcd(r,gcd(root(r,9,d/l),root(r,25,d/l)));
            while(x>1){r/=x;x=gcd(x,r);}
        }
    }
    check((r-1)%(2*d)==0);
    return r;
}
vector<U> pr;
vector<pair<U,U>> orders;
U lo,hi,lq,hq;
void visit(U d,size_t k){
    if(d>lo&&pr[k]>=lq){
        check(orders.size()<500000);
        orders.emplace_back(d,pr[k]);
    }
    for(size_t a=k;a<pr.size()&&pr[a]<=hi/d;a++)visit(d*pr[a],a);
}
int main(int argc,char**argv){
    check(argc==5);
    lo=stoul(argv[1]);hi=stoul(argv[2]);lq=stoul(argv[3]);hq=stoul(argv[4]);
    check(1<=lo&&lo<hi&&hi<=(1ul<<27)&&3<=lq&&lq<=hq&&hq<=2000);
    vector<bool> bad(hq+1);
    for(U i=3;i<=hq;i+=2)if(!bad[i]){
        pr.push_back(i);
        for(U j=i*i;j<=hq;j+=2*i)bad[j]=true;
    }
    visit(1,0);
    sort(orders.begin(),orders.end());
    fprintf(stderr,"common orders %zu\n",orders.size());
    puts("D,top,remainder");
    size_t n=0,z=0;U all=0;
    for(auto [d,q]:orders){
        Z r=panel(d,pr);all+=d;
        check(mpz_sizeinbase(r.get_mpz_t(),2)<8192);
        if(r>1){
            ++z;
            printf("%lu,%lu,%s\n",d,q,r.get_str().c_str());
        }
        ++n;
        if(n%500==0||d>(1ul<<22)){
            fflush(stdout);fprintf(stderr,"n %zu D %lu CPU %.3f\n",n,d,clock()/double(CLOCKS_PER_SEC));
        }
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    fprintf(stderr,"orders %zu sum %lu nonempty %zu CPU %.3f peak KiB %ld\n",
         n,all,z,clock()/double(CLOCKS_PER_SEC),ru.ru_maxrss);
}
