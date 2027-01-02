// Replay: bash code/lowexception_smooth.sh full
// Sift 2*w*m+1 for each rough multiplier w. Odd m has largest prime s.
// f contains primes <s, H includes positive s powers without charging I(s).
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <vector>
using namespace std;
using I=uint64_t;
using Clock=chrono::steady_clock;
static void check(bool b){if(!b)throw logic_error("tail consistency");}
static bool prime(int p){for(int t=2;t*t<=p;t++)if(p%t==0)return false;return p>=2;}
static int step(int p,int U){
    if(p==1)return 0;
    mpz_class z;
    mpz_ui_pow_ui(z.get_mpz_t(),p,U);
    return int(mpz_sizeinbase(z.get_mpz_t(),2));
}
int main(int argc,char**argv){
    check(argc==2);string mode=argv[1];check(mode=="test"||mode=="full");
    bool small=mode=="test";
    int U=small?8:32,R=small?105:15015,E=small?43:241;
    int lo=small?12:47,hi=small?22:95,maxw=small?263:16384;
    int N=(hi-1)*U+1;
    constexpr I scale=I(1)<<56;
    auto start=Clock::now();
    vector<I> T(size_t(N+1)*R),H(T.size()),tmp(R);
    vector<int> jump(R),ws{1},length{0};
    for(int w=251;w<=maxw;w+=2)if(prime(w)){
        ws.push_back(w);length.push_back(step(w,U));
    }
    vector<vector<I>> rows(ws.size(),vector<I>(hi-lo+1));
    for(int i=0;i<R;i++)T[i]=gcd(2*i+1,R)==1?scale:0;
    cout<<"setup "<<R<<" "<<U<<" "<<E<<" "<<lo<<" "<<hi<<" "<<scale<<"\n";
    for(int p=3;p<=E;p+=2){
        if(!prime(p))continue;
        for(int i=0;i<R;i++)jump[i]=p*i%R;
        int b=step(p,U);
        I high=*max_element(T.begin(),T.begin()+R);
        check(high<=I(1)<<62);
        fill(H.begin(),H.begin()+R,(high+p-2)/(p-1));
        for(int n=0;n<64;n++){
            for(int i=0;i<R;i++){int j=jump[i];tmp[i]=(T[j]+H[j]+p-1)/p;}
            copy(tmp.begin(),tmp.end(),H.begin());
        }
        for(int k=1;k<=N;k++){
            const int r=max(0,k-b)*R;
            I* out=H.data()+k*R;
            for(int i=0;i<R;i++){
                int j=r+jump[i];out[i]=(T[j]+H[j]+p-1)/p;
            }
        }
        if(p>31){
            cout<<"top "<<p;
            for(size_t i=0;i<ws.size();i++)for(int j=lo;j<=hi;j++){
                int k=max(0,(j-1)*U+1-length[i]);
                I f=H[k*R+ws[i]%R];
                auto& x=rows[i][j-lo];
                check(!__builtin_add_overflow(x,f,&x));
                if(i==0)cout<<" "<<f;
            }
            cout<<"\n";
        }
        if(p<=31)for(size_t i=0;i<T.size();i++)T[i]+=(4*H[i]+2)/3;
        else for(size_t i=0;i<T.size();i++)T[i]+=2*H[i];
    }
    for(size_t i=0;i<ws.size();i++){
        cout<<"rough "<<ws[i];
        for(I x:rows[i])cout<<" "<<x;
        cout<<"\n";
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<mode<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(Clock::now()-start).count()<<" RSS "<<ru.ru_maxrss<<"\n";
}
