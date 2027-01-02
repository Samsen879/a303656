// Here: bash code/orderrow.sh 256 1024 5
#define BRIDGE_SHARED_ONLY
#define BRIDGE_FUSED
#define BRIDGE_FRAMES
#define BRIDGE_LOW 11
#include "cost39.cpp"
namespace orow{
constexpr U E=U(1)<<42;
constexpr int countcol=10;
inline B times(B x,B y){B z;chk(!__builtin_mul_overflow(x,y,&z));return z;}
inline B plusb(B x,B y){B z;chk(!__builtin_add_overflow(x,y,&z));return z;}
inline B up(B x,B y){chk(y);return x/y+(x%y!=0);}
inline B square(U b,U g){return up(times(B(g)*g,b),256);}
inline B clip(U b,U g,bool above){
    if(B(g)*b<=16*E){
        B v=times(B(g)*g,b);
        return above?up(v,256):(v>>8);
    }
    B y=times(B(g),E/8);
    B z=above?B(E)*E/b:up(B(E)*E,b);
    chk(y>=z);
    return y-z;
}
struct Entry0{U D,C,raw,gamma;};
struct Output {
    U n=0,distinct=0,groups=0,maximum=0,extra=0;
    Big columns[countcol];
    void price(U q,U b0,const vector<Entry0>&a,int row,int end){
        U D=a[row].D,r=D;
        chk(r%q==0);
        do{r/=q;}while(r%q==0);
        U b=b0,v=q<=31?3:1,z=q<=31?2:0;
        auto use=[&](U p,U e){
            chk(2<p&&p<q&&e>0);
            U den=p<=31?3:1,num=p<=31?4:2;
            b=fit(up(B(b)*den*((e+1)*(p-1)+1),den*(p-1)+num));
            z+=1+(p<=31);v*=den;
        };
        for(U p:primes){
            if(p*p>r)break;
            if(r%p)continue;
            U e=0;
            do{r/=p;e++;}while(r%p==0);
            use(p,e);
        }
        if(r>1)use(r,1);
        chk(b>0&&z<=22&&v<=177147);
        U N=end-row;
        ++distinct;
        maximum=max(maximum,N);
        U G=0,A=0,t1=0,t2=0,t3=0;
        B single=0,adjusted=0;
        U start=lowercut/(2*D);
        start=(start+1)/2;
        for(int j=row;j<end;j++){
            auto [d,c,f,g]=a[j];chk(d==D&&g>=16&&g<=f);
            chk(j==row||a[j-1].C<c);
            add(G,g);add(A,f);
            if(g>16)extra++;
            if(c>1)add(t1,g);
            if(c>31)add(t2,g);
            if(c>127)add(t3,g);
            U h=(c+1)/2;chk(h>start&&h-start>=U(j-row+1));
            U l=16*(h-start);
            B t=clip(b,l,true),u=clip(b,l-16,false);
            chk(t>=u);
            // Split a unit and pay the rest at the terminal slope of the convex function.
            B one=plusb(t-u,times(B(g-16),E/8));
            single=plusb(single,one);
            if(c>1)adjusted=plusb(adjusted,one);
        }
        B vals[countcol]={square(b,16*N),square(b,G),square(b,A),clip(b,G,true),clip(b,t1,true),
                           clip(b,t2,true),clip(b,t3,true),single,adjusted,clip(b,A,true)};
        for(int j=0;j<countcol;j++)columns[j].part(0,up(times(vals[j],B(1)<<(30+z)),B(v)*D));
    }
    U lowercut;
    void group(U q,vector<Entry0>&a){
        chk(3<=q&&q<3001&&a.size()<12000000);
        n+=a.size();++groups;
        U b0=E;
        for(U p:primes){
            if(p>=q)break;
            U x=p<=31?3:1,y=p<=31?4:2;
            b0=fit(up(B(b0)*(x*(p-1)+y),x*(p-1)));
        }
        b0=fit(up(b0,q-1));
        sort(a.begin(),a.end(),[](const auto&x,const auto&y){return tie(x.D,x.C)<tie(y.D,y.C);});
        for(size_t i=0,j;i<a.size();i=j){
            for(j=i+1;j<a.size()&&a[j].D==a[i].D;j++){}
            price(q,b0,a,i,j);
        }
        a.clear();
    }
};
}
int main(int argc,char**argv){
    chk(argc==4);
    int i=stoi(argv[1]),j=stoi(argv[2]),last=stoi(argv[3]);
    chk(256<=i&&i<j&&j<=2048&&last>=1&&last<=11);
    rlimit limit{1450ull<<20,1450ull<<20};
    chk(setrlimit(RLIMIT_AS,&limit)==0);
    Blocks blocks(j,".work/lo",i);
    init();
    vector<orow::Entry0> a;
    cout<<"row,"<<i<<','<<j<<','<<last<<",42,72\n";
    for(int s=0;s<last;s++){
        orow::Output r;r.lowercut=U(i)<<31;
        U lastq=0;
        U all=blocks.range(s,s+1,[&](int z,const Entry&e){
            chk(z==s&&e.p>r.lowercut&&e.p<=blocks.limit&&e.a&&e.b&&e.p/2%e.a==0&&e.p/2%e.b==0);
            if(lastq!=e.q&&!a.empty())r.group(lastq,a);
            lastq=e.q;
            U c=gcd(e.a,e.b),D=(e.p/2)/c,H=e.p/2/min(e.a,e.b),k=fit(B(e.a/c)*(e.b/c));
            chk(D>300001&&D%H==0&&k&&D%k==0&&B(D/H)*(D/H)<=D);
#ifdef ROWCHECK
            cout<<"p,"<<z<<','<<e.q<<','<<e.p<<','<<e.p/2/e.a<<','<<e.p/2/e.b<<'\n';
#endif
            a.push_back({D,c,16*(D/H),gamma16(D,k,H)});
        });
        if(!a.empty())r.group(lastq,a);
        chk(r.n==all);
        cout<<s<<','<<r.n<<','<<r.distinct<<','<<r.groups<<','<<r.maximum<<','<<r.extra;
        for(auto &e:r.columns)cout<<','<<e.str();
        cout<<endl;
        rusage ru{};chk(getrusage(RUSAGE_SELF,&ru)==0);
        cerr<<"slice "<<s<<" cpu "<<clock()/1e6<<" KiB "<<ru.ru_maxrss<<endl;
    }
}
