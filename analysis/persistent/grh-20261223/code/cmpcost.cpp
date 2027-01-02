// From here: bash code/cmpcost.sh 1
#define BRIDGE_43
#define BRIDGE_FUSED
#define BRIDGE_FRAMES
#define BRIDGE_LOW 8
#define BRIDGE_SHARED_ONLY
#include "cost39.cpp"
#include <cmath>
constexpr U scale=1<<12;
inline B cube(U a){return B(a)*a*a;}
inline U croot(B t){
    U q=U(cbrtl((long double)t));
    chk(q<(1ull<<41));
    while(cube(q)>t)--q;
    while(cube(q+1)<=t)++q;
    chk(cube(q)<=t&&cube(q+1)>t);
    return q;
}
inline U small(U d,U x){
    x=min(x,d/x);
    chk(x<1ull<<21);
    return croot((B(x)*x*x*x<<36)/d);
}
struct Cost {
    Big all,self,first;
    void show()const{cout<<' '<<all.str()<<' '<<self.str()<<' '<<first.str();}
};
struct Cell{U d,j,w[3]{};};
struct Sum{
    int bits;
    vector<I> slots;
    vector<Cell> data;
    Work core;
    U top=0,rows=0,visits=0,high=0,changed=0;
    Cost cc[3];
    Sum(int bits):bits(bits),slots(SMALL+(1u<<bits)),core(10){
        data.reserve((1u<<bits)*3/4);
    }
    inline Cell& get(const Div& v){
        I i=v.d<SMALL?v.d:SMALL+I(v.d*0x9e3779b97f4a7c15ULL>>(64-bits));
        while(I k=slots[i]){
            auto& c=data[k-1];
            if(c.d==v.d){chk(c.j==v.j);return c;}
            chk(i>=SMALL);
            if(++i==slots.size())i=SMALL;
        }
        chk(data.size()<(1u<<bits)*3/4&&v.j&&v.j<=v.d*J);
        data.push_back({v.d,v.j,{}});
        slots[i]=data.size();
        return data.back();
    }
    void finish(){
        if(!top)return;
        for(const auto&v:data)for(int i=0;i<3;i++)cc[i].all.term(v.j,v.w[i],v.w[i]);
        cout<<top<<' '<<rows<<' '<<visits<<' '<<data.size()<<' '<<high<<' '<<changed;
        for(int i=0;i<3;i++){cc[i].show();cc[i]=Cost();}
        cout<<endl;
        top=rows=visits=high=changed=0;
        data.clear();fill(slots.begin(),slots.end(),0);
    }
    void see(const Entry&e){
        if(e.q!=top){chk(top<e.q);finish();top=e.q;}
        if(e.q<=7)cerr<<"prime "<<e.p<<'\n';
        U m=e.p/2,C=gcd(e.a,e.b),D=m/C;
        chk(e.p%4==3&&m>=1ull<<40&&m<1ull<<42&&C&&m%e.a==0&&m%e.b==0);
        U a=e.a/C,b=e.b/C,r=D;
        chk(D>300001&&D%top==0&&B(a)*b<=D&&D%(a*b)==0);
        do{r/=top;}while(r%top==0);
        U Q=D/r;
        core.divisors(r,1);
        U L=croot(B(D)<<36);
        auto share=[&](U u,bool above){
            U l=small(D,u);
            return B(u)*u<=D?l+U(above):2*(L+U(above))-l-U(!above);
        };
        U t[3]={gamma16(D,a*b,m/min(e.a,e.b))*2*scale,0,0};
        t[1]=32*scale+41*(share(a,false)+share(b,false));
        t[2]=32*scale+41*(share(a,true)+share(b,true));
        chk(t[2]<(1ull<<34)&&t[2]>=max(t[0],t[1]));
        U den=32*scale*core.den;
        U w[3];
        U j=fit((B(r)*J*core.den)>>core.num);
        chk((B(j)<<core.num)==B(r)*J*core.den&&j<=r*J);
        for(int i=0;i<3;i++){
            B y=(S<<core.num)*t[i],d=B(den)*D;
            w[i]=fit((y+(i==1?0:d-1))/d);
            cc[i].self.term(j,w[i],w[i]);
            cc[i].first.part(0,((B(w[i])<<32)+(i==1?0:Q-1))/Q);
        }
        chk(w[0]&&w[1]&&w[2]>=max(w[0],w[1]));
        for(int j=0;j<core.n;j++){
            auto& c=get(core.ds[j]);
            for(int k=0;k<3;k++)add(c.w[k],w[k]);
        }
        visits+=core.n;++rows;high+=t[0]>32*scale;changed+=t[1]>t[0];
    }
};
int main(int argc,char**argv){
    chk(argc==4);
    int s=stoi(argv[1]),i=stoi(argv[2]),k=stoi(argv[3]);
    chk(s>=0&&s<8&&i>=0&&i<k&&k<=64);
    const auto start=chrono::steady_clock::now();
    Blocks blocks(4096,".work/lo",1024);init();
    Sum h(s<=1?18:s==2?22:s<=3?24:25);
    U n=blocks.range(s,s+1,[&](int j,const Entry& e){
        chk(j==s);
        if((e.q/2)%k==U(i))h.see(e);
    });
    h.finish();
    cout<<"end "<<s<<' '<<i<<' '<<k<<' '<<n<<endl;
    rusage r{};chk(!getrusage(RUSAGE_SELF,&r));
    cerr<<"CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "
        <<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" peak KiB "<<r.ru_maxrss<<'\n';
}
