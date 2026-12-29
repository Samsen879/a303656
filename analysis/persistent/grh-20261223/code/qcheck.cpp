// Here: bash code/qcheck.sh
#include "packed.hpp"
#include <numeric>
#include <iostream>
#include <array>
using namespace std;
using namespace packed;
using T=__uint128_t;
int main(int argc,char **argv){
    chk(argc==2);int stop=stoi(argv[1]);chk(stop==5||stop==6);
    Word q,p,c,d;
    vector<array<Word,4>> lhs,rhs;
    while(cin>>p>>q>>c>>d)lhs.push_back({p,q,c,d});
    string end;cin.clear();chk((cin>>end)&&end=="stats");
    Word all=0,tiny=0,big=0;
    for(int i=4;i<stop;i++){
      Reader S(path(".work/p",i));
      chk(S.head.lo==border(i)&&S.head.hi==border(i+1));
      S.start(11);
      while(S.left){
        auto e=S.next();q=e.q;p=e.p;
        if(q>=3200)break;
        chk(q>=3001);
        ++all;
        c=gcd(e.a,e.b);d=(p/2)/c;chk(d*c==p/2);
        Word n=c;
        for(Word f=3;f<=q&&f*f<=n;f+=2)
            while(n%f==0)n/=f;
        if(n>q){++big;continue;}
        if(T(d)*d<=p){++tiny;continue;}
        rhs.push_back({p,q,c,d});
      }
    }
    sort(lhs.begin(),lhs.end());sort(rhs.begin(),rhs.end());
    chk(lhs==rhs&&lhs.size()==(stop==5?125311:245313));
    cout<<"pack "<<all<<" big "<<big<<" small "<<tiny<<" match "<<lhs.size()<<" PASS\n";
}
