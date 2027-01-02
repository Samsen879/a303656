// HEURISTIC. Here: bash code/rangeprobe.sh 434112 200 2 0 8
#define RANGE_PROBE
#include "measured.cpp"
#include <fstream>
constexpr int NCUT=4,NL=11,NSLOT=22;
constexpr U bound[NCUT]={1,31,511,4095};
constexpr int lo[NL]={0,0,2,2,2,2,2,2,2,2,4};
constexpr int hi[NL]={1,3,2,3,4,5,6,7,8,9,7};
int interval(const Z&p){
    if(p<=(U(1)<<38))return -1;
    if(p<=(U(1)<<39))return 0;
    if(p<=(U(1)<<41))return 1;
    if(p<=(U(3)<<41))return 2;
    if(p<=(U(1)<<43))return 3;
    int b=mpz_sizeinbase(p.get_mpz_t(),2);
    return b<=64?4:b<=128?5:b<=226?6:b<=256?7:b<=512?8:b<=1024?9:-1;
}
struct Hit {
    U c,m;
    int bin,step;
    long double value;
};
struct Collect{
    U tests[NCUT]{},hits[NCUT]{},abnormal[NCUT]{},largest[NCUT]{};
    int logged[10]{};
    long double val[NL][NCUT]{},sq[NL][NCUT]{},peak[NL][NCUT]{};
    U accepted[NL][NCUT]{};
    int side(const Draw&x,int k,Hit*H,ostream&proof){
        const auto&D=x.n[k];
        if(D<=300001||mpz_sizeinbase(D.get_mpz_t(),2)>1024)return 0;
        int n=0;
        auto sample=[&](U c,U mult){
            Z p=2*c*D+1;
            int a=interval(p);
            if(a<0)return;
            int z=0;while(c>bound[z])++z;
            ++tests[z];
            auto G=certify(x,k,p);
            if(!G)return;
            insist(n<NSLOT&&2*c<D);
            if(proof.good()&&logged[a]<2){
                proof<<p<<" "<<D<<" "<<c<<" "<<G<<" "<<a;
                for(const auto&t:x.loc)if(t.e[k])proof<<" "<<t.l<<" "<<t.e[k];
                proof<<"\n";
                ++logged[a];
            }
            ++hits[z];abnormal[z]+=(G!=16);largest[z]=max(largest[z],c);
            H[n++]={c,mult,a,z,G.get_d()/16.};
        };
        sample(1,1);
        for(int e=1;e<12;e++){
            U count=U(1)<<(e-1),r=min<U>(count,2),m=count/r;
            for(U i=0;i<r;i++)sample((U(1)<<e)+2*(i*m+(gen()&(m-1)))+1,m);
        }
        return n;
    }
    void add(const Hit&a,const Hit&b,bool pair,long double w){
        auto v=w*a.value*b.value*a.m*(pair?b.m:1);
        insist(isfinite(v)&&v>0);
        for(int l=0;l<NL;l++){
            if(min(a.bin,b.bin)<lo[l]||max(a.bin,b.bin)>hi[l])continue;
            for(int p=max(a.step,b.step);p<NCUT;p++){
                ++accepted[l][p];val[l][p]+=v;peak[l][p]=max(peak[l][p],v);
                sq[l][p]+=v*v;
            }
        }
    }
    void run(const Dist&f,U n,ostream&proof){
        Draw x;Hit a[NSLOT],b[NSLOT];
        for(U i=0;i<n;i++){
            x.sample(f);
            if(x.n[0]<=300001||(f.pair&&x.n[1]<=300001))continue;
            int s=side(x,0,a,proof);
            if(!s)continue;
            long double w=f.tops.back()*expl(-static_cast<long double>(f.power)*x.logs);
            if(f.pair){
                int t=side(x,1,b,proof);
                bool same=x.n[0]==x.n[1];
                for(int l=0;l<s;l++)for(int m=0;m<t;m++){
                    if(same&&a[l].c==b[m].c)continue;
                    add(a[l],b[m],true,w);
                }
            }else for(int l=0;l<s;l++)add(a[l],a[l],false,w);
        }
    }
    void write(int band,int off,int batch,U n)const{
        for(int k=0;k<NCUT;k++){
            cout<<"stat,"<<band<<","<<off<<","<<batch<<","<<n<<","<<bound[k]<<","
                <<tests[k]<<","<<hits[k]<<","<<abnormal[k]<<","<<largest[k]<<"\n";
            for(int l=0;l<NL;l++)cout<<"sum,"<<band<<","<<off<<","<<batch<<","<<n<<","<<bound[k]
                <<","<<l<<","<<accepted[l][k]<<","<<val[l][k]/n<<","<<peak[l][k]/n<<","<<sq[l][k]/n/n<<"\n";
        }
    }
};
#ifndef DIAGPROBE
int main(int argc,char**argv){
    insist(argc==7);
    U seed=stoull(argv[1]),scale=stoull(argv[2]);
    int groups=stoi(argv[3]),first=stoi(argv[4]),last=stoi(argv[5]);
    insist(0<=first&&first<=last&&last<=8&&scale>=100&&scale<=1000000&&groups>=2&&groups<=64);
    ofstream proof(argv[6]);
    insist(proof.good());
    I Q=last==8?100000000:last==7?10000000:1000000;
    vector<I> ps;vector<bool> composite(Q+1);
    for(I l=3;l<=Q;l+=2)if(!composite[l]){
        ps.push_back(l);
        if(l<=Q/l)for(I i=l*l;i<=Q;i+=2*l)composite[i]=true;
        if(l<=47)sieveprod*=l;
    }
    insist(sieveprod==307444891294245705ull);
    const int sizes[2][9]={{1,4,5,7,3,1,1,1,1},{1,4,7,25,33,20,9,4,2}};
    cout<<setprecision(18);
    for(int k=first;k<=last;k++)for(int off=0;off<=1;off++){
        Dist f(k,off,ps);U n=sizes[off][k]*scale;
        for(int i=0;i<groups;i++){
            gen.seed(seed+1000*i+2*k+off);
            Collect b;b.run(f,n,proof);b.write(k,off,i,n);
        }
        cerr<<"band "<<k<<" pair "<<off<<" n "<<n*groups<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<"\n";
        cout.flush();
    }
    proof.close();insist(proof.good());
}
#endif
