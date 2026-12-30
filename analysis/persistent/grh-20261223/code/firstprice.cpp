// Here: bash code/firstprice.sh 105 105 4 43 2 97 40 251
#define SIFT_LIBRARY
#include "pairedsift.cpp"
#include <fstream>
using Tri=array<Col,3>;
using Fee=array<Z,11>;
bool oddprime(int p){
    for(int a=2;a<=p/a;a++)if(p%a==0)return false;
    return p>1;
}
int at(int x,int y){
    if(x>y)swap(x,y);
    if(x==y)x=0;
    return y*(y-1)/2+x+(y>0);
}
struct Pack{
    int R,N,u,P,r0,t0,K;
    Table t;
    vector<int> primes;
    vector<V> W,T;
    vector<Fee> fee;
#ifdef FIRST_SPLIT
    array<Fee,12> charges{};
    int band(int i) const {return !i?0:(i>=N?11:1+(i-1)/(4*u));}
#endif
    Pack(int r,int b,int c,int first,int last,int j,int p):R(r),N(b*j),u(b),P(p),r0(first),t0(last),K(1),t(r,p,b,c,true){
        check(15<=R&&15015%R==0&&R%15==0&&j>=8&&j<=40&&b<=16&&r0>=t0&&r0<=P&&P<=4000&&r0<=97);
        primes.push_back(1);
        for(int a=5;a<=last;a+=2)if(oddprime(a)&&r%a){primes.push_back(a);K++;}
        t.N=N;t.len=N+1;
        const auto n=R*(N+1);
        int z=1+K*(K-1)/2;
        check(WideEnough(z+K+5,n));
        t.W.resize(n);t.T.resize(n);t.H.resize(n);
        W.resize(z);W[0]=t.W;T.resize(K+1);T[0]=t.T;
        fee.resize(1+K*(K+1)/2);
    }
    static bool WideEnough(int z,int n){return U(z)*n*8<1200000000;}
    int price(int x,int y){check(0<=x&&x<=y&&y<K);return y*(y+1)/2+x;}
    void stage(const char* file){
        ifstream f(file,ios::binary);uint32_t v=1;check(*(uint8_t*)&v==1);
        T[K]=T[0]; // original endpoint
        for(int i=1;i<K;i++){
            auto& row=T[i];row.resize(T[0].size());
            for(size_t j=0;j<row.size();j++){
                f.read((char*)&v,4);check(bool(f));
                row[j]=U(v)<<16;
                check(row[j]<=T[0][j]);T[0][j]-=row[j];
            }
        }
        check(f.peek()==EOF);
    }
    void step(int p,const char* file){
        Z pow;mpz_ui_pow_ui(pow.get_mpz_t(),p,u);
        int b=mpz_sizeinbase(pow.get_mpz_t(),2);
        for(int a=0;a<R;a++)t.next[a]=U(a)*p%R;
        for(V& x:T)if(!x.empty()){
            t.T.swap(x);t.threshold(p,b);x.swap(t.T);
        }
        int id=0;for(int i=1;i<K;i++)if(primes[i]==p)id=i;
        int top=id?id*(id-1)/2:int(W.size()-1);
        // Records are {}, {i}, {i,j} in increasing order of their last mark.
        for(int i=0;i<=top;i++)if(!W[i].empty()){
            t.W=W[i];t.masses(p,b);
            if(id){
                int h=-1;
                if(!i)h=0;
                else for(int j=1;j<id;j++)if(i==at(0,j))h=j;
                if(h>=0){
                    V& r=W[at(h,id)];check(r.empty());r.resize(t.W.size());
                    for(size_t j=0;j<r.size();j++){
                        check(t.W[j]>=W[i][j]);r[j]=t.W[j]-W[i][j];
                    }
                }
            }
            W[i].swap(t.W);
        }
        if(p==r0)stage(file);
        if(p<=97)return;
        auto addprice=[&](int x,int y,int index){
            int a=x==K?0:at(x,y);
            check(W[a].size()==T[x].size()&&T[x].size()==T[y].size());
            B z=0;
#ifdef FIRST_SPLIT
            B zz[12]{};
#endif
            for(int i=0;i<=N;i++){
#ifdef FIRST_SPLIT
                B save=z;
#endif
                auto L=t.at(T[x],max(0,N-b-i)),M=t.at(T[y],max(0,N-b-i));
                for(int h=0;h<R;h++){
                    int j=t.next[h];
                    U v=fit((B(L[j])*M[j]+unit-1)>>44);
                    check(!__builtin_add_overflow(z,B(v)*W[a][i*R+h],&z));
                }
#ifdef FIRST_SPLIT
                if(x!=K)zz[band(i)]+=z-save;
#endif
            }
#ifdef FIRST_SPLIT
            if(x!=K)for(int m=0;m<=11;m++)
                charges[m][1+(p>997)]+=(1+(x!=y))*ceilz(wide(zz[m])*S,Z(p)*p*unit*unit);
#endif
            Z cost=ceilz(wide(z)*S,Z(p)*p*unit*unit);
            fee[index][1+(p>997)]+=cost;
            if(N<=48)cout<<"direct,"<<p<<','<<x<<','<<y<<','<<cost<<'\n';
        };
        for(int y=0;y<K;y++)for(int x=0;x<=y;x++)addprice(x,y,price(x,y));
        addprice(K,K,int(fee.size()-1));
    }
    Tri beginNorm(V& v,const vector<int>& idx,bool right){
        Tri out;for(auto& c:out)c.resize(N+1);
        for(int i=0;i<=N;i++){
            Z L=0,M=0,H=0;
            for(int j:idx){
                Z a=v[i*R+j];
                if(H<a)H=a;
                if(!right)L+=a;
                a*=a;if(right){L+=a;a*=a;}
                M+=a;
            }
            if(!right){out[0][i]=L<<106;out[1][i]=root(M<<212,2);out[2][i]=H<<106;}
            else{out[0][i]=H<<106;out[1][i]=root(M<<424,4);out[2][i]=root(L<<212,2);}
        }
        return out;
    }
    void big(const vector<int>& idx,const vector<Range>& ranges){
        vector<Tri> w,v;
        for(auto& x:W){check(x.size()==T[0].size());w.push_back(beginNorm(x,idx,false));}
        for(auto& x:T)v.push_back(beginNorm(x,idx,true));
        Col z(N+1);
        for(const auto& h:ranges){
            int b=h.b;check(b>0&&b<=64*u);
            for(auto& a:w)for(auto& x:a){
                for(int i=0;i<min(N,b);i++)z[i]=0;
                for(int i=b;i<N;i++)z[i]=ceilz(h.s*x[i-b]+h.y*z[i-b],S);
                Z t=x[N],r=0;
                for(int i=max(0,N-b);i<N;i++){t+=x[i];r+=z[i];}
                z[N]=ceilz(h.s*t+h.y*r,S-h.y);
                for(int i=0;i<=N;i++)x[i]+=z[i];
            }
            for(auto& a:v)for(auto& x:a){
                z[0]=ceilz(h.s*x[0],S-h.y);
                for(int i=1;i<=N;i++){
                    int k=max(0,i-b);z[i]=ceilz(h.s*x[k]+h.y*z[k],S);
                }
                for(int i=0;i<=N;i++)x[i]+=z[i];
            }
            auto acc=[&](int x,int y,int index){
                auto& z=w[x==K?0:at(x,y)];
                Z total=0;
#ifdef FIRST_SPLIT
                array<Z,12> zz{};
#endif
                for(int i=0;i<=N;i++){
                    int k=max(0,N-b-i);
                    Z t=z[0][i]*v[x][0][k]*v[y][0][k],r;
                    for(int j=1;j<3;j++){
                        r=z[j][i]*v[x][j][k]*v[y][j][k];if(t>r)t=r;
                    }
                    total+=t;
#ifdef FIRST_SPLIT
                    if(x!=K)zz[band(i)]+=t;
#endif
                }
#ifdef FIRST_SPLIT
                if(x!=K)for(int m=0;m<=11;m++)
                    charges[m][h.g]+=(1+(x!=y))*ceilz(zz[m]*h.w,Z(1)<<450);
#endif
                fee[index][h.g]+=ceilz(total*h.w,Z(1)<<450);
            };
            for(int y=0;y<K;y++)for(int x=0;x<=y;x++)acc(x,y,price(x,y));
            acc(K,K,int(fee.size()-1));
        }
    }
    void run(const vector<Range>& ranges,const char* file){
        for(int p=3;p<=P;p+=2)if(oddprime(p)){
            step(p,file);
            if(p==r0||p==P)cerr<<"small "<<p<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
        vector<vector<int>> groups(R+1);
        for(int j=0;j<R;j++)groups[gcd(j,R)].push_back(j);
        for(int g=1;g<=R;g++)if(!groups[g].empty()){
            big(groups[g],ranges);
            cerr<<"class "<<g<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
#ifdef FIRST_SPLIT
        for(int m=0;m<=11;m++){
            cout<<"split,"<<m;
            for(const auto& z:charges[m])cout<<','<<z;
            cout<<'\n';
        }
#endif
        for(int y=0;y<=K;y++)for(int x=y==K?K:0;x<=y;x++){
            cout<<"price,"<<(x==K?-1:primes[x])<<','<<(y==K?-1:primes[y]);
            for(const auto& a:fee[x==K?int(fee.size()-1):price(x,y)])cout<<','<<a;
            cout<<'\n';
        }
    }
};
int main(int argc,char **argv){
    check(argc==9);
    Pack p(stoi(argv[1]),stoi(argv[2]),stoi(argv[3]),stoi(argv[4]),stoi(argv[5]),stoi(argv[6]),stoi(argv[7]));
    int a,b,k;Z s;
    check(bool(cin>>a>>b>>k>>s)&&a==p.P&&b==p.u&&k>0&&s==S);
    vector<Range> ranges;
    for(int j=0;j<k;j++){
        int g,b;Z x,y,z;
        check(bool(cin>>g>>b>>x>>y>>z)&&g>=1&&g<11&&y>=1&&x>=y&&x+y<S&&z>0);
        ranges.push_back({g,b,x,ceilz(x+y,2),z});
    }
    cout<<"first,"<<p.R<<','<<p.u<<','<<p.t.parity<<','<<p.r0<<','<<p.t0<<','<<p.N<<','<<p.P<<','<<S<<'\n';
    p.run(ranges,argv[8]);
}
