// Here: bash code/avgdata.sh 0 256
#include "packed.hpp"
#include <algorithm>
#include <iostream>
#include <iomanip>
#include <array>
#include <numeric>
#include <cmath>
using namespace packed;
using namespace std;
using U=Word;
using F=long double;
struct Row{
    U D,C,a,b,q;
    bool operator<(const Row& y)const{return D!=y.D?D<y.D:C>y.C;}
};
struct Tot{
    U rows=0,orders=0,repeat=0,large=0,peak=0;
    F plain=0,z2=0,z3=0,z5=0,z3rep=0,old=0;
    void add(U D,U q,U size,U saved,F A,F B,F B0){
        if(!size)return;
        F t=logl(D),f=expl(sqrtl(t*(logl(t)+logl(logl(t))-2-logl(2))/2));
        F w=(q<=31?4.L/3:1.L)/D;
        rows+=size;orders++;repeat+=size>1;large+=saved;
        peak=max(peak,size);
        plain+=A*w;z2+=A*w*(B/f)*(B/f);z3+=A*w*B/f;z5+=A*w*sqrtl(B/f);
        if(size>1)z3rep+=A*w*B/f;
        old+=B0*w*B0/f;
    }
    void print(U c,U q)const{
        cout<<c<<" "<<q<<" "<<rows<<" "<<orders<<" "<<repeat<<" "<<large<<" "<<peak<<" "
          <<plain<<" "<<z2<<" "<<z3<<" "<<z5<<" "<<z3rep<<" "<<old<<"\n";
    }
};
int main(int argc,char **argv){
    chk(argc==3);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);
    chk(0<=lo&&lo<hi&&hi<=256);
    Reader in(".work/rare"+to_string(lo)+"_"+to_string(hi)+".pack");
    chk(in.head.lo==border(lo)&&in.head.hi==border(hi));
    U tot=in.head.rows[packed::count];chk(tot<15000000);
    vector<Row> set;set.reserve(tot);
    for(int s=0;s<packed::count;s++){
        in.start(s);
        while(in.left){
            auto x=in.next();
            U C=gcd(x.a,x.b),D=x.p/2/C;
            chk(C>=33&&x.p==2*C*D+1&&D%x.q==0);
            if(D>300001)set.push_back({D,C,x.a/C,x.b/C,x.q});
        }
    }
    cout<<"all labels, D>300001 "<<tot<<" "<<set.size()<<"\n";
    sort(set.begin(),set.end());
    const U levels[3]={513,129,33},stops[3]={97,10000,1ull<<39};
    Tot groups[3][3];
    for(size_t i=0;i<set.size();){
        auto y=set[i];U D=y.D,q=y.q,r=D;
        while(r%q==0)r/=q;
        size_t j=i;F A=0,B=0,B0=0;U saved=0;
        for(int h=0;h<3;h++){
            for(;j<set.size()&&set[j].D==D&&set[j].C>=levels[h];j++){
                auto x=set[j];
                chk(x.q==q&&(j==i||set[j-1].C>x.C));
                U k=x.a*x.b,n=D/k,v=gcd(n,r),t=min(x.a,x.b);
                chk(k*n==D&&gcd(x.a,x.b)==1);
                U p=2*x.C*D+1;
                F R=max(1.L,min(F(t),F(v)/n+max(2.08L*cbrtl(F(D)*v/n/n),4.L*D/p))); // Both target types admitted.
                U u=16*t;
                if(__uint128_t(16)*k*k<=D)u=16;
                else{
                    U l=0;
                    while(l+1<u){
                        U b=(l+u)/2;
                        if(__uint128_t(b)*b*b*D>=__uint128_t(41*41*41)*k*k)u=b;
                        else l=b;
                    }
                }
                F L=min(R,F(u)/16),J=sqrtl(R*L);
                chk(R>=1&&L>=1&&R<=t);
                saved+=L+1.e-10L<t;
                A+=L;B+=J;B0+=t;
            }
            for(int s=0;s<3;s++)if(q<=stops[s])groups[h][s].add(D,q,j-i,saved,A,B,B0);
        }
        chk(j>i);i=j;
    }
    cout<<"min C, max top, labels, orders, repeated orders, L<t, peak, A sum, Z2, Z3, Z5, repeat Z3, t-only Z3\n";
    cout<<scientific<<setprecision(9);
    for(int i=0;i<3;i++)for(int s=0;s<3;s++)groups[i][s].print(levels[i],stops[s]);
}
