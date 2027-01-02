// Replay from here: TMPDIR="$PWD/.work" bash code/bridgesift_audit.sh
#define BRIDGESIFT_HIGH_LIBRARY
#include "bridgesift_high.cpp"
int main(){
    constexpr int n=7;
    const Band bands[]={ {3,1,{257,263,269,271}}, {4,2,{277,281,283,293,307,311}} };
    for(int H:{105,429,1155,2415}){
        Transform tr(H);
        for(int g:{1,3}){
            vector<int> idx;
            V e((n+1)*H),t(e),d(e);
            for(int a=0;a<H;a++)if(gcd(a,H)==g){
                idx.push_back(a);
                U z=0;
                for(int i=n;i>=0;i--){
                    z+=1+(17*a+31*i+3*a*i)%9;
                    e[i*H+a]=z*(S/1024);
                    t[i*H+a]=((9-i)*8+(5*a+3*i)%7)*(S/1024);
                    d[i*H+a]=((9-i)*3+(5*a+7*i)%11)*(S/1024);
                }
            }
            Rows E(e,idx,n,H,true),D(d,idx,n,H,false),T(t,idx,n,H,false);
            for(const auto& band:bands){
                Coef f=tr.coeff(band);
                E.step(f,true);D.step(f,false);T.step(f,false);
                U rho=divround<true>(B(Ms)*f.k,f.w);
                cout<<H<<' '<<g<<' '<<band.h<<' '<<f.s<<' '<<f.c<<' '<<f.w<<' '<<f.k;
                for(int code:{-11,11,143}){
                    B sum=0;
                    for(int j=0;j<=n;j++){
                        int i=max(0,n-f.b-j);
                        inc(sum,price(E[j],D[i],T[i],rho,code));
                    }
                    cout<<' '<<wide(sum*idx.size()*f.w);
                }
                cout<<'\n';
            }
        }
    }
}
