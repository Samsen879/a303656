// Here: g++ -O3 -std=c++17 code/lowexception_count.cpp -o .work/lowexception_count && .work/lowexception_count 63000
// Count all pre-sieve candidates by splitting the prime factors into alternating groups.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using I=uint64_t;
using Clock=chrono::steady_clock;
static void check(bool b){if(!b)throw logic_error("count");}
struct Lists{
    vector<I> left,right;
    static void extend(vector<I>& v,int p,I maxn){
        for(size_t j=0;j<v.size();j++)if(v[j]*p<=maxn){
            check(v.size()<33554432);v.push_back(v[j]*p);
        }
    }
    void build(int h,I maxn,const vector<int>&primes){
        left={1};right={1};
        int i=0;
        for(int p:primes){
            if(p>h)break;
            extend((++i%2?left:right),p,maxn);
        }
        sort(left.begin(),left.end());sort(right.begin(),right.end());
    }
    static I pairs(const vector<I>&u,const vector<I>&v,I X){
        I answer=0;
        for(I x:u){
            if(x>X/x)break;
            answer+=upper_bound(v.begin(),v.end(),X/x)-v.begin();
        }
        return answer;
    }
    static I low(const vector<I>&u,I X){
        I k=0;
        for(I x:u){if(x>X/x)break;k++;}
        return k;
    }
    I count(I X)const{
        return pairs(left,right,X)+pairs(right,left,X)-low(left,X)*low(right,X);
    }
};
int main(int argc,char**argv){
    check(argc>=2&&argc<=4);int maxi=stoi(argv[1]);check(maxi>=241&&maxi<=100000);
    auto st=Clock::now();vector<int> primes;
    for(int p=3;p<=maxi;p+=2){
        bool b=true;for(int d=3;d*d<=p;d+=2)if(p%d==0)b=false;
        if(b)primes.push_back(p);
    }
    Lists small,all;
    if(argc==4){
        int lo=stoi(argv[2]),hi=stoi(argv[3]);
        check(maxi>=251&&lo>=40&&lo<hi&&hi<=52);
        I X=I(1)<<lo,Y=I(1)<<hi;
        all.build(241,Y/251,primes);
        small.build(31,Y/251,primes);
        I total=0;
        for(int t:primes)if(t>=251){
            I n=all.count(Y/t)-all.count(X/t)-small.count(Y/t)+small.count(X/t);
            total+=n;
            cout<<t<<" "<<n<<" "<<total<<" "<<all.left.size()<<" "<<all.right.size()<<"\n";
        }
        rusage r{};getrusage(RUSAGE_SELF,&r);
        cerr<<"cross count CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(Clock::now()-st).count()<<" RSS "<<r.ru_maxrss<<"\n";
        return 0;
    }
    if(argc==3){
        int h=stoi(argv[2]);check(maxi==241&&47<=h&&h<=56);
        for(int t:primes)if(t>=37){
            all.build(t,(I(1)<<h)/t,primes);
            cout<<t<<" "<<all.left.size()<<" "<<all.right.size();
            I v=all.count((I(1)<<46)/t);
            for(int j=47;j<=h;j++){
                I y=all.count((I(1)<<j)/t);
                cout<<" "<<y-v;v=y;
            }
            cout<<"\n";
        }
        rusage r{};getrusage(RUSAGE_SELF,&r);
        cerr<<"near count CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(Clock::now()-st).count()<<" RSS "<<r.ru_maxrss<<"\n";
        return 0;
    }
    I X=I(1)<<40,Y=I(1)<<46;
    small.build(31,Y/41,primes);
    I total=0;
    for(int t:primes){
        if(t<41)continue;
        if(t<=241)all.build(t,Y/t,primes);
        I n=all.count(Y/t)-all.count(X/t)-small.count(Y/t)+small.count(X/t);
        total+=n;
        cout<<t<<" "<<n<<" "<<total<<" "<<all.left.size()<<" "<<all.right.size()<<"\n";
    }
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"count CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(Clock::now()-st).count()<<" RSS "<<r.ru_maxrss<<"\n";
}
