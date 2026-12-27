// From here: g++ -std=c++17 -Wall -Wextra -O3 code/polarprobe.cpp -o .work/polarprobe
#define BRIDGE_DIRECTION_ONLY
#define BRIDGE_POLAR
#include "orient.cpp"
#include <map>
int main(){
    U q,n;
    while(cin>>q>>n){
        map<U,orient::Focus> bins;
        U R=0,single=0,plain=0;
        while(n--){
            U b,x,r,eligible;
            chk(bool(cin>>b>>x>>r>>eligible));
            chk(eligible<=1&&b<(U(1)<<48));
            add(R,r);add(single,r/(1+b%17));
            if(x<=r)continue;
            x-=r;
            add(plain,x);
            U k=orient::pack(b,x,r,eligible);
            chk((k&orient::keymask)==b&&(k>>63)==eligible);
            bins[b].insert(x,orient::unpack(k,x),k>>63);
        }
        orient::Polar engine; B ss=0;
        for(auto& f:bins){
            engine.angle(f.second);
            ss=orient::sum(ss,B(f.second.x)*f.second.x);
        }
        U old=orient::root(ss),v=engine.value(old);
        chk(v<=old);
        add(v,R);
        U w=engine.discount(v,R,q);
        U z=engine.single_bound(w,R,single,q,plain,ss);
        chk(z<=w);
        cout<<old<<' '<<v<<' '<<w<<' '<<z<<'\n';
    }
    chk(cin.eof());
}
