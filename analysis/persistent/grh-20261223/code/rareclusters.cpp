// From here: bash code/rareclusters.sh 0 256
#include "packed.hpp"
#include <chrono>
#include <array>
#include <numeric>
#include <iostream>
#include <map>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using U=Word;
struct Label{
    U d,c,q,a,b;
    bool operator<(const Label& t)const{
        return d!=t.d?d<t.d:c>t.c;
    }
};
struct Counter{
    U labels=0,orders=0,pairs=0,peak=0,first=0,small=0,med=0,over=0;
    void add(U d,U q,U n){
        chk(n<20000000);
        labels+=n;orders++;pairs+=n*(n-1)/2;
        if(n>peak){peak=n;first=d;}
        if(q<=97)small+=n;
        else if(q<=10000)med+=n;
        if(n>1)over+=n;
    }
    void print(int b){
        cout<<"cluster,"<<b<<','<<labels<<','<<orders<<','<<pairs<<','<<peak<<','<<first
            <<','<<small<<','<<med<<','<<over<<'\n';
    }
};
int main(int argc,char**argv){
    chk(argc==3);
    int begin=stoi(argv[1]),end=stoi(argv[2]);
    chk(0<=begin&&begin<end&&end<=256);
    Reader in(".work/rare"+to_string(begin)+"_"+to_string(end)+".pack");
    chk(in.head.lo==border(begin)&&in.head.hi==border(end));
    U tot=in.head.rows[packed::count];chk(tot<15000000);
    vector<Label> set;
    set.reserve(tot);
    for(int i=0;i<packed::count;i++){
        in.start(i);
        while(in.left){
            auto x=in.next();U c=gcd(x.a,x.b),d=x.p/2/c;
            chk(c>31&&x.p==2*c*d+1&&d%x.q==0);
            set.push_back({d,c,x.q,x.a,x.b});
        }
    }
    chk(set.size()==tot);
    sort(set.begin(),set.end());
    array<Counter,40> stat{};
    for(size_t i=0;i<tot;){
        auto &y=set[i];
        size_t j=i;
        for(;j<tot&&set[j].d==y.d;j++){
            auto &x=set[j];
            chk(x.q==y.q&&(j==i||x.c<set[j-1].c));
            if(x.c>511)cout<<"hit,"<<x.d<<','<<x.c<<','<<x.q<<','<<x.a<<','<<x.b<<'\n';
        }
        size_t k=i;
        for(int b=63-__builtin_clzll(y.c);b>=5;b--){
            while(k<j&&set[k].c>(U(1)<<b))k++;
            chk(k>i);
            stat[b].add(y.d,y.q,k-i);
        }
        i=j;
    }
    chk(stat[5].labels==tot);
    for(int b=5;b<40;b++)if(stat[b].orders)stat[b].print(b);
}
