// Replay here: bash code/paired_grid.sh, or bash code/compare.sh with GRID_TRACE
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <gmpxx.h>
#include <stdexcept>
#include <vector>
using F=uint64_t;
using namespace std;
constexpr F S=F(1)<<40;
static void chk(bool b){if(!b)throw logic_error("paired tail grid");}
static inline F up(F x,F d){return (x+d-1)/d;}
int main(int argc,char **argv){
    if(argc!=4)return 1;
    int Q=atoi(argv[1]),u=atoi(argv[2]),L=atoi(argv[3]),n=L*u+1;
    chk(4<=Q&&Q<=262144&&1<=L&&L<=100&&1<=u&&u<=16&&n<=900);
    vector<F> a(n*n),x(n*n),z(n*n),out((L+1)*(L+1));
    vector<bool> comp(Q+1);
    a[0]=S;
#ifdef GRID_TRACE
    chk(L>=37);puts("q,upper");
#endif
    mpz_class P;int cnt=0;
    for(int p=3;p<=Q;p+=2)if(!comp[p]){
        if(p<=Q/p)for(int i=p*p;i<=Q;i+=2*p)comp[i]=true;
        ++cnt;
        mpz_ui_pow_ui(P.get_mpz_t(),p,u);
        int b=mpz_sizeinbase(P.get_mpz_t(),2);
        // x is the sum for exponents (0,e), e>=1, on the previous symmetric grid
        for(int i=0;i<n;i++){
            F *v=&x[n*i];const F*t=&a[n*i];
            v[0]=up(t[0],p-1);
            for(int j=1;j<=min(b,n-1);j++)v[j]=v[0];
            for(int j=b+1;j<n;j++)v[j]=up(t[j-b]+v[j-b],p);
        }
        // Apply the independent positive power of the top on the other side.
        for(int i=0;i<=L;i++)for(int j=0;j<=i;j++){
            F v=up(x[u*j],p-1);
            int l=u*i;
            while(l>b)l-=b;
            for(;l<u*i;l+=b)v=up(x[n*l+u*j]+v,p);
            F& val=out[i*(L+1)+j];
            chk(v<=(F(1)<<58)&&val<(F(1)<<60));
            val+=(p<=31?4:3)*v;
#ifdef GRID_TRACE
            if(i==37&&j==37)printf("%d,%lu\n",p,(p<=31?4:3)*v);
#endif
        }
        // z=H_diag(a+x+x^t), keep old a until all z have been computed.
        for(int i=0;i<n;i++){
            int h=max(0,i-b);
            for(int j=0;j<=i;j++){
                int k=max(0,j-b);
                F v=a[n*h+k]+x[n*h+k]+x[n*k+h];
                z[i*n+j]=(i==0)?up(v,p-1):up(v+z[n*h+k],p);
            }
        }
        for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
            F v=x[n*i+j]+x[n*j+i]+z[n*i+j];
            F w=a[n*i+j]+(p<=31?up(4*v,3):2*v);
            chk(w<(F(1)<<58));
            a[n*i+j]=a[n*j+i]=w;
        }
    }
#ifndef GRID_TRACE
    printf("# %d %d %d %d %lu %lu\n",Q,u,L,cnt,S,a[0]);
    puts("left,right,bound");
    for(int i=0;i<=L;i++)for(int j=0;j<=i;j++)
        printf("%d,%d,%lu\n",i,j,out[i*(L+1)+j]);
    for(int i=0;i<=L;i++)for(int j=0;j<=i;j++)
        printf("%d,%d,%lu\n",i+L+1,j,a[n*u*i+u*j]);
#endif
    fprintf(stderr,"n=%d, primes=%d, CPU=%.2f\n",n,cnt,double(clock())/CLOCKS_PER_SEC);
}
