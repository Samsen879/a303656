// From here: bash code/firsteight.sh 50 12 48
// Parity 10 only. Pay for all initial divisors, retaining 5 through 23 in the mask.
#define MARK_TABLES
#define PAIRWEIGHT
#define SHARE_CROSS
#define SIGN10 7
#define BETAMAX 550
#include "twomarks.cpp"

namespace eight{
constexpr int base[]={3,5,7,11,13,17,19,23};
constexpr int m0=8;
int bits=48,pow0[m0],table[128];
U mass0=1;
struct Row{
    U value;int mask;
    bool operator<(const Row& r)const{return value<r.value;}
};
using Vec=vector<Row>;
Vec raw;
vector<pair<int,int>> rec;
U entries=0,active=0;
void initial_sum(int j,U x,U factor){
    if(j<m0){
        U p=base[j];
        for(int e=0;x<=(U(1)<<bits);e++,x*=p){
            pow0[j]=e;
            initial_sum(j+1,x,factor*(e?4*(p-1):3*p-4));
        }
        return;
    }
    ++cases;
    U cnt=1;
    for(auto e:pow0)cnt*=e+1;
    visits+=cnt;peak=max(peak,cnt);
    Z den=Z(mass0)*x;
    covered+=Y*factor*cnt/den;
    if(!pow0[0])return;
    ++active;
    raw.clear();rec.clear();
    U t=1;
    for(int e=1;e<=pow0[0];e++){
        t*=3;raw.push_back({t,0});
    }
    for(int i=1;i<m0;i++){
        U mul=1;int old=int(raw.size());
        for(int e=1;e<=pow0[i];e++){
            mul*=base[i];
            for(int k=0;k<old;k++)
                raw.push_back({raw[k].value*mul,raw[k].mask|(1<<(i-1))});
        }
    }
    sort(raw.begin(),raw.end());
    int n=int(raw.size());
    check(n>0&&n<=8192&&n*(1+pow0[0])==int(cnt)*pow0[0]&&raw.back().value==x);
    entries+=n;
    for(auto d:raw)rec.emplace_back(length(d.value),table[d.mask]);
    int m=floorlog(n);
    pairinit(rec,2,m,(2<<m)-n,2*(n-(1<<m)),den,factor);
}
void load_table(){
#ifdef SLOPE
    ifstream f("code/receipts/slopebeta.txt");string line;getline(f,line);
#else
    ifstream f("code/receipts/eightbeta.txt");
#endif
    for(int i=0;i<128;i++){
        int b,t;
        f>>t>>b;
        check(bool(f)&&t==i&&b>=0&&b<=cap);
        table[i]=b;
    }
}
}
int main(int argc,char**argv){
    check(argc==4||argc==5);
    J=stoi(argv[1]);u=stoi(argv[2]);start=101;
    depth_pair=4;tiny=argc==5;
    eight::bits=stoi(argv[3]);
    check(J>=24&&J<=120&&u>0&&u<=16&&J*u<=600);
    check(eight::bits>=14&&eight::bits<=52);
    N=u*J;L=N+1;A=L*L;
    thresholds();load();eight::load_table();
    auto ps=primes();
    check(ps[0].lo==17&&ps[1].lo==19&&ps[2].lo==23&&ps[3].lo==29);
    ps.erase(ps.begin(),ps.begin()+3);
#ifdef BOOST
    cout<<"bonus ";
#elif defined(SLOPE)
    cout<<"steep ";
#else
    cout<<"eight ";
#endif
    cout<<J<<" "<<u<<" "<<eight::bits<<" "<<tiny<<" "<<M<<" "<<S<<" "<<T<<" "<<ps.size()<<"\n";
    testgain();
    W.resize(A*(M+1));H1=G=W;
    for(auto&g:ps)cout<<"group "<<g.lo<<" "<<g.hi<<" "<<g.b<<" "<<g.count<<" "<<g.sum<<"\n";
    run(ps,0);
#ifdef BOOST
    for(int h=0;h<3;h++)check(answer[h]==answer[h+3]);
#endif
    for(int h=0;h<=2;h++){
        for(int m:{0,3,8,16,21,23})for(auto [i,j]:{pair{0,N},pair{0,0},pair{N/2,N/4},pair{N,N}})
            cout<<"root "<<h<<" "<<m<<" "<<i<<" "<<j<<" "<<answer[h][m*A+i*L+j]<<"\n";
    }
    cerr<<"begin initial cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    F total=1;
    for(auto p:eight::base){total*=1+frac(4,3*(p-1));eight::mass0*=3*p;}
    eight::initial_sum(0,1,1);
    Z missing=ceilz(total.get_num()*Y,total.get_den())-covered;
    check(missing>0);
    U tail=*max_element(answer[0].begin(),answer[0].end());
    cout<<"initial "<<cases<<" "<<visits<<" "<<peak<<" "<<covered<<" "<<missing<<" "<<tail<<"\n";
    cout<<"use "<<eight::active<<" "<<eight::entries<<" "<<changes<<" "<<auxsteps<<"\n";
    cout<<"upper 2 "<<paid[2]<<" "<<(paid[2]+ceilz(missing*tail,S))<<"\n";
    cout<<"fixed 2 "<<equalprice[2]<<"\n";
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
