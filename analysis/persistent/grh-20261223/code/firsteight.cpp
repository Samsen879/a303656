// From here: bash code/firsteight.sh 50 12 48
// Default 10, MANY for 01 and 11. Retain every initial sieve coordinate.
#define MARK_TABLES
#define PAIRWEIGHT
#define SHARE_CROSS
#define SIGN10 7
#ifndef BETAMAX
#define BETAMAX 550
#endif
#include "twomarks.cpp"
#ifdef HALFGRID
#if defined(SAVE_PRELIMINARY) || defined(LOAD_PRELIMINARY)
#include <zlib.h>
#include <fstream>
#endif
#include "halfgrid.hpp"
#endif

namespace eight{
constexpr int base[]={3,5,7,11,13,17,19,23};
constexpr int m0=8;
int bits=48,pow0[m0],table[128];
U mass0=1;
#ifdef FIVEGATE
Z gatepaid[7][4][2],gatecov[7][4][2];
#endif
struct Row{
    U value;int mask;
    bool operator<(const Row& r)const{return value<r.value;}
};
using Vec=vector<Row>;
Vec raw;
vector<pair<int,int>> rec;
#ifdef MANY
U entries[4],active[4],allocs[4];
int allcoef[4][256];
#ifdef FILTER3
Z bare[4],mass_bare;
U count_bare;
#endif
#else
U entries=0,active=0;
#endif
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
#ifdef FIVEGATE
    int g3=min(6,pow0[0]),g5=min(3,pow0[1]),g7=pow0[2]>0;
    gatecov[g3][g5][g7]+=Y*factor*cnt/den;
#endif
#ifdef MANY
#ifdef FILTER3
    if(!pow0[0]){mass_bare+=Y*factor*cnt/den;++count_bare;}
#endif
    raw.clear();raw.push_back({1,0});
    for(int i=0;i<m0;i++){
        U mul=1;int old=int(raw.size());
        for(int e=1;e<=pow0[i];e++){
            mul*=base[i];
            for(int k=0;k<old;k++)
                raw.push_back({raw[k].value*mul,raw[k].mask|(1<<i)});
        }
    }
    sort(raw.begin(),raw.end());
    check(raw.size()==cnt&&cnt<=8192&&raw.back().value==x);
    for(int c:{1,3}){
        rec.clear();
        for(auto d:raw){
            int b=allcoef[c][d.mask];
            if(b>=0)rec.emplace_back(length(d.value),b);
        }
        int n=int(rec.size());
        check(n>0);active[c]++;entries[c]+=n;
        int m=floorlog(n);
        U z=auxsteps;
#ifdef FILTER3
        Z before=paid[c];
#endif
        pairinit(rec,c,m,(2<<m)-n,2*(n-(1<<m)),den,factor);
#ifdef FILTER3
        if(!pow0[0])bare[c]+=paid[c]-before;
#endif
        allocs[c]+=auxsteps-z;
    }
#else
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
#ifdef COUPLE
    for(auto d:raw)rec.emplace_back(length(d.value),d.mask);
#else
    for(auto d:raw)rec.emplace_back(length(d.value),table[d.mask]);
#endif
    int m=floorlog(n);
#ifdef FIVEGATE
    Z subtotal=paid[2];
#endif
    pairinit(rec,2,m,(2<<m)-n,2*(n-(1<<m)),den,factor);
#ifdef FIVEGATE
    gatepaid[g3][g5][g7]+=paid[2]-subtotal;
#ifdef HALFGRID
    halfgrid::paidmix[g3][g5][g7]+=halfgrid::improved_cost(rec,m,den,factor,paid[2]-subtotal);
#endif
#endif
#endif
}
void load_table(){
#ifdef MANY
    ifstream f("code/receipts/multibeta.txt");string line;getline(f,line);
    for(int i=0;i<256;i++){
        int t,b,v;f>>t>>b>>v;check(bool(f)&&i==t);
        check(b>=-1&&b<=cap&&v>=-1&&v<=cap);
        check((b>=0)==!(i&2)&&(v>=0)==((i&3)!=2));
        allcoef[1][i]=b;allcoef[3][i]=v;
    }
#else
#ifdef SLOPE
#ifdef SHIFTCRT
    ifstream f("code/receipts/offset.txt");string line;getline(f,line);
#else
    ifstream f("code/receipts/slopebeta.txt");string line;getline(f,line);
#endif
#else
    ifstream f("code/receipts/eightbeta.txt");
#endif
    for(int i=0;i<128;i++){
        int b,t;
        f>>t>>b;
        check(bool(f)&&t==i&&b>=0&&b<=cap);
        table[i]=b;
#ifdef COUPLE
        coeffs[i]=b;
#endif
    }
#endif
}
}
int main(int argc,char**argv){
    check(argc==4||argc==5);
    J=stoi(argv[1]);u=stoi(argv[2]);start=101;
    depth_pair=4;tiny=argc==5;
    eight::bits=stoi(argv[3]);
#ifdef SHIFTCRT
    check(J>=24&&J<=60&&u>0&&u<=20&&J*u<=820);
#else
    check(J>=24&&J<=120&&u>0&&u<=16&&J*u<=600);
#endif
    check(eight::bits>=14&&eight::bits<=52);
#ifdef SHIFTCRT
    need=u*J+1;
    Z power;mpz_ui_pow_ui(power.get_mpz_t(),101,u);
    N=need-int(mpz_sizeinbase(power.get_mpz_t(),2));
    L=N+1;A=L*L;check(N>0&&N<=700);
#else
    N=u*J;L=N+1;A=L*L;
#endif
    thresholds();load();eight::load_table();
    auto ps=primes();
    check(ps[0].lo==17&&ps[1].lo==19&&ps[2].lo==23&&ps[3].lo==29);
    ps.erase(ps.begin(),ps.begin()+3);
#ifdef RECTANGLE
    cout<<"rect"<<CLONEGAP<<" ";
#elif defined(CLONEGAP)
    cout<<"clone"<<CLONEGAP<<" ";
#elif defined(OLDSHIFT)
    cout<<"combined_old ";
#elif defined(SHIFTCRT)
    cout<<"combined_shift ";
#elif defined(COMBINED)
    cout<<"combined ";
#elif defined(COUPLE)
    cout<<"couple ";
#elif defined(MANY) && defined(TANGENT)
    cout<<"manyline ";
#elif defined(TANGENT)
    cout<<"tangent"<<TANGENT<<" ";
#elif defined(MANY)
    cout<<"many ";
#elif defined(BOOST)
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
#ifdef HALFGRID
    halfgrid::preliminary(ps);
#ifdef SAVE_PRELIMINARY
    return 0;
#endif
#endif
    run(ps,0);
#ifdef CLONEGAP
    cerr<<"selected "<<selected<<endl;
    cout<<"selected "<<selected<<endl;
#endif
#ifdef BOOST
    for(int h=0;h<vertices;h++)check(answer[h]==answer[h+vertices]);
#endif
    for(int h=0;h<min(4,colors==6?3:colors);h++){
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
#ifdef MANY
    check(eight::allocs[1]+eight::allocs[3]==auxsteps);
#ifdef FILTER3
    check(eight::bare[1]==eight::bare[3]&&eight::bare[1]>0);
    cout<<"subset "<<eight::count_bare<<" "<<eight::mass_bare<<" "<<eight::bare[1]<<"\n";
#endif
    for(int c:{1,3}){
        cout<<"use "<<c<<" "<<eight::active[c]<<" "<<eight::entries[c]<<" "<<changes<<" "<<eight::allocs[c]<<"\n";
        cout<<"upper "<<c<<" "<<paid[c]<<" "<<(paid[c]+ceilz(missing*tail,S))<<"\n";
        cout<<"fixed "<<c<<" "<<equalprice[c]<<"\n";
    }
#else
    cout<<"use "<<eight::active<<" "<<eight::entries<<" "<<changes<<" "<<auxsteps<<"\n";
    cout<<"upper 2 "<<paid[2]<<" "<<(paid[2]+ceilz(missing*tail,S))<<"\n";
    cout<<"fixed 2 "<<equalprice[2]<<"\n";
#ifdef FIVEGATE
    for(int t=0;t<=6;t++)for(int v=0;v<=3;v++)for(int w=0;w<=1;w++){
        cout<<"gate "<<t<<" "<<v<<" "<<w<<" "<<eight::gatecov[t][v][w]
            <<" "<<eight::gatepaid[t][v][w]<<"\n";
    }
#endif
#endif
#ifdef HALFGRID
    halfgrid::results();
#endif
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
