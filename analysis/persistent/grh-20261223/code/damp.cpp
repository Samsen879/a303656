// Here: bash code/damp.sh 262144 5 200
// For the positive calibrated kernel. The displacement grid is rounded down.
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
constexpr U S=U(1)<<40;
void check(bool ok){if(!ok)throw logic_error("damped Euler grid");}
static inline U up(U v,U q){return (v+q-1)/q;}
static inline U weight(U v,U q){
    return v+up(v,q-1)+up(v,(q-1)*(q*q-q-1));
}
int main(int argc,char**argv){
    check(argc==4);
    int Q=atoi(argv[1]),u=atoi(argv[2]),L=atoi(argv[3]);
    check(3<=Q&&Q<=262144&&u>=1&&u<=6&&L>=40&&L<=240);
    int n=L*u+1;
    vector<U> w(n),a(n*n),x(n*n),z(n*n);
    vector<bool> mark(Q+1);
    for(int i=0;i<n;i++)w[i]=min(S,up(38*u*S,u+n-1-i));
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        __uint128_t v=__uint128_t(w[i])*w[j];a[i*n+j]=(v+S-1)/S;
    }
    mpz_class P;int cnt=0;
    for(U q=3;q<=U(Q);q+=2)if(!mark[q]){
        for(U d=q*q;d<=U(Q);d+=2*q)mark[d]=true;
        ++cnt;
        mpz_ui_pow_ui(P.get_mpz_t(),q,u);
        int b=mpz_sizeinbase(P.get_mpz_t(),2)-1;
        for(int i=0;i<n;i++){
            U *row=&x[n*i];const U*src=&a[n*i];
            row[0]=up(src[0],q-1);
            for(int j=1;j<=min(b,n-1);j++)row[j]=row[0];
            for(int j=b+1;j<n;j++)row[j]=up(src[j-b]+row[j-b],q);
        }
        for(int i=0;i<n;i++){
            int l=max(0,i-b);
            for(int j=0;j<=i;j++){
                int m=max(0,j-b);
                U t=a[n*l+m]+x[n*l+m]+x[n*m+l];
                z[n*i+j]=(i==0)?up(t,q-1):up(t+z[n*l+m],q);
            }
        }
        for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
            U t=weight(x[n*i+j]+x[n*j+i]+weight(z[n*i+j],q),q);
            U v=a[n*i+j]+(q<=31?t+up(t,3):2*t);
            check(v<(U(1)<<60));a[n*i+j]=a[n*j+i]=v;
        }
        if(cnt%2000==0)fprintf(stderr,"q %lu CPU %.3f\n",q,clock()/double(CLOCKS_PER_SEC));
    }
    puts("k,i,j,grid");
    for(int k=18;k<=120;k++)for(int i=0;i<=8;i++)for(int j=0;j<=i;j++){
        int r=max(0,n-1-u*(k+18*i)),s=max(0,n-1-u*(k+18*j));
        printf("%d,%d,%d,%lu\n",k,i,j,a[r*n+s]);
    }
    fprintf(stderr,"n %d primes %d max %lu CPU %.3f\n",n,cnt,*max_element(a.begin(),a.end()),clock()/double(CLOCKS_PER_SEC));
}
