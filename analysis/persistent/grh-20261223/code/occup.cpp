// Here: bash code/occup.sh 20 64
#include <gmpxx.h>
#include <iostream>
#include <ctime>
#include <algorithm>
#include <cstdint>
#include <vector>
#include <stdexcept>
using namespace std;
using V=__uint128_t;
using I=uint64_t;
using Z=mpz_class;
constexpr V one=V(1)<<80,lim=V(1)<<116;
static void chk(bool x){if(!x)throw logic_error("range");}
static Z wide(V u){return Z(I(u>>64))*(Z(1)<<64)+I(u);}
static V up(V u,I d){return u/d+bool(u%d);}
static V plus1(V u,V v){chk(u<lim&&v<lim&&u+v<lim);return u+v;}
static V times(V u,I a,I d){chk(u<lim&&a<=4&&d<=3);return up(u*a,d);}
static void geom(const vector<V>&w,vector<V>&z,int s,I d){
    int n=int(w.size())-1;
    chk(s>0&&s<n&&d>1);
    V t=w[n];
    for(int i=0;i<s;i++)z[i]=0;
    for(int i=s;i<n;i++)z[i]=up(plus1(w[i-s],z[i-s]),d);
    for(int i=n-s;i<n;i++)t=plus1(t,plus1(w[i],z[i]));
    z[n]=up(t,d-1);
}
int main(int argc,char**argv){
    chk(argc==3);
    int j=stoi(argv[1]),b=stoi(argv[2]);
    chk(4<=j&&j<=21&&1<=b&&b<=256);
    int n=b*80;
    vector<V>w(n+1),z(n+1),sums(n+1);
    w[0]=one;
    vector<bool>is(1<<j,true);
    int count=0;
    for(int p=3;p<(1<<j);p+=2)if(is[p]){
        if(p<=2048)for(int r=p*p;r<(1<<j);r+=2*p)is[r]=false;
        Z f;mpz_ui_pow_ui(f.get_mpz_t(),p,b);
        int s=mpz_sizeinbase(f.get_mpz_t(),2);
        I a=p<=31?4:2,d=a-1;
        geom(w,z,s,I(p)*p);
        // Add kappa_p times the terms with largest prime p and arbitrary exponent.
        for(int i=0;i<=n;i++)sums[i]=plus1(sums[i],p<=31?times(z[i],4,3):z[i]);
        geom(w,z,s,p);
        // Now include p as a lower prime with weight I.
        for(int i=0;i<=n;i++)w[i]=plus1(w[i],times(z[i],a,d));
        count++;
    }
    cout<<"table "<<j<<" "<<b<<" "<<count<<"\n";
    V total=0;
    for(int i=n;i>=0;i--){
        total=plus1(total,sums[i]);
        if(i%b==0)cout<<i/b<<" "<<wide(total)<<"\n";
    }
    total=0;for(auto t:w)total=plus1(total,t);
    cout<<"factor "<<wide(total)<<"\n";
    cerr<<"cpu "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
