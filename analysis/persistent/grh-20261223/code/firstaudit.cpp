// Here, after firstsieve.sh 105 15 4 23 2 23 12:
// g++ -std=c++17 -O3 -Wall -Wextra code/firstaudit.cpp -o .work/firstaudit && .work/firstaudit .work/firstsieve_105_15_4_23_2_23_12.bin
#include <array>
#include <cerrno>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
using namespace std;
using N=uint64_t;using B=__uint128_t;using Row=array<array<N,105>,49>;
constexpr int O=5,Q=4;constexpr int z[8]={3,5,7,11,13,17,19,23};
constexpr int u[8]={7,10,12,14,15,17,17,19};
constexpr N S=N(1)<<55;
Row dataQ[Q][O]{};
N sizeA=0;
void ck(bool ok){if(!ok)throw logic_error("firstaudit");}
void add(int h,N n,int f,int marked){
    if(h<8){
        add(h+1,n,f,marked);
        for(f+=u[h];f<=240;f+=u[h]){
            ck(n<(N(1)<<60)/z[h]);
            n*=z[h];add(h+1,n,f,marked|(1<<h));
        }
        return;
    }
    sizeA++;
    int m=n%105,t=n%(11*13*17*19*23),i=min(f,48);
    N w[9];B top=S,bottom=n;
    for(int j=0;j<9;j++){
        w[j]=top/bottom;top*=4;bottom*=3;
    }
    for(int a=0;a<105;a++){
        if((a*m)%3||(2*a*m+1)%5==0||(2*a*m+1)%7==0)continue;
        int k=__builtin_popcount(unsigned(marked));
        for(int j=0;j<3;j++)if((marked>>j&1)&&a%z[j]==0)--k;
        for(int b=0;b<Q;b++){
            int A=a+105*(1+b*b);
            for(int j=0;j<O;j++){
                int p=z[j+3];
                // Artificial unit classes when A is a multiple of p.
                int y=(A%p)?2*(A%p):(b+2);
                if((y*t+1)%p==0){
                    auto& r=dataQ[b][j][i][a];ck(r<=UINT64_MAX-w[k]);r+=w[k];break;
                }
            }
        }
    }
}
int main(int argc,char** argv){
    ck(argc==2);
    for(int j=0;j<8;j++)ck(u[j]==32-__builtin_clz(z[j]*z[j]*z[j]*z[j]));
    add(0,1,0,0);
    uint32_t x;
    ifstream in(argv[1],ios::binary);N count=0;
    for(int j=0;j<O;j++){
        N lo=UINT64_MAX;
        for(int b=0;b<Q;b++)for(int i=47;i>=0;i--)for(int a=0;a<105;a++){
            auto& v=dataQ[b][j][i][a];N p=dataQ[b][j][i+1][a];ck(v<=UINT64_MAX-p);v+=p;
        }
        for(int i=0;i<=48;i++)for(int a=0;a<105;a++){
            in.read((char*)&x,4);ck(bool(in));N d=N(x)<<27;
            for(int b=0;b<Q;b++){
                N y=dataQ[b][j][i][a];
                ck(y>=d);lo=min(lo,y-d);count++;
            }
        }
        cout<<"l "<<z[j+3]<<" margin x 2^55 "<<lo<<'\n';
    }
    ck(in.peek()==EOF);cout<<"smooth "<<sizeA<<" comparisons "<<count<<'\n';
}
