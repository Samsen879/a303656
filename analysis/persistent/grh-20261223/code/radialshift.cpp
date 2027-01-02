// Here: bash code/radialshift.sh
#define SIFT_LIBRARY
#include "pairedsift.cpp"
#include "radialfilter.hpp"
#include "radialpowersift.hpp"
int main(){
    for(int R:{105,15015})for(int p:{3,5,7,11,13,17,19,23,29,31,37,137,251}){
        Table t(R,251,1,2,true);
        int n=t.W.size(),b=__builtin_popcount(p)+1;
        for(int a=0;a<R;a++)t.next[a]=U(a)*p%R;
        V old(n);
        for(int i:{0,1,3,11,12})
            for(int a:{0,1,2,3,5,7,10,15,35,37,38,77,101,104})
                old[i*R+a]=1+(U((a+1)*(i+1))<<36)+a+p*i;
        V x=old,y(n),z=old;
        PowerSift test(t);
        test.step(x,y,b,p);
        test.step(z,z,b,p);
        cout<<"group "<<R<<' '<<p<<' '<<b<<' '<<t.N<<'\n';
        for(int k=0;k<n;k++){
            check(z[k]==x[k]+y[k]);
            if(x[k]||y[k]||old[k]||test.h[k]||test.upper[k])
                cout<<k<<' '<<old[k]<<' '<<x[k]<<' '<<y[k]<<' '<<test.h[k]<<' '<<test.upper[k]<<' '<<test.lower[k]<<'\n';
        }
    }
}
