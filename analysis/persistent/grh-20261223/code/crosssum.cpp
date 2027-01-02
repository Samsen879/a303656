// Here: bash code/crosssum.sh 0 16
#define BRIDGE_44
#include "packed.hpp"
#include <chrono>
#include <cmath>
#include <ctime>
#include <iostream>
#include <numeric>
#include <map>
#include <sys/resource.h>
using namespace packed;
using namespace std;
using U=Word;
using B=__uint128_t;
static string wide(B v){
    string s;
    do{s+=char('0'+v%10);v/=10;}while(v);
    reverse(s.begin(),s.end());return s;
}
#include "crossdata.hpp"
#include "rowextra.hpp"
static void add(B& v,B w){v+=w;chk(v>=w);}
static void add(U& v,U w){v+=w;chk(v>=w);}
static U root2(B n){
    chk(n>0&&n<(B(1)<<126));
    U s=sqrt((double)n);
    while(B(s)*s>n)s--;
    while(B(s+1)*(s+1)<=n)s++;
    return s;
}
// Apply the scale 2^48 before taking an integer cube root.
static U root3(B n){
    chk(n>0&&n<(B(1)<<78));
    n<<=48;
    U s=cbrt((double)n);
    auto cube=[](U z){return B(z)*z*z;};
    chk(s && s<(1ull<<43));
    while(cube(s)>n)--s;
    while(cube(s+1)<=n)++s;
    return s;
}
struct Edge{
    U d;uint32_t c,w;
    bool operator<(const Edge& e)const{return tie(d,c)<tie(e.d,e.c);}
};
struct Row{U c=0,a=0,x=1ull<<24;B z=0;};
struct Table {
    vector<Edge> e;
    map<U,unsigned> idx;
    vector<Row> row;
    U multi=0,large=0,high=0,two=0;
    void insert(U p,U c,U a,U b,int j){
        U m=p>>1,d=m/c;
        chk(p%4==3&&j>=23&&j<=42&&(c&1)&&(a&1)&&(b&1));
        chk(m%c==0&&d>1&&d%a==0&&d%b==0&&gcd(a,b)==1);
        U k=a*b;chk(d%k==0);
        B P=B(c)*c*k;
        bool s=c>=256||B(c)*c*c*c*c*c>(B(1)<<j);
        bool h=P>=1000000||10000*P*P>m;
        chk(h||s);
        large+=s;high+=h;two+=s&&h;
        U g=RowExtra::gamma(d,k,d/min(a,b));
        multi+=g>16;
        chk(g>=16&&g<=16*min(a,b)&&c*g<(1ull<<32));
        U w=c*g;
        unsigned i=idx.emplace(c,idx.size()).first->second;
        if(i==row.size())row.push_back({c});
        add(row[i].a,w);
        chk(e.size()<45000000);
        e.push_back({d,i,uint32_t(w)});
    }
    template<class Op> void eachcol(Op op)const{
        for(size_t i=0,k;i<e.size();i=k){
            k=i+1;
            while(k<e.size()&&e[i].d==e[k].d)k++;
            op(&e[i],k-i);
        }
    }
    void iteration(bool last){
        for(auto& r:row)r.z=0;
        eachcol([&](const Edge* v,size_t n){
            B f=0;
            for(size_t t=0;t<n;t++)add(f,B(v[t].w)*row[v[t].c].x);
            U y=root3(f);
            for(size_t t=0;t<n;t++)add(row[v[t].c].z,B(v[t].w)*y);
        });
        if(!last)for(auto& r:row)r.x=root3(r.z);
    }
    void print(int j,ostream& grid,ostream& classes){
        if(e.empty())return;
        sort(e.begin(),e.end());
        U maxa=0,maxc=0,maxb=0,maxd=0,cols=0,coll=0,total=0;
        B aa=0,bb=0,mlo=0,mhi=0;
        struct Cell {U cnt=0,w=0,p=0;B lo=0,hi=0,peak=0;};
        Cell cells[4];
        for(auto [c,i]:idx){
            U a=row[i].a;
            if(a>maxa){maxa=a;maxc=c;}
            add(total,a);add(aa,B(a)*a);
        }
        eachcol([&](const Edge* v,size_t n){
            U b=0;cols++;coll+=n>1;
            for(size_t i=0;i<n;i++){
                chk(!i||v[i-1].c<v[i].c);
                add(b,v[i].w);
            }
            if(b>maxb){maxb=b;maxd=v[0].d;}
            for(size_t i=0;i<n;i++){
                U a=row[v[i].c].a;
                chk(B(a)*b<(B(1)<<102));
                B z=B(a)*b<<24;
                U t=root2(z);
                B lo=B(v[i].w)*t,hi=B(v[i].w)*(t+(B(t)*t!=z));
                add(mlo,lo);add(mhi,hi);
                U c=row[v[i].c].c;
                Cell& cell=cells[2*(n>1)+(v[i].w>16*c)];
                cell.cnt++;add(cell.w,v[i].w);add(cell.lo,lo);add(cell.hi,hi);
                if(hi>cell.peak){cell.peak=hi;cell.p=2*c*v[i].d+1;}
            }
            add(bb,B(b)*b);
        });
        // Entries w = 16 C Gamma, M intervals in units of 2^(-20).
        cout<<"window "<<j<<" "<<e.size()<<" "<<large<<" "<<high<<" "<<two<<" "<<multi
            <<" "<<idx.size()<<" "<<cols<<" "<<coll<<" "<<total<<" "<<wide(aa)
            <<" "<<wide(bb)<<" "<<wide(mlo)<<" "<<wide(mhi)<<" "<<maxa<<" "<<maxc
            <<" "<<maxb<<" "<<maxd<<endl;
        for(int k=0;k<4;k++){
            const auto& u=cells[k];
            classes<<j<<" "<<k<<" "<<u.cnt<<" "<<u.w<<" "<<wide(u.lo)<<" "<<wide(u.hi)
                   <<" "<<wide(u.peak)<<" "<<u.p<<"\n";
        }
        for(int k=0;k<12;k++)iteration(k==11);
        for(auto [c,i]:idx){
            auto& r=row[i];chk(r.c==c);
            grid<<j<<" "<<r.c<<" "<<r.a<<" "<<r.x<<" "<<wide(r.z)<<"\n";
        }
    }
};
int main(int argc,char**argv){
    chk(argc>=5);
    auto start=chrono::steady_clock::now();
    ofstream grid(argv[1]),classes(string(argv[1])+".groups");
    Table t[43];
    U lo=stoull(argv[2]),limit=stoull(argv[3]),last=0;
    chk(lo<limit&&limit<=4096);
    for(int k=4;k<argc;k++){
        critical::Stream s;
        s.read(argv[k]);chk(s.get()==crossdata::version&&s.get()==lo);
        U end=s.get(),labels=s.get();
        chk(lo<end&&end<=limit&&s.get()==0);
        U n=s.get(),p=0;
        chk(n<=labels&&n<(1ull<<23));
        for(U i=0;i<n;i++){
            p=(((p>>2)+s.get())<<2)+3;
            U c=2*s.get()+1,a=2*s.get()+1,b=2*s.get()+1;
            chk(p>border(lo)&&p<=border(end)&&p>last);
            last=p;int j=63-__builtin_clzll(p);chk(j>=23&&j<=42);
            t[j].insert(p,c,a,b,j);
        }
        chk(s.i==s.b.size());
        cout<<"part "<<lo<<" "<<end<<" "<<labels<<" "<<n<<endl;
        lo=end;
    }
    chk(lo==limit);
    for(int i=23;i<=42;i++)t[i].print(i,grid,classes);
    classes.close();chk(classes.good());
    grid.close();chk(grid.good());
    rusage m{};getrusage(RUSAGE_SELF,&m);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<m.ru_maxrss<<endl;
}
