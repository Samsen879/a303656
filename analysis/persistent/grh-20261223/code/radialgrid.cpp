// Here: bash code/radialgrid.sh 2 (also 1 and 3). See RADIALGRID.md.
#define SIFT_LIBRARY
#include "pairedsift.cpp"
using Price=array<Z,11>;
using Out=vector<Price>;
using A3=array<Z,3>;
struct Grid{
    int u,N;
    vector<int> cuts,full;
    Out mass,rest,late;
    Grid(int b,bool test):u(b),N((test?12:192)*u){
        cuts=test?vector<int>{1,2,4,8,12}:vector<int>{34,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,112,120,128,136,144,152,160,176,192};
        full=test?vector<int>{8,10,12}:vector<int>{40,120,128,136,144,152,160,168,176,184,192};
        check(cuts.back()*u==N&&full.back()*u==N);
        mass.resize(cuts.size());rest.resize(cuts.size());late.resize(full.size());
    }
    static B product(U a,U b){
        return B(a)*fit((B(b)*b+unit-1)>>44);
    }
    static void collect(B& z,B x){
        check(!__builtin_add_overflow(z,x,&z));
    }
    void small(Table& t,int q){
        int R=t.R;
        for(int a=0;a<R;a++)t.next[a]=int(U(a)*q%R);
        Z power;mpz_ui_pow_ui(power.get_mpz_t(),q,u);
        int b=mpz_sizeinbase(power.get_mpz_t(),2);
        t.threshold(q,b);t.masses(q,b);
        if(q<=97)return;
        int g=1+(q>997);
        Z den=Z(q)*q*unit*unit;
        V totals(R);
        int j=int(cuts.size())-1;
        for(int i=N;i>=0;i--){
            auto w=t.at(t.W,i);
            for(int a=0;a<R;a++)totals[a]=add(totals[a],w[a]);
            if(j>=0&&i==cuts[j]*u){
                B z=0;
                for(int a=0;a<R;a++)collect(z,product(totals[a],t.T[t.next[a]]));
                mass[j][g]+=ceilz(wide(z)*S,den);--j;
            }
        }
        check(j==-1);
        for(size_t k=0;k<cuts.size();k++){
            auto r=t.at(t.T,cuts[k]*u);B z=0;
            for(int a=0;a<R;a++)collect(z,product(totals[a],r[t.next[a]]));
            rest[k][g]+=ceilz(wide(z)*S,den);
        }
        // Only the nonzero tail index moves. Cache the squared threshold vectors.
        V sq(t.T.size());
        for(int i=0;i<=N;i++){
            auto r=t.at(t.T,i),v=t.at(sq,i);
            for(int a=0;a<R;a++)v[a]=U(product(1,r[t.next[a]]));
        }
        for(size_t k=0;k<full.size();k++){
            int m=full[k]*u-b;B z=0;
            for(int i=0;i<=N;i++){
                auto w=t.at(t.W,i),v=t.at(sq,max(0,m-i));
                for(int a=0;a<R;a++)collect(z,B(w[a])*v[a]);
            }
            late[k][g]+=ceilz(wide(z)*S,den);
        }
    }
    static A3 norms(const V& a,const vector<int>& idx){
        Z l=0,b=0,r=0,t;
        for(int j:idx){l+=a[j];t=a[j];b+=t*t;if(r<t)r=t;}
        return {l<<106,root(b<<212,2),r<<106};
    }
    static void advance(Col& x,bool tail,const Range& h,Col& v){
        const int N=int(x.size())-1,b=h.b;
        if(tail){
            v[0]=ceilz(h.s*x[0],S-h.y);
            for(int i=1;i<=N;i++){
                int k=max(i-b,0);
                v[i]=ceilz(h.s*x[k]+h.y*v[k],S);
            }
        }else{
            for(int i=0;i<min(b,N);i++)v[i]=0;
            for(int i=b;i<N;i++)v[i]=ceilz(h.s*x[i-b]+h.y*v[i-b],S);
            Z a=x[N],d=0;
            for(int i=max(0,N-b);i<N;i++){a+=x[i];d+=v[i];}
            v[N]=ceilz(h.s*a+h.y*d,S-h.y);
        }
        for(int i=0;i<=N;i++)x[i]+=v[i];
    }
    void big(Table& t,const vector<int>& idx,const vector<Range>& ranges){
        Norms exact(t,idx);
        array<Col,3> tails,sq;
        for(auto& l:tails)l.resize(N+1);
        for(auto& l:sq)l.resize(N+1);
        V a(t.R);Col v(N+1);
        for(int i=N;i>=0;i--){
            auto w=t.at(t.W,i);
            for(int j:idx)a[j]=add(a[j],w[j]);
            A3 z=norms(a,idx);
            for(int j=0;j<3;j++)tails[j][i]=move(z[j]);
        }
        for(const auto& h:ranges){
            for(int j=0;j<6;j++)advance(exact.M[j],j>=3,h,v);
            for(int j=0;j<3;j++){
                advance(tails[j],true,h,v);
                for(int i=0;i<=N;i++)sq[j][i]=exact.M[j+3][i]*exact.M[j+3][i];
            }
            auto best=[&](const auto& w,int i,int k){
                Z z=w[0][i]*sq[0][k],p;
                for(int j=1;j<3;j++){p=w[j][i]*sq[j][k];if(p<z)z=p;}
                return z;
            };
            Z den=Z(1)<<450;
            for(size_t k=0;k<cuts.size();k++){
                int i=cuts[k]*u;
                mass[k][h.g]+=ceilz(h.w*best(tails,i,0),den);
                rest[k][h.g]+=ceilz(h.w*best(tails,0,i),den);
            }
            for(size_t k=0;k<full.size();k++){
                int m=full[k]*u-h.b;Z z=0;
                for(int i=0;i<=N;i++)z+=best(exact.M,i,max(0,m-i));
                late[k][h.g]+=ceilz(h.w*z,den);
            }
        }
    }
    static void dump(const string& key,const vector<int>& cuts,const Out& x){
        for(size_t i=0;i<x.size();i++){
            cout<<key<<','<<cuts[i];for(const auto& z:x[i])cout<<','<<z;cout<<'\n';
        }
    }
};
int main(int argc,char**argv){
    check(argc==3);
    int c=stoi(argv[1]),test=stoi(argv[2]);check(c>=1&&c<=3&&(test==0||test==1));
    int R=test?105:15015,u=test?4:8,P=test?137:251;
    Grid gr(u,test);
    Table t(R,P,u,c,true);t.N=gr.N;t.len=t.N+1;
    for(V* a:{&t.W,&t.T,&t.H})a->resize(R*t.len);
    // The constructor initialized only W_0 and T_0, not positive indices.
    vector<bool> comp(P+1);
    for(int p=3;p<=P;p+=2)if(!comp[p]){
        if(p<=P/p)for(int f=p*p;f<=P;f+=2*p)comp[f]=true;
        gr.small(t,p);
    }
    cerr<<"small CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    int r,b,k;Z z;check(bool(cin>>r>>b>>k>>z)&&r==P&&b==u&&k>0&&z==S);
    vector<Range> ranges;
    for(int j=0;j<k;j++){
        int g,step;Z s,rho,w;
        check(bool(cin>>g>>step>>s>>rho>>w)&&g>=1&&g<=10&&step>0&&s>=rho&&rho>0&&s+rho<S&&w>0);
        ranges.push_back({g,step,s,ceilz(s+rho,2),w});
    }
    vector<vector<int>> idx(R+1);
    for(int j=0;j<R;j++)idx[gcd(R,j)].push_back(j);
    for(int g=1;g<=R;g++)if(!idx[g].empty()){
        gr.big(t,idx[g],ranges);
        cerr<<"gcd "<<g<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"grid,"<<R<<','<<P<<','<<u<<','<<c<<','<<S<<endl;
    gr.dump("H",gr.cuts,gr.mass);gr.dump("T",gr.cuts,gr.rest);gr.dump("J",gr.full,gr.late);
}
