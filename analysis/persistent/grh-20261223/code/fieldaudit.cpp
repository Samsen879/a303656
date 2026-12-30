// Here: bash code/fieldaudit.sh | cmp - code/receipts/fieldaudit.txt
#include <gmpxx.h>
#include <zstd.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
using U=unsigned long;
using Q=mpz_class;
using Big=__uint128_t;
static_assert(sizeof(U)==8);
Q power(Q a,int n){Q b;mpz_pow_ui(b.get_mpz_t(),a.get_mpz_t(),n);return b;}
Q root(Q a,int n){Q b;mpz_root(b.get_mpz_t(),a.get_mpz_t(),n);return b;}
struct Block {
    vector<unsigned char> data;
    U pos=0;
    explicit Block(const string&name){
        ifstream f(name,ios::binary);assert(f);
        vector<char> c((istreambuf_iterator<char>(f)),istreambuf_iterator<char>());
        auto n=ZSTD_getFrameContentSize(c.data(),c.size());
        assert(n>0&&n<(1UL<<27));data.resize(n);
        assert(ZSTD_decompress(data.data(),n,c.data(),c.size())==n);
    }
    U take(){
        U start=pos,x=0;
        while(data.at(pos++)&128)assert(pos-start<=8);
        for(U k=pos;k>start;k--)x=128*x+(data[k-1]&127);
        return x;
    }
};
struct Amount{
    U rows=0,labels=0,live=0,cut=0;
    Q raw=0,paid=0;
};
int main(int argc,char**argv){
    assert(argc>=4);
    U j=stoul(argv[1]),X=1UL<<j;
    assert(j>=38&&j<=42);
    U edge=X>>31,all=0,total=0;
    vector<int> primes;
    for(int x=3;U(x)*x<X;x+=2){
        bool ok=true;
        for(auto p:primes){
            if(p*p>x)break;
            if(x%p==0){ok=false;break;}
        }
        if(ok)primes.push_back(x);
    }
    map<pair<U,U>,U> nums;
    for(int arg=3;arg<argc;arg++){
        Block in(argv[arg]);
        assert(in.take()==2026122901UL&&in.take()==edge);
        edge=in.take();assert(in.take()==j);
        all+=in.take();assert(in.take()==0);
        in.take();U t=in.take();total+=t;
        in.take();in.take();U extra=in.take();
        for(U i=5*extra;i;i--)in.take();
        U a=0,b=0;
        while(t){
            U da=in.take(),db=in.take(),n=in.take();in.take();
            assert(n>0&&n<=t);t-=n;
            if(da)b=0;
            assert(db||da);
            a+=da;b+=db;
            if(!a||!b)continue;
            U u=2*a+1,v=2*b+1;
            if(u!=v&&Big(u)*v<=(1UL<<((j-1)/2)))continue;
            if(u==v&&u<=64)continue;
            nums[{u,v}]+=n;
        }
        assert(in.pos==in.data.size());
    }
    assert(edge==X>>30);
    Q S=power(10,45),l=0;
    for(int k=1;k<201;k+=2)l+=2*S/(k*power(3,k));
    Q vl=j*l,vh=j*(l+101);
    Q ER=root(power(X,4)*power(S,3),3);
    Q EL=ER*S*S/(vh*vh),EU=1+(ER+1)*S*S/(vl*vl);
    Amount lo[3],hi[3];
    for(auto [pair,n]:nums){
        auto [u,v]=pair;
        Q P=Q(u)*v;
        U c=gcd(u,v),m=u/c*v;
        assert(m<X);
        bool high=power(c,6)>X;
        if(u==v&&!high)continue;
        if(u!=v&&(2*P*P<=X||(high&&18522*P*P<=1000*Q(X)*power(c,3))))continue;
        U z=m,f=m;
        for(U p:primes){
            if(p*p>z)break;
            if(z%p==0){f=f/p*(p-1);while(z%p==0)z/=p;}
        }
        if(z>1)f=f/z*(z-1);
        for(int dir:{0,1}){
            Q E=dir?EU:EL,lv=dir?vh:vl;
            Q num=27*Q(X)*S*S,den=50*lv*P*f;
            Q e=n*S-(num+(dir?Q(0):Q(den-1)))/den;
            if(e<0)e=0;
            Q raw=P*e*e,cap;
            if(u==v){
                Q R=root(Q(512)*E*S*S/125,3)+dir;
                cap=(1000*(root(power(R,8)*power(c,6)/S,7)+dir)+dir*1000)/1001;
            }else{
                Q Y=root(E*S,2)+dir;
                cap=root(Y*P*P*S*S,3)+dir;
            }
            Q linear=e*cap;
            for(int idx:{int(u!=v),2}){
                Amount &r=dir?hi[idx]:lo[idx];
                r.rows++;r.labels+=n;r.live+=e>0;
                r.raw+=raw;r.paid+=min(raw,linear);r.cut+=linear<raw;
            }
        }
    }
    ifstream f(argv[2]);assert(f);
    string v;
    for(int i=0;i<5;i++)f>>v;
    U sj,sa,st,sc,sr;
    f>>sj>>sa>>st>>sc>>sr;
    assert(f&&sj==j&&sa==all&&st==total);
    getline(f,v);getline(f,v);
    for(int h:{0,1,2}){
        U a,b,c,d,q0,q1,v0,v1;
        f>>v>>a>>b>>c>>d>>q0>>q1>>v0>>v1;
        assert(f&&a==lo[h].rows&&b==lo[h].labels);
        assert(c==lo[h].live&&c==hi[h].live&&d==lo[h].cut&&d==hi[h].cut);
        assert(lo[h].raw*1000000000>=q0*S*EU&&hi[h].raw*1000000000<=q1*S*EL);
        assert(lo[h].paid*1000000000>=v0*S*EU&&hi[h].paid*1000000000<=v1*S*EL);
    }
    f>>v;assert(v=="PASS");
    cout<<j<<" "<<all<<" "<<total<<" "<<lo[2].rows<<" "<<lo[2].labels<<" "<<lo[2].cut<<" PASS\n";
}
