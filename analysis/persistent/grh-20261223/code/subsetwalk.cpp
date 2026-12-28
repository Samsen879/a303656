// Here: bash code/subsetwalk.sh 236 7 30 1 0
// Adversarial subproduct selection; floating exploratory oracle.
#include <vector>
#include <algorithm>
#include <iostream>
#include <cassert>
using namespace std;
extern "C" double call(int r,int u,int n,const int*p,const double*f,double*out){
    const int m=u+1,z=m*(r+1);
    assert(r>0&&m>1&&n>=1&&(long long)z*n<520000000);
    vector<double>a(z),w(z);
    vector<unsigned char> chosen((long long)z*n);
    for(int h=0;h<=r;h++)copy(f,f+m,&a[h*m]);
    for(int k=0;k<n;k++){
        int l=p[3*k],b=p[3*k+1],kind=p[3*k+2];
        assert(l>0&&b>0&&b<=m&&kind>=0&&kind<=2);
        double q=kind==2?.25:.5;
        int d=(kind==0?1:-1);
        for(int i=0;i<=r-l;i++){
            int t=(d>0?l+i:r-i)*m;
            auto*v=&a[t];auto*g=&a[t-l*m];auto*x=&chosen[k*z+t];
            for(int j=0;j<m-b;j++){
                double c=(1-q)*g[j]+q*g[j+b];
                x[j]=c<v[j];v[j]=min(c,v[j]);
            }
            for(int j=m-b;j<m;j++){
                double c=(1-q)*g[j];
                x[j]=c<v[j];v[j]=min(c,v[j]);
            }
        }
    }
    w[r*m]=1;
    for(int k=n-1;k>=0;k--){
        int l=p[3*k],b=p[3*k+1],kind=p[3*k+2];
        double q=kind==2?.25:.5;
        int d=(kind==0?-1:1);
        for(int i=0;i<=r-l;i++){
            int t=(d>0?l+i:r-i)*m;
            auto*v=&w[t];auto*g=&w[t-l*m];auto*x=&chosen[k*z+t];
            for(int j=0;j<m;j++){
                if(v[j]==0||!x[j])continue;
                g[j]+=v[j]*(1-q);
                if(j+b<m)g[j+b]+=v[j]*q;
                v[j]=0;
            }
        }
    }
    fill(out,out+m,0.);
    for(int h=0;h<=r;h++)for(int j=0;j<m;j++)out[j]+=w[h*m+j];
    return a[r*m];
}
