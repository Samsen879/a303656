#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using Z = mpz_class;
constexpr int L=8721, cap=34885;
struct Row { int d,k; Z phi,w; };
std::vector<Row> rows, menu;
Z power3[cap+1], target;
bool direct;
long leaves=0, tested=0, half=0, both=0;

void visit(size_t i,int u,int v,const Z& P,const Z& Q) {
    if(i==menu.size()) {
        ++leaves;
        int t=2-u+v;
        if(t==0 || std::max(u,v+2)>cap) return;
        ++tested;
        Z X=P,Y=Q;
        if(t>0) X*=power3[t]; else Y*=power3[-t];
        if(direct) {
            Z r=abs(X*X-Y*Y)/2;
            both+=mpz_divisible_p(target.get_mpz_t(),r.get_mpz_t())!=0;
        } else {
            Z f=(X+Y)/2,g=abs(X-Y)/2;
            if(mpz_divisible_p(target.get_mpz_t(),f.get_mpz_t())) {
                ++half;
                both+=mpz_divisible_p(target.get_mpz_t(),g.get_mpz_t())!=0;
            }
        }
        return;
    }
    auto &a=menu[i];
    visit(i+1,u,v,P,Q);
    if(u+a.k<=cap) visit(i+1,u+a.k,v,P*a.w,Q);
    if(v+a.k<=cap) visit(i+1,u,v+a.k,P,Q*a.w);
}

int main(int argc,char** argv) {
    assert(argc==3);
    std::string side=argv[1], kernel=argv[2];
    assert(side=="same" || side=="absent");
    assert(kernel=="split" || kernel=="direct");
    direct=kernel=="direct";
    for(int d=1;d<=L;++d) if(L%d==0) {
        int k=0;
        for(int j=1;j<=d;++j) if(std::gcd(j,d)==1) k+=8;
        Z f;
        mpz_ui_pow_ui(f.get_mpz_t(),3,8*d);
        ++f;
        for(auto &a:rows) if(d%a.d==0) {
            assert(f%a.phi==0);
            f/=a.phi;
        }
        rows.push_back({d,k,f,d==1?f/2:f});
    }
    mpz_ui_pow_ui(target.get_mpz_t(),3,8*L);
    target=(target-1)/(direct?2:4);
    power3[0]=1;
    for(int i=1;i<=cap;++i) power3[i]=3*power3[i-1];
    Z P=1;
    int u=0;
    for(auto &a:rows) {
        if(a.d==1 || (a.d==17 && side=="same")) {
            P*=a.w;
            u+=a.k;
        } else if(a.d!=17 && a.k<=cap) menu.push_back(a);
    }
    assert(menu.size()==13);
    std::reverse(menu.begin(),menu.end());
    visit(0,u,0,P,Z(1));
    std::cout<<leaves<<" "<<tested<<" "<<(direct?-1:half)<<" "<<both<<"\n";
}
