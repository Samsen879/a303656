// Here: bash code/rangesquare.sh 3072 2 0 1
// (1609), q<1001. Keep each of the six subintervals as a separate weight.
#define BRIDGE_43
#define BRIDGE_FUSED
#define BRIDGE_FRAMES
#define BRIDGE_LOW 8
#define BRIDGE_SHARED_ONLY
#include "cost39.cpp"
#ifdef AXIS_COUPON
#include "axiscoupon.hpp"
#endif
constexpr int L=6;
struct VectorCell { U d,j,w[L]; };
struct Cut { I id,i; U cap; };
struct Data{
    Big grid[L][L],remove[L][L],diag[L],hiDiag[L];
    U labels[L]{},high[L]{},visits[L]{},special[L]{},largest[L]{};
    U groups=0,maxUnique=0,maxStore=0,hiVisits=0;
    void show(int n)const{
        cout<<"summary,"<<groups<<','<<maxUnique<<','<<maxStore<<','<<hiVisits<<'\n';
        for(int l=0;l<n;l++){
            cout<<"group,"<<l<<','<<labels[l]<<','<<visits[l]<<','<<special[l]<<','
                <<high[l]<<','<<largest[l]<<','<<diag[l].str()<<','<<hiDiag[l].str()<<'\n';
            for(int m=0;m<=l;m++)
                cout<<"cell,"<<l<<','<<m<<','<<grid[l][m].str()<<','<<remove[l][m].str()<<'\n';
        }
    }
};
struct Map{
    int bits,n;
    vector<I> slots;
    vector<VectorCell> values;
    vector<Cut> hi;
    Work core;
    Data z;
#ifdef AXIS_COUPON
    AxisCoupon coupons;
#endif
    U top=0;
    Map(int b,int n_):bits(b),n(n_),slots(SMALL+(1u<<bits)),core(10){
        values.reserve((1u<<bits)*7/8);
    }
    inline I get(Div v){
        I a=v.d<SMALL?I(v.d):SMALL+I((v.d*0x9e3779b97f4a7c15ULL)>>(64-bits));
        while(I k=slots[a]){
            if(values[k-1].d==v.d)return k-1;
            chk(a>=SMALL);
            if(++a==slots.size())a=SMALL;
        }
        chk(values.size()<(1u<<bits)*7/8&&v.j&&v.j<=v.d*J);
        values.push_back({v.d,v.j,{}});
        slots[a]=I(values.size());
        return slots[a]-1;
    }
    void finish(){
        if(!top)return;
        for(const auto&v:values)for(int l=0;l<n;l++)if(v.w[l])
            for(int m=0;m<=l;m++)if(v.w[m])z.grid[l][m].term(v.j,v.w[l],v.w[m]);
#ifdef AXIS_COUPON
        coupons.finish(*this);
#endif
        for(auto t:hi){
            auto &v=values[t.id];I l=t.i;
            chk(v.w[l]>=t.cap);
            z.remove[l][l].term(v.j,t.cap,v.w[l]);
            v.w[l]-=t.cap;
            for(int m=0;m<n;m++)if(v.w[m])
                z.remove[max<int>(l,m)][min<int>(l,m)].term(v.j,t.cap,v.w[m]);
        }
        z.maxUnique=max<U>(z.maxUnique,values.size());
        z.maxStore=max<U>(z.maxStore,hi.size());z.hiVisits+=hi.size();
        ++z.groups;
        top=0;values.clear();hi.clear();fill(slots.begin(),slots.end(),0);
    }
    void see(const Entry&e){
        if(top!=e.q){chk(top<e.q);finish();top=e.q;}
        chk(e.p%4==3&&e.a&&e.b&&e.p/2%e.a==0&&e.p/2%e.b==0&&e.q<1001);
        U M=e.p/2,C=gcd(e.a,e.b),D=M/C,H=M/min(e.a,e.b);
        U k=(e.a/C)*(e.b/C);chk(k&&D>300001&&D%k==0&&D%H==0&&D%e.q==0);
        U r=D;
        do{r/=e.q;}while(r%e.q==0);
        core.divisors(r,1);
        U t=gamma16(D,k,H);chk(16<=t&&t<=16*(D/H));
        U den=16*core.den*D;
        U w=fit(((S<<core.num)*t+den-1)/den);
#ifdef AXIS_COUPON
        if(t>16)coupons.push(r,M/e.a,M/e.b,D,w,fit(((S<<core.num)*16+den-1)/den),t);
#endif
        I l=I((e.p>>40)-2);chk(l<unsigned(n)&&w);
        z.labels[l]++;z.high[l]+=C>4095;z.visits[l]+=core.n;z.special[l]+=t!=16;
        z.largest[l]=max(z.largest[l],C);
        U diag=(J>>core.num)*r*core.den;
        chk(diag&&diag<=J*r);
        z.diag[l].term(diag,w,w);
        if(C>4095)z.hiDiag[l].term(diag,w,w);
        for(int a=0;a<core.n;a++){
            I v=get(core.ds[a]);add(values[v].w[l],w);
            if(C>4095)hi.push_back({v,l,w});
        }
    }
};
int main(int argc,char**argv){
#ifdef AXIS_COUPON
    chk(argc==6);
#else
    chk(argc==5);
#endif
    int end=stoi(argv[1]),s=stoi(argv[2]),part=stoi(argv[3]),parts=stoi(argv[4]);
    chk(1536<=end&&end<=4096&&end%512==0&&0<=s&&s<8&&0<=part&&part<parts&&parts<=64);
    rlimit lim{3400ull<<20,3400ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    const auto start=chrono::steady_clock::now();
    Blocks blocks(end,".work/lo",1024);
    init();
    int bits=s<=1?19:s==2?23:25;
    Map m(bits,end/512-2);
    cout<<"square,"<<end<<','<<s<<','<<part<<','<<parts<<'\n';
    U full=blocks.range(s,s+1,[&](int j,const Entry&e){
        chk(j==s);
        if((e.q/2)%parts!=U(part))return;
        if(m.top&&m.top!=e.q)
            cerr<<"q "<<m.top<<" distinct "<<m.values.size()<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<'\n';
        m.see(e);
    });
    m.finish();
    cout<<"full,"<<full<<'\n';m.z.show(m.n);
#ifdef AXIS_COUPON
    m.coupons.report(argv[5]);
#endif
    rusage r{};chk(!getrusage(RUSAGE_SELF,&r));
    cerr<<"CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" peak KiB "<<r.ru_maxrss<<'\n';
}
