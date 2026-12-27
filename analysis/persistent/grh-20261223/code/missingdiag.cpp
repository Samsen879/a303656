// Here: g++ -Wall -O3 code/missingdiag.cpp -o .work/missingdiag && .work/missingdiag 16 200000
// Floating diagnostic, no sieve and before subtracting overlaps.
#include <bits/stdc++.h>
using namespace std;
struct Series{
    vector<double> a,t,b;int N;
    explicit Series(int n):a(n+1),t(n+1),b(n+1),N(n){a[0]=1;}
    void add(int d,double x,double y){
        copy(a.begin(),a.end(),b.begin());
        for(int i=d;i<=N;i++){
            b[i]+=x*((y-1)*a[i-d]+b[i-d]);
        }
        for(int i=N+1-d;i<N;i++)
            b[N]+=x*((y-1)*a[i]+b[i]);
        b[N]=(b[N]+x*(y-1)*a[N])/(1-x);
        a.swap(b);
    }
    void tail(){
        t[N]=a[N];for(int i=N;i>0;i--)t[i-1]=t[i]+a[i-1];
    }
};
int main(int argc,char**argv){
    const int u=stoi(argv[1]),P=stoi(argv[2]),N=60*u;
    vector<bool> sieve(P+1);
    vector<double> costs(25),diag(25);
    Series a(N),b(N);
    double total=0,unit=0;
    for(int p=3;p<=P;p+=2)if(!sieve[p]){
        if(p<=P/p)for(int k=p*p;k<=P;k+=2*p)sieve[k]=true;
        if(p>=101){
            b.tail();int k=ceil(u*log2(2.*p/.000084/.000084));
            double t=0,dg=0;
            for(int i=0;i<=N;i++){
                double x=b.t[max(0,k-i)];
                t+=x*x*a.a[i];if(i>=k)dg+=a.a[i];
            }
            t*=.5001/p/p;dg*=.5001/p/p;
            int i=floor(log2(p));costs[i]+=t;diag[i]+=dg;total+=t;unit+=dg;
        }
        int d=ceil(u*log2(p));
        a.add(d,1./p,p>31?2:4./3);b.add(d,1./(p*sqrt(p)),p>31?2:4./3);
    }
    cout<<total<<" "<<unit<<endl;
    for(int s=6;s<=24;s++)if(costs[s])cout<<s<<" "<<costs[s]*1e6<<" "<<diag[s]*1e6<<endl;
}
