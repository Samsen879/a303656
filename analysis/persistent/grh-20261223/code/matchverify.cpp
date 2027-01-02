// Here: g++ -std=c++17 -O3 code/matchverify.cpp -o .work/matchverify && .work/matchverify | cmp - code/receipts/matchmass.txt
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <numeric>
#include <vector>
using namespace std;
using U=uint64_t;using W=__uint128_t;
constexpr unsigned P=255255,N=8192,L=32768;
constexpr U S=1000000000;
using Value=array<U,3>;
struct Accum{unsigned mx[N+1]={};U sum[N+1]={};W sq[N+1]={};};
int primes[]={3,5,7,11,13,17};
unsigned bits(unsigned k){
    unsigned b=0;
    for(unsigned i=0;i<6;i++)if(k%primes[i]==0)b|=(1u<<i);
    return b;
}
unsigned state(unsigned k){
    if(gcd(k,P)!=1)return 0;
    return 4+(k%3==1)+2*(k%5==2||k%5==3);
}
U up(W x,W y){assert(x<=S*y);return U((x+y-1)/y);}
int main(){
    vector<unsigned> residues[64];unsigned char flag[P];unsigned cap[N+1];
    for(unsigned p=0;p<P;p++){residues[bits(p)].push_back(p);flag[p]=state(p);}
    for(unsigned n=1;n<=N;n++){
        unsigned c=2*n-1;
        cap[n]=515*L/(1000*c);
        if(cap[n]*1000*c<515*L)cap[n]++;
        assert(cap[n]>0&&uint64_t(cap[n]-1)*1000*c<515*L);
        assert(uint64_t(cap[n])*1000*c>=515*L);
    }
    puts("mask mass parity tail y high mean square (ceil x1e9)");
    for(unsigned m=0;m<64;m++){
        Accum a[3];U old[3]={};
        U mod=1,r=1,phi=1,incl=1,count=1;
        for(unsigned i=0;i<6;i++)if(!(m>>i&1)){
            U p=primes[i];count*=p-1;
            if(i<2)mod*=p;
            else{r*=p;phi*=p-1;incl*=2;}
        }
        assert(count==residues[m].size());
        for(unsigned D:residues[m]){
            int cnt[3]={};
            for(unsigned n=1;n<=mod;n++){
                // All classes mod 3 and 5, filtered separately from larger primes.
                U p=1+U(2)*D*n;if(gcd(p,U(15))!=1)continue;
                bool x=p%3==1,y=p%5==2||p%5==3;
                cnt[0]+=x;cnt[1]+=y;cnt[2]+=x!=y;
            }
            for(int z=0;z<3;z++){
                W b=mod*r*N;
                W f=cnt[z]*(phi*N+r*incl*mod);
                U x=min<U>(S,U((S*f+b-1)/b)+632000);
                old[z]=max(x,old[z]);
            }
            unsigned w[3]={};
            for(unsigned n=1;n<=N;n++){
                const unsigned u=flag[(U(4*n-2)*D+1)%P];
                bool yes[3]={bool(u&1),bool(u&2),u==5||u==6};
                for(int z=0;z<3;z++){
                    if(u)w[z]+=yes[z]?L:cap[n];
                    a[z].mx[n]=max(a[z].mx[n],w[z]);
                    a[z].sum[n]+=w[z];
                    a[z].sq[n]+=U(w[z])*w[z];
                }
            }
        }
        for(int z=0;z<3;z++){
            Value v={old[z],old[z],up(W(old[z])*old[z],S)};
            Value save[15];
            auto add=[&](unsigned n,U den,Value &s){
                den*=L;
                s[0]=max(s[0],up(W(2)*S*a[z].mx[n],den));
                s[1]=max(s[1],up(W(2)*S*a[z].sum[n],W(den)*count));
                s[2]=max(s[2],up(W(4)*S*a[z].sq[n],W(den)*den*count));
            };
            for(unsigned i=N;i>=8;--i){
                if(!(i&(i-1))){
                    int k=1+__builtin_ctz(i);
                    save[k]=v;
                    add(i,2*i+1,save[k]);
                }
                add(i,2*i,v);
            }
            for(int k=4;k<=14;k++){
                const auto &t=save[k];
                printf("%u %lu %d %lu %d %lu %lu %lu\n",m,count,z,old[z],k,t[0],t[1],t[2]);
            }
        }
    }
}
