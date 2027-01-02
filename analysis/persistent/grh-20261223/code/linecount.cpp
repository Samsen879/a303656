// Here: g++ -O3 -std=c++17 code/linecount.cpp -o .work/linecount && .work/linecount
// Exact count bound for zero-target lines with p=2CD+1 prime, p>17.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
using namespace std;
constexpr int small[]={3,5,7,11,13,17};
constexpr int L=255255, N=8192, S=1000000000;
constexpr int64_t ceilq(int64_t w,int64_t r){return (w+r-1)/r;}
int best[64][N+1],bound[64];
struct Flags {int a,b,c;};
int main(){
    static Flags allowed[L];
    // Indexed by M=CD mod L. For p=3 mod 4, (3/p)=-(p/3), (5/p)=(p/5).
    for(int m=0;m<L;m++){
        int p=2*m+1;
        if(gcd(p,L)>1)continue;
        int h=p%3==1,g=p%5==2||p%5==3;
        allowed[m]={h,g,h^g};
    }
    for(int d=0;d<L;d++){
        int z=0,t=1,f=1,r=1,e=1;
        for(int i=0;i<6;i++){
            int p=small[i];
            if(d%p==0)z|=1<<i;
            else if(i<2)t*=p;
            else {f*=p-1;r*=p;e*=2;}
        }
        int a=0,b=0,c=0;
        // At most h residue classes for each parity, after imposing the 3,5 conditions.
        for(int n=1;n<=t;n++){
            int p=2*(2*n-1)*d+1;
            if(gcd(p,15)>1)continue;
            int v=p%3==1,w=p%5==2||p%5==3;
            a+=v;b+=w;c+=v^w;
        }
        int h=max({a,b,c});
        int64_t up=ceilq(int64_t(S)*h*(int64_t(f)*N+int64_t(e)*r*t),int64_t(t)*r*N);
        bound[z]=max(bound[z],int(min(up,int64_t(S))));
        int m=d,step=2*d%L;
        a=b=c=0;
        for(int n=1;n<=N;n++){
            auto x=allowed[m];
            a+=x.a;b+=x.b;c+=x.c;
            best[z][n]=max({best[z][n],a,b,c});
            m+=step;if(m>=L)m-=L;
        }
    }
    printf("scale %d first %d to %d, mask by 3 5 7 11 13 17\n",S,3,15);
    for(int z=0;z<64;z++){
        printf("%d %d",z,bound[z]);
        int last=S;
        for(int y=3;y<=15;y++){
            int v=bound[z];
            for(int n=1;n<=N;n++)
                v=max(v,int(ceilq(int64_t(2)*S*best[z][n],max(2*n,(1<<y)+1))));
            assert(0<v&&v<=last);
            last=v;
            printf(" %d",v);
        }
        puts("");
    }
}
