// Here: bash code/tiltpath.sh 40000   (HEURISTIC only, no rigorous rounding)
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdint>
#include <array>
#include <cassert>
#include <vector>
#include <cstdlib>
using namespace std;
// Condition on 3|R. Write R=3S. State is log_2 S (rounded) and log_2 tau(S).
constexpr int M=156,u=4,N=24*u;
// Terminal model for mask 15015 at c=10. Conditional divisor logs approximately normal.
static double Phi(double z){return z>=1?2*z-1:z*z;}
static const int B=65;
static double xcost[B+1];
struct Shift {int dx,dy;double prob;};
double apply(double v,double l,int p){
    if(p<=31)return v*4/3;
    if(l==0)return 2*v;
    if(l<0)return v;
    if(v<=0)return v;
    // Search the increasing part of the discrete derivative of (1-1/r)^2.
    // Also compare the endpoint r=2. Small a is rounded to 0 in the policy.
    double a=v/l;
    if(a>.36)return 2*v-.25*l;
    if(a<1.e-7)return v;
    int i=0,j=B;
    while(j>i+1){
        int k=(i+j)/2;
        if(B*(xcost[k]-xcost[k-1])>a)j=k;else i=k;
    }
    return max(2*v-.25*l,(1.+double(i)/B)*v-xcost[i]*l);
}
using Row=array<double,M+1>;
void model(vector<int> ps,double l){
    vector<Row> W(N+1);
    for(auto it=ps.rbegin();it!=ps.rend();it++){
        const int p=*it;double p0=log2(p);
        vector<Shift> extra;
        double w=(p-1.)/p;
        for(int k=1;k<=48;k++){
            w/=p;
            extra.push_back({int(round(u*log2(1.+k))),int(round(k*p0)),w});
            if(w<1e-13||(k>=3&&p>100))break;
        }
        // low to high guarantees no forward overwrite if dx>=1 except at the ceiling
        Row last=W.back();
        double t=38-log2(3*p);
        for(int x=0;x<=N;x++){
            double z=exp2(double(x)/u);
            double den=sqrt(max(x/double(u),1.))*0.9;
            for(int y=0;y<=M;y++){
                double old=W[x][y];
                double e=0;
                for(auto h:extra){
                    int i=x+h.dx,j=min(y+h.dy,M);
                    double b=i>=N?last[j]*exp2((i-N)/double(u)):W[i][j];
                    e+=h.prob*(b-old);
                }
                old+=apply(e,l,p);
                if(p>97&&y>=t){
                    // Approximation of the fraction above threshold, multiplied
                    // by an empirical success probability of the small sieve.
                    double s=.5*erfc((2*t/y-1)*den/sqrt(2.));
                    old+=Phi(s*.66*z/p);
                }
                W[x][y]=old;
            }
        }
    }
    // Probability that the activation requirement 3|R holds: I(3)/3=4/9.
    double total=0,g=8./27;
    for(int a=0;a<40;a++,g/=3)
        total+=g*W[int(round(u*log2(1.+a)))][int(round(a*log2(3)))];
    printf("%.9g %.9g %.9g %.9g %.9g\n",l,total,sqrt(total+max(0.,l)*.04),sqrt(total+max(0.,l)*.09),
           sqrt(total+max(0.,l)*.25));fflush(stdout);
}
int main(int argc,char**argv){
    int m=argc>1?atoi(argv[1]):40000;
    assert(m>=1000&&m<=1000000);
    vector<bool> com(m);vector<int> ps;
    for(int p=3;p<m;p+=2)if(!com[p]){
        if(p>3)ps.push_back(p);
        for(int i=2*p;i<m;i+=p)com[i]=1;
    }
    for(int i=0;i<=B;i++)xcost[i]=double(i)*i/((B+i)*(B+i));
    puts("shadow value normB04 normB09 normB25");
    for(double l:{-1.,0.,.0078125,.015625,.03125,.0625,.125,.25,.5,1.})model(ps,l);
}
