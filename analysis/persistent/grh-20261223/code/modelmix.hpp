// Here: bash code/mixed.sh 8 4 0 4 2 20
// Nonnegative Euler sums for the two prefix cutoffs. Include after Big.
#include <gmpxx.h>
struct MixedRates {
    static constexpr int Q=262144, unit=10, N=unit*120, width=400;
    static constexpr U S0=U(1)<<44,F=U(1)<<32;
    struct Local{I b=0;U first=0,higher=0;};
    struct Rates{U v[2][width];};
    vector<Local> local;
    vector<I> idx;
    vector<Rates> model;
    static U up(B a,U d){return fit((a+d-1)/d);}
    static U beta(U p,U b,bool higher){
        U den=p<=31?3:1,num=den+1;
        U W=38*unit,D=(p-1)*W+p*b;
        B a=B(p*den-(higher?den:num))*(p*p-1)*(D+W);
        B d=B(p)*(B(den)*D*(p*p-p-1)+B(num)*W*(p*p-1));
        U value=fit((a*F+d-1)/d);
        chk(0<value&&value<=F);return value;
    }
    static U env(int j,int a){
        if(a<(j-1)*unit){
            mpz_class r,t=mpz_class(1)<<((44-j+1)*unit+a);
            int exact=mpz_root(r.get_mpz_t(),t.get_mpz_t(),unit);
            return r.get_ui()+!exact;
        }
        return min(S0,up(S0*(1000*j*unit),1000*unit+963*a));
    }
    void setup(){
        vector<bool> comp(Q+1);
        local.resize(Q);idx.resize(Q);model.reserve(23000);
        mpz_class pp;
        U A[2][N+1],x[N+1];
        for(int k=0;k<2;k++)for(int i=0;i<=N;i++)A[k][i]=env(k+38,i);
        for(U p=3;p<Q;p+=2)if(!comp[p]){
            for(U j=p*p;j<Q;j+=2*p)comp[j]=true;
            mpz_ui_pow_ui(pp.get_mpz_t(),p,unit);
            I b=mpz_sizeinbase(pp.get_mpz_t(),2);
            local[p]={b,beta(p,b,false),beta(p,b,true)};
            idx[p]=model.size();model.emplace_back();
            for(int k=0;k<2;k++){
                for(int a=N;a>=0;a--){
                    int y=min<int>(N,a+b);
                    if(a==N)x[a]=up(A[k][a],p-1);
                    else x[a]=up(A[k][y]+x[y],p);
                    U price=up(B(x[a])*(p*p-1),p*p-p-1);
                    if(a<width)model.back().v[k][a]=price;
                }
                for(int a=0;a<=N;a++){
                    U price=up(B(x[a])*(p*p-1),p*p-p-1);
                    add(A[k][a],p<=31?up(B(price)*4,3):price*2);
                    chk(A[k][a]<(1ull<<60));
                }
            }
        }
        chk(model.size()==22999);
    }
    const Rates* at(U q)const{
        if(q>=Q)return nullptr;
        chk(local[q].b);return &model[idx[q]];
    }
    static U mul(U a,U b){return U((B(a)*b+F-1)>>32);}
};
static MixedRates rates;
