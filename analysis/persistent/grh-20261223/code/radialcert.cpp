// Here: bash code/radialcert.sh
// Independent short-parameter test, using explicit prime powers, no shifted roots.
#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <numeric>
#include <cstdint>
#include <sstream>
#include <stdexcept>
#include <limits>
using namespace std;
using U=uint64_t;
constexpr U S=U(1)<<54;
using Grid=vector<vector<U>>;
const vector<int> primes{3,5,7,11,13,17,19,23};
void check(bool b){if(!b)throw logic_error("independent residue audit");}
vector<long long> fields(istream& f,const string& label){
    string w,t;check(bool(getline(f,w)));
    stringstream ss(w);getline(ss,t,',');check(t==label);
    vector<long long> d;
    while(getline(ss,t,','))d.push_back(stoll(t));
    return d;
}
void certify(int s,int d,bool upper,istream& f){
    // Rows indexed by (a mod R, a unit x mod d). Multiplying x by l
    // means that the tested residue x^-1 changes to x^-1/l.
    int R=upper?15:105,r=R*d,N=48;
    Grid w(N+1,vector<U>(r));vector<bool> ok(r);
    for(int a=0;a<R;a++){
        int v=2*a+1;
        bool pass=gcd(v,R)==1&&(s==4||(((s>>1)&(v%3==1))^((s&1)&(v%5==2||v%5==3))));
        if(pass){w[0][a*d+1]=S;ok[a*d+1]=true;}
    }
    U err=0;
    for(int l:primes)if(d%l){
        Grid next=w;
        auto advance=[&](int j){return (l*(j/d)%R)*d+l*(j%d)%d;};
        U pow=1;int b=0,y=l*l*l*l;
        while(y){b++;y>>=1;}
        for(int h=1;pow<=S*4/l;h++){
            pow*=l;check(h<=35);
            for(int a=0;a<R;a++)for(int x=1;x<d;x++){
                int u=a*d+x,v=(a*(pow%R)%R)*d+x*(pow%d)%d;
                U num=(R%l==0&&a%l==0)?3:4;
                for(int i=0;i<=N;i++){
                    U z=w[max(0,i-b*h)][v];
                    check(z<16*S);
                    next[i][u]+=num*z/(3*pow);
                }
            }
        }
        // At most 35 floors. Tail in units of 1/S is below
        // 16*S*(4/3)/((l-1)*pow) <= 8. Old errors grow by at most 5/3.
        check(3*pow*(l-1)>=8*S);
        err=err*2+80;
        w.swap(next);
        bool changed;
        do{
            changed=false;
            for(int j=0;j<r;j++)if(!ok[j]&&ok[advance(j)]){ok[j]=true;changed=true;}
        }while(changed);
    }
    U count=0,pos=0,gap=0;
    for(int i=0;i<=N;i++)for(int a=0;a<R;a++){
        auto h=fields(f,upper?"pair":"one");
        check(h.size()==4&&h[0]==d&&h[1]==i&&h[2]==a&&h[3]>=0);
        U real=h[3]*(S>>28),lo=upper?0:~U(0),hi=lo;
        for(int x=1;x<d;x++)if(gcd(d,x)==1){
            int u=a*d+x;
            U z=w[i][u],v=ok[u]?z+err:0;
            check(z<=v);
            if(upper){lo=max(lo,z);hi=max(hi,v);}
            else{lo=min(lo,z);hi=min(hi,v);}
        }
        if(upper)check(real>=hi);else check(real<=lo);
        gap=max(gap,upper?real-lo:hi-real);
        count++;pos+=bool(lo);
    }
    cout<<s<<' '<<d<<' '<<count<<' '<<pos<<' '<<gap<<' '<<err<<'\n';
}
int main(){
    cout<<"s d cells positive ceil gap x2^54 independent error\n";
    #ifdef RADIAL_MEAN
    for(int s=4;s<=4;s++){
#else
    for(int s=1;s<=3;s++){
#endif
        ifstream f(".work/radialextra_"+to_string(s)+".test");
        auto v=fields(f,"extra");
        check(v==vector<long long>{s,105,15,23,4,48,1<<28});
        for(int l:{11,13,17}){
            certify(s,l,false,f);
            for(int h:{11,13,17})if(h<l)certify(s,h*l,true,f);
        }
    }
    cout<<"PASS\n";
}
