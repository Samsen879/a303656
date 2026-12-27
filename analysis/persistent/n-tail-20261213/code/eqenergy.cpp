// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/eqenergy.cpp -o .work/eqenergy && .work/eqenergy 97 .work/eqsmall.bin .work/eqmore.bin .work/eqbig.bin
// Inputs from -DDIAGONAL_SPOOL code/diagonal.cpp sorted by top index, then by m and a. Prefixes include all cross windows.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <vector>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
constexpr int W=62,G=84,DIRECT=19,BITS=24;
constexpr U LIM=50000000000ULL;
#define check(ok) do{if(!(ok))throw logic_error("eqenergy line "+to_string(__LINE__));}while(false)
string dec(B x){
    if(!x)return "0";
    string s;
    while(x){s+=char('0'+x%10);x/=10;}
    reverse(s.begin(),s.end());return s;
}
struct Slot{U tag,mass;};
Slot large[1<<BITS],small[1<<DIRECT];
struct F{U p;int exp;};
vector<U> primes;
U countP=0,countD=0,uniqueD=0,bigD=0,tagged=0,maxW=0,maxD=0;
B energy=0, diag=0;
U &fetch(U d){
    auto tag=tagged|d;
    Slot* s;
    if(d<(1<<DIRECT))s=small+d;
    else{
        U i=(d*0x9e3779b97f4a7c15ULL)>>(64-BITS);
        s=&large[i];
        while((s->tag>>44)==(tagged>>44)&&s->tag!=tag){
            i=(i+1)&((1<<BITS)-1);
            s=&large[i];
        }
    }
    if(s->tag!=tag){
        if(d>=(1<<DIRECT))check(++bigD<(1<<BITS)*3/4);
        s->tag=tag;s->mass=0;uniqueD++;
    }
    return s->mass;
}
void enumerate(F *f,int n,U d,U J,int k,U w){
    if(!n){
        countD++;
        U &m=fetch(d);
        B t=B(w)*(2*B(m)+w);
        check(!__builtin_mul_overflow(t,B(J),&t));
        check(!__builtin_add_overflow(energy,t>>(2*W-G+k),&energy));
        check(!__builtin_add_overflow(m,w,&m));
        maxW=max(maxW,m);
        return;
    }
    auto p=f->p;
    U v=(p<=31?3:1),u=v+1;
    int z=(v==3?2:1);
    enumerate(f+1,n-1,d,J,k,w);
    enumerate(f+1,n-1,d*p,J*(p*v-u),k+z,w);
    U power=1;
    for(int a=2;a<=f->exp;a++){
        power*=p;
        enumerate(f+1,n-1,d*p*power,J*power*v*(p-1),k+z,w);
    }
}
void record(int i,U word){
    check((word>>50)==U(i));
    U q=primes.at(i),a=word&63,m=(word>>6)&((1ULL<<44)-1);
    check(a&&m&&m<=LIM);
    U L=1;
    for(U j=0;j<a;j++){check(L<=LIM/q);L*=q;}
    check(m<=LIM/L);
    U D=m*L,t=m,V=1;int z=0,n=0;
    F f[16];
    for(int j=0;t>1;j++){
        check(j<i&&n<16);
        U p=primes[j];if(p*p>t)p=t;
        if(t%p)continue;
        check(p<q);
        int e=0;
        do{t/=p;e++;}while(!(t%p));
        f[n++]={p,e};
        if(p<=31){V*=3;z+=2;}
        else z++;
    }
    check(n<=10&&z<=20&&G+z<128);
    B den=B(V)*D;
    B w=((B(1)<<(W+z))+den-1)/den;
    check(w>0&&w<=(~U(0))/2);
    enumerate(f,n,1,1,0,U(w));
    B dx=(B(1)<<(G+z))/(den*L);
    check(!__builtin_add_overflow(diag,dx,&diag));
    countP++;
    maxD=max(maxD,D);
}
struct Reader{
    ifstream f;U cur=0;
    explicit Reader(const char*name):f(name,ios::binary){
        check(f.is_open());next();
    }
    void next(){
        U tmp;
        if(f.read(reinterpret_cast<char*>(&tmp),sizeof(tmp))){
            check(tmp>=cur&&tmp!=~U(0));cur=tmp;
        }else{
            check(f.eof()&&f.gcount()==0);
            cur=~U(0);
        }
    }
};
int main(int argc,char**argv){
    check(3<=argc&&argc<=12);
    int Q=stoi(argv[1]);check(Q>=3&&Q<=4000);
    rlimit lim{304ULL<<20,304ULL<<20};check(!setrlimit(RLIMIT_AS,&lim));
    for(int i=3;i<=Q;i+=2){
        bool flag=true;
        for(int j=3;j*j<=i;j+=2)if(i%j==0){flag=false;break;}
        if(flag)primes.push_back(i);
    }
    auto start=chrono::steady_clock::now();
    vector<Reader> fs;
    for(int j=2;j<argc;j++)fs.emplace_back(argv[j]);
    cout<<"q,windows,count,terms,keys,large,maxD,maxMass,E,diag\n";
    for(int i=0;i<int(primes.size());i++){
        tagged=U(i+1)<<44;
        countP=countD=uniqueD=bigD=maxW=maxD=0;
        energy=diag=0;
        int j=0;
        for(auto &r:fs){
            j++;
            while((r.cur>>50)==U(i)){
                record(i,r.cur);r.next();
            }
            if(countP)
                cout<<primes[i]<<","<<j<<","<<countP<<","<<countD<<","<<uniqueD<<","
                    <<bigD<<","<<maxD<<","<<maxW<<","<<dec(energy)<<","<<dec(diag)<<"\n";
        }
    }
    for(auto &r:fs)check(r.cur==~U(0));
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
