// Here: bash code/dampband.sh 26
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
constexpr int W=8;
constexpr B unit=B(1)<<84;
using Table=array<array<B,W+1>,W+1>;
void check(bool x){if(!x)throw logic_error("large top coefficients");}
B up(B a,B d){return (a+d-1)/d;}
string dec(B x){
    string a;
    do{a+=char('0'+x%10);x/=10;}while(x>0);
    reverse(a.begin(),a.end());return a;
}
void print(int k,U count,const Table&v){
    for(int i=0;i<=W;i++)for(int j=0;j<=i;j++){
        check(v[i][j]==v[j][i]&&v[i][j]<(B(1)<<100));
        cout<<k<<","<<count<<","<<i<<","<<j<<","<<dec(v[i][j])<<"\n";
    }
}
int main(int argc,char**argv){
    check(argc==2);int stop=stoi(argv[1]);check(18<stop&&stop<=26);
    U Q=1ull<<stop;vector<bool> comp(Q/2);
    for(U p=3;p*p<Q;p+=2)if(!comp[p/2])
        for(U r=p*p;r<Q;r+=2*p)comp[r/2]=true;
    Table a{};a[0][0]=unit;
    cout<<"k,count,i,j,coeff\n";
    for(int k=18;k<stop;k++){
        Table b{};U n=0;
        for(U p=(1ull<<k)+1;p<(2ull<<k);p+=2)if(!comp[p/2]){
            n++;
            Table t{};
            for(int i=0;i<=W;i++)for(int j=0;j<=W;j++){
                B v=a[i][j];check(v<(B(1)<<100));
                int x=min(i+1,W),y=min(j+1,W);
                t[x][j]+=v;t[i][y]+=v;t[x][y]+=v;
                b[i][j]+=up(10001*v,B(10000)*p*p);
            }
            for(int i=0;i<=W;i++)for(int j=0;j<=W;j++)
                a[i][j]+=up(2001*t[i][j],1000*p);
        }
        print(k,n,b);
    }
    print(stop,0,a);
    cerr<<"stop "<<stop<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<"\n";
}
