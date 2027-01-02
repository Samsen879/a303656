// Replay here: bash code/mainterm.sh, or bash code/calibrated.sh for CALIBRATED.
// Positive operators act backwards on a capped two-axis payoff.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <gmpxx.h>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint64_t;
constexpr U S=U(1)<<42;
void check(bool ok){if(!ok)throw logic_error("mainterm invariant");}
static inline U up(U v,U q){return (v+q-1)/q;}
static inline U bump(U v,U q){
#ifdef CALIBRATED
    return v+up(v,q-1)+up(v,(q-1)*(q*q-q-1));
#else
    return v+up(v,q);
#endif
}
#ifdef BRIDGE_CENTER
constexpr int window=41;
#else
constexpr int window=38;
#endif
static U env(int a,int u){
    // 2^(a/u+1-window), or window/(1+.963*a/u), clipped at 1
    if(a<(window-1)*u){
        mpz_class r,t=mpz_class(1)<<((43-window)*u+a);
        int exact=mpz_root(r.get_mpz_t(),t.get_mpz_t(),u);
        return r.get_ui()+!exact;
    }
    return min(S,up(S*(window*1000*u),1000*u+963*a));
}
int main(int argc,char**argv){
    check(argc==4);
    int Q=atoi(argv[1]),u=atoi(argv[2]),L=atoi(argv[3]);
    check(3<=Q&&Q<=262144&&u==10&&window-1<=L&&L<=160);
    int n=L*u+1;
    vector<U> w(n),a(n*n),x(n*n),z(n*n);
    vector<bool> comp(Q+1);
    for(int i=0;i<n;i++)w[i]=env(n-1-i,u);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        __uint128_t v=__uint128_t(w[i])*w[j];
        a[i*n+j]=(v+S-1)/S;
    }
    puts("q,upper");
    mpz_class P;int cnt=0;
    for(int q=3;q<=Q;q+=2)if(!comp[q]){
        if(q<=Q/q)for(int k=q*q;k<=Q;k+=2*q)comp[k]=true;
        ++cnt;
        mpz_ui_pow_ui(P.get_mpz_t(),q,u);
        int b=mpz_sizeinbase(P.get_mpz_t(),2);
        for(int i=0;i<n;i++){
            U *row=&x[n*i];const U*src=&a[n*i];
            row[0]=up(src[0],q-1);
            for(int j=1;j<=min(b,n-1);j++)row[j]=row[0];
            for(int j=b+1;j<n;j++)row[j]=up(src[j-b]+row[j-b],q);
        }
        // Independent positive top powers, then the two endpoint factors.
        U v=up(x[n-1],q-1);
        int k=n-1;while(k>b)k-=b;
        for(;k<n-1;k+=b)v=up(x[n*k+n-1]+v,q);
        check(v<(U(1)<<59));
        printf("%d,%lu\n",q,(q<=31?4:3)*bump(bump(v,q),q));
        for(int i=0;i<n;i++){
            int l=max(0,i-b);
            for(int j=0;j<=i;j++){
                int m=max(0,j-b);
                U t=a[n*l+m]+x[n*l+m]+x[n*m+l];
                z[i*n+j]=(i==0)?up(t,q-1):up(t+z[n*l+m],q);
            }
        }
        for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
            U t=bump(x[n*i+j]+x[n*j+i]+bump(z[n*i+j],q),q);
            U v=a[n*i+j]+(q<=31?t+up(t,3):2*t);
            check(v<(U(1)<<60));
            a[n*i+j]=a[n*j+i]=v;
        }
    }
    fprintf(stderr,"n=%d, primes=%d, CPU=%.2f\n",n,cnt,double(clock())/CLOCKS_PER_SEC);
}
