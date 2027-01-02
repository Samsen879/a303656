// Here: bash code/pathcost.sh 45 3 38
// Diagnostic only. Terminal savings at the previous policy, before reoptimisation.
namespace pathcost{
constexpr int BS=72;
constexpr int prime[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73};
int sz;
vector<vector<int>> cum;
vector<double> work{0.};
U cases=0,divs=0;
void build(int j,double f,int lim){
    double b=log2(3.);
    if(f+2*b>BS)return;
    int key=ceil((f+2*b)*u-1e-10);
    vector<int> hist(sz,0);int tot=0;
    for(auto x:work)hist[ceil(x*u-1e-10)]++;
    for(int l=0;l<sz;l++){
        tot+=hist[l];cum[key][l]=max(cum[key][l],tot);
    }
    cases++;divs+=tot;
    double t=log2(double(prime[j]));
    int n=int(work.size());
    for(int a=1;a<=lim&&f+a*t+2*b<=BS;a++){
        for(int k=0;k<n;k++){double x=work[k]+a*t;work.push_back(x);}
        build(j+1,f+a*t,a);
    }
    work.resize(n);
}
void setup(){
    sz=BS*u+1;cum.assign(sz,vector<int>(sz));
    build(0,0,63);
    for(int i=1;i<sz;i++)for(int j=0;j<sz;j++)cum[i][j]=max(cum[i][j],cum[i-1][j]);
    cerr<<"path "<<cases<<" "<<divs<<" "<<cum.back().back()<<"\n";
}
struct Stat{
    long double gross=0,pair=0,exam=0,eligible=0,ideal=0,saved=0,less=0,ratio=0;
    void add(double mass,int l,int r,int cnt,int p,double old,double cut,double y,double a,double w,double alpha,double h,double coef,int marked,int J0){
        if(!cnt)return;
        gross+=mass*old;
        if(cnt==2)pair+=mass*old;
        auto sqr=[](double x){return x*x;};
        auto calc=[&](double rho,bool use){
            // Tangent extension at rho of the unsaturated quadratic minus action penalty.
            double z=min(rho,a*y),v=max(0.,h-z);
            double xx=(z*z-alpha*v*v+2*(a*y-z)*(z+alpha*v))/a;
            auto kernel=[&](int n){
                double t=n*a/2;return (sqr(t)-sqr(max(0.,t-rho)))/a;
            };
            double dec=coef*(kernel(cnt)-kernel(cnt-marked));
            if(use){
                ideal+=mass*max(0.,old-xx);
                saved+=mass*(old-cut-xx+dec);
                less+=mass*max(0.,old-cut-xx+dec);
            }
            return mass*max(0.,old-cut-xx+dec);
        };
        double f=(l+r)*1./u;
        double q=J0-log2(p)-f/2;
        // Normal approximation with spread f/6 for scale only.
        double h0=.5*erfc(q*6/(f*sqrt(2.)));
        if(a*h0<.30)ratio+=calc(a*h0,false);
        if(l==N||r==N||l+r>=sz)return;
        int k=l+r;
        exam+=mass*old;
        auto count=[&](int exp){
            int d=ceil(k+u*(exp*log2(p)-log2(3.)-J0));
            return d<0?0:cum[k][min(d,sz-1)];
        };
        double lim=w/p*(count(1)+count(2)/double(p)+cum[k].back()/(p*double(p-1)));
        if(lim>.30)return;
        eligible+=mass*old;
        calc(lim,true);
    }
    void print(){
        cerr<<"gross pair exam eligible ideal saved positive normal approx\n";
        for(auto x:{gross,pair,exam,eligible,ideal,saved,less,ratio})cerr<<" "<<double(x);
        cerr<<"\n";
    }
} data;
}
