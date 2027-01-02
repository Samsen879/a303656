// Replay from here: TMPDIR="$PWD/.work" bash code/siftreal_audit.sh
#define SIFTREAL_LIBRARY
#include "siftreal.cpp"
// Compare both modular powers against GMP on edge values and a fixed
// deterministic collection covering all permitted binary exponents.
int main(){
    using namespace siftreal;
    U state=0xBB119977EE554433ULL;
    int hits=0;
    for(int t=0;t<5000;t++){
        U m[block],p[block],u[block],r[block],s[block],a[block],b[block];
        for(int i=0;i<block;i++){
            state^=state<<13;state^=state>>7;state^=state<<17;
            int j=40+(t+i)%4;
            U w=(U(1)<<j)-1;
            U lo=w+1;
            m[i]=lo+((t<16?(t%2?w-(t>>1):U(t>>1)):state&w)|1);
            p[i]=2*m[i]+1;
            u[i]=1;
            for(int k=0;k<6;k++)u[i]*=2-p[i]*u[i];
            u[i]=-u[i];
            check(u[i]*p[i]==~U(0));
            r[i]=(-p[i])%p[i];
            s[i]=(U(1)<<52)%p[i];
        }
        plain_power(m,p,u,r,a);
#ifndef SIFTREAL_PORTABLE
        if(packed)packed_power(m,p,u,s,b);
#endif
        for(int i=0;i<block;i++){
            Z x=2,exp=m[i],mod=p[i];
            mpz_powm(x.get_mpz_t(),x.get_mpz_t(),exp.get_mpz_t(),mod.get_mpz_t());
            check(a[i]<2*p[i]&&a[i]%p[i]==(x*r[i])%mod);
#ifndef SIFTREAL_PORTABLE
            if(packed)check(b[i]<3*p[i]&&b[i]%p[i]==(x*s[i])%mod);
#endif
            hits++;
        }
    }
    cout<<"GMP modular powers "<<hits<<" ok"<<endl;
    cerr<<"IFMA checked "<<(packed?hits:0)<<endl;
}
