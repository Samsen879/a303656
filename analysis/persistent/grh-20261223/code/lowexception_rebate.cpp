// Replay here: bash code/lowexception_rebate.sh 17 23
// Lower bound on the composite mass of the same rounded DP support.
// Each t adds its own contribution minus intersections with preceding t.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using I=uint64_t;
using J=__int128_t;
using Clock=chrono::steady_clock;
static void check(bool b){if(!b)throw logic_error("rebate check");}
static bool prime(int p){for(int t=2;t*t<=p;t++)if(p%t==0)return false;return p>=2;}
static int step(int p,int U){
    if(p==1)return 0;
    mpz_class z;
    mpz_ui_pow_ui(z.get_mpz_t(),p,U);
    return int(mpz_sizeinbase(z.get_mpz_t(),2));
}
struct Search{
    int A,B,U,E,lo,hi,N;
    vector<int> base,extra,w{1},length{0};
    vector<vector<J>> rows;
    static constexpr I scale=I(1)<<56;
    explicit Search(int a,int b):A(a),B(b){
        bool toy=a==11;
        check((a==11&&b==17)||(a>=17&&a<=b&&b<=97));
        U=toy?8:32;E=toy?43:241;lo=toy?12:47;hi=toy?22:95;
        N=(hi-1)*U+1;
        for(int p=5;p<=(toy?7:13);p+=2)if(prime(p))base.push_back(p);
        for(int p=toy?11:17;p<=b;p+=2)if(prime(p))extra.push_back(p);
        for(int s=251;s<=(toy?263:16384);s+=2)if(prime(s)){
            w.push_back(s);length.push_back(step(s,U));
        }
        rows=vector<vector<J>>(w.size(),vector<J>(hi-lo+1));
    }
    template<bool lower> void add(int R){
        check(R>=11&&R<=8633);
        vector<I> T(size_t(N+1)*R),V(T.size()),tmp(R);
        vector<int> idx(R);
        for(int i=0;i<R;i++)T[i]=((2*i+1)%R==0)?scale:0;
        for(int p=3;p<=E;p+=2){
            if(!prime(p)||R%p==0)continue;
            for(int i=0;i<R;i++)idx[i]=p*i%R;
            int b=step(p,U);
            I high=*max_element(T.begin(),lower?T.end():T.begin()+R);
            check(high<=I(1)<<62);
            I err=lower?0:p-1;
            fill(V.begin(),V.begin()+R,lower?0:(high+p-2)/(p-1));
            for(int n=0;n<64;n++){
                for(int i=0;i<R;i++){int j=idx[i];tmp[i]=(T[j]+V[j]+err)/p;}
                copy(tmp.begin(),tmp.end(),V.begin());
            }
            for(int k=1;k<=N;k++){
                int d=max(0,k-b)*R;
                I* v=V.data()+k*R;
                for(int i=0;i<R;i++){
                    int j=d+idx[i];v[i]=(T[j]+V[j]+err)/p;
                }
            }
            if(p>31){
                for(size_t i=0;i<w.size();i++){
                    int r=w[i]%R;
                    for(int j=lo;j<=hi;j++){
                        int k=max(0,(j-1)*U+1-length[i]);
                        I v=V[k*R+r];rows[i][j-lo]+=lower?J(v):-J(v);
                    }
                }
            }
            if(p<=31)for(size_t i=0;i<T.size();i++)T[i]+=(4*V[i]+(lower?0:2))/3;
            else for(size_t i=0;i<T.size();i++)T[i]+=2*V[i];
        }
    }
    void run(){
        int n=0;I work=0;
        for(int t:extra)if(t>=A){
            add<true>(t);add<false>(3*t);n+=2;work+=4*t;
            for(int p:base){
                add<false>(p*t);add<true>(3*p*t);n+=2;work+=4*p*t;
            }
            for(int s:extra)if(s<t){add<false>(s*t);n++;work+=s*t;}
        }
        cout<<"setup "<<A<<" "<<B<<" "<<U<<" "<<E<<" "<<lo<<" "<<hi<<" "<<scale<<" "<<n<<" "<<work<<"\n";
        for(size_t i=0;i<w.size();i++){
            cout<<"rebate "<<w[i];
            for(J x:rows[i]){
                check(x>-(J(1)<<62)&&x<(J(1)<<62));
                cout<<" "<<int64_t(x);
            }
            cout<<"\n";
        }
    }
};
int main(int argc,char**argv){
    check(argc==3);
    auto st=Clock::now();
    Search x(stoi(argv[1]),stoi(argv[2]));x.run();
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<argv[1]<<" "<<argv[2]<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(Clock::now()-st).count()<<" RSS "<<ru.ru_maxrss<<"\n";
}
