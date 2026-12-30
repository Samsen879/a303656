// Here: bash code/radiallead.sh 2 (also 1 and 3), see RADIALLEAD.md.
#define SIFT_LIBRARY
#include "pairedsift.cpp"
using Trip=array<Col,3>;
using Out=array<array<Z,11>,6>;
struct Lead{
    int N,R;V w1,w2,w31,keep,wA,wB;
    Out fees{};
    Lead(Table& t):N(t.N),R(t.R),w1(t.W),w2(t.W),w31(t.W),keep(t.W),wA(t.W.size()),wB(t.W.size()){}
    void small(Table& t,int p){
        Z power;mpz_ui_pow_ui(power.get_mpz_t(),p,t.u);
        int b=mpz_sizeinbase(power.get_mpz_t(),2);
        for(int a=0;a<R;a++)t.next[a]=int(U(a)*p%R);
        t.threshold(p,b);
        // Only the W1 increment of this prime goes into W2.
        t.W.swap(w1);keep=t.W;
        t.masses(p,b);
        for(size_t i=0;i<w2.size();i++){
            check(t.W[i]>=keep[i]);
            w2[i]=add(w2[i],up(t.W[i]-keep[i],p+1));
        }
        t.W.swap(w1);w1.swap(keep);keep=t.W;
        t.masses(p,b);
        for(size_t i=0;i<w1.size();i++){
            check(t.W[i]>=keep[i]);
            U v=up(t.W[i]-keep[i],p+1);
            w1[i]=add(w1[i],v);
            w31[i]=p<=31?t.W[i]:add(w31[i],v);
            check(w2[i]<=w1[i]&&w1[i]<=w31[i]&&w31[i]<=t.W[i]);
        }
        // H in Table::masses contains at least one positive p exponent.
        U num=p<=31?4:2,den=p<=31?3:1;
        for(int i=0;i<=N;i++){
            U* a=t.at(wA,min(N,i+b)),*c=t.at(wB,min(N,i+b)),*u=t.at(t.H,i);
            for(int j=0;j<R;j++){
                U v=upw(B(num)*(p-1)*u[j],den*p*p*(p+1));
                int k=t.next[j];
                a[k]=add(a[k],v);
                if(p>31)c[k]=add(c[k],v);
            }
        }
        if(p<=97)return;
        array<B,6> z{};
        for(int i=1;i<=N;i++){
            auto f=t.at(t.T,max(0,N-b-i));
            for(int a=0;a<R;a++){
                U x=f[t.next[a]],sq=fit((B(x)*x+unit-1)>>44);
                int k=i*R+a,j=0;
                for(U v:{t.W[k],w1[k],w2[k],w31[k],wA[k],wB[k]}){
                    check(!__builtin_add_overflow(z[j],B(v)*sq,&z[j]));j++;
                }
            }
        }
        int g=1+(p>997);
        for(int i=0;i<6;i++)fees[i][g]+=ceilz(wide(z[i])*S,Z(p)*p*unit*unit);
    }
    Trip norms(const V& w,const vector<int>& idx){
        Trip t;for(auto& x:t)x.resize(N+1);
        for(int i=0;i<=N;i++){
            Z a=0,b=0,c=0,v;
            for(int j:idx){
                U y=w[i*R+j];
                a+=y;v=y;b+=v*v;if(c<y)c=y;
            }
            t[0][i]=a<<106;t[1][i]=root(b<<212,2);t[2][i]=c<<106;
        }
        return t;
    }
    void inc(Col& x,const Range& h,Col& v){
        int b=h.b;
        for(int i=0;i<min(b,N);i++)v[i]=0;
        for(int i=b;i<N;i++)v[i]=ceilz(h.s*x[i-b]+h.y*v[i-b],S);
        Z a=x[N],d=0;
        for(int i=max(0,N-b);i<N;i++){a+=x[i];d+=v[i];}
        v[N]=ceilz(h.s*a+h.y*d,S-h.y);
    }
    void big(Table& t,const vector<int>& idx,const vector<Range>& ranges){
        Norms init(t,idx);
        Trip tail,a0,a1=norms(w1,idx),a2=norms(w2,idx),a31=norms(w31,idx),aA=norms(wA,idx),aB=norms(wB,idx);
        for(int i=0;i<3;i++){tail[i]=move(init.M[i+3]);a0[i]=move(init.M[i]);}
        Col d(N+1),e(N+1);
        for(const auto& h:ranges){
            check(h.b>0&&h.b<=64*t.u);
            // For p>2^24 the supplied ranges have length 1/4 in log2.
            Z lo=Z(1)<<((h.b-1)/t.u);++lo;
            for(int j=0;j<3;j++){
                inc(a0[j],h,d);inc(a1[j],h,e);
                // y times one further shifted increment majorizes exponent count >= 2.
                for(int i=0;i<=N;i++){
                    int k=min(i+h.b,N);
                    Z r=ceilz(h.y*d[i],S*lo);
                    aA[j][k]+=r;aB[j][k]+=r;
                }
                for(int i=0;i<=N;i++){
                    a0[j][i]+=d[i];
                    Z u=ceilz(d[i],lo);
                    a1[j][i]+=u;a31[j][i]+=u;
                    a2[j][i]+=ceilz(e[i]+u,lo);
                }
                auto& x=tail[j];
                d[0]=ceilz(h.s*x[0],S-h.y);
                for(int i=1;i<=N;i++){
                    int k=max(0,i-h.b);
                    d[i]=ceilz(h.s*x[k]+h.y*d[k],S);
                }
                for(int i=0;i<=N;i++)x[i]+=d[i];
            }
            array<Z,6> sums{};
            for(int i=1;i<=N;i++){
                int k=max(0,N-h.b-i);
                array<Z,3> b;
                for(int j=0;j<3;j++)b[j]=tail[j][k]*tail[j][k];
                int m=0;
                for(const Trip* x:{&a0,&a1,&a2,&a31,&aA,&aB}){
                    Z a=(*x)[0][i]*b[0],p;
                    for(int j=1;j<3;j++){p=(*x)[j][i]*b[j];if(a>p)a=p;}
                    sums[m++]+=a;
                }
            }
            for(int j=0;j<6;j++)fees[j][h.g]+=ceilz(h.w*sums[j],Z(1)<<450);
        }
    }
};
int main(int argc,char**argv){
    check(argc==3);
    int c=stoi(argv[1]),test=stoi(argv[2]);check(c>=1&&c<=3&&(test==0||test==1));
    int R=test?105:15015,u=test?4:8,P=test?137:251;
    Table t(R,P,u,c,true);t.N=u*(test?12:40);t.len=t.N+1;
    for(V* a:{&t.W,&t.T,&t.H})a->resize(R*t.len);
    Lead acc(t);vector<bool> comp(P+1);
    for(int p=3;p<=P;p+=2)if(!comp[p]){
        if(p<=P/p)for(int f=p*p;f<=P;f+=2*p)comp[f]=true;
        acc.small(t,p);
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
        acc.big(t,idx[g],ranges);
        cerr<<"gcd "<<g<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"lead,"<<R<<','<<P<<','<<u<<','<<c<<','<<S<<endl;
    for(int j=0;j<6;j++){
        cout<<(j==3?31:j);
        for(const auto& v:acc.fees[j])cout<<','<<v;
        cout<<'\n';
    }
}
