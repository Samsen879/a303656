// Here: bash code/actualcurve.sh
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <numeric>
#include <vector>
#include <sys/resource.h>
using I = int64_t;
I powp(I a,I n,I p) {
    I z=1;
    while(n){if(n&1) z=z*a%p; n>>=1; a=a*a%p;}
    return z;
}
// For 2*x,2*y lifted to the top, count 3*9^x+25^y = z modulo p.
void label(I p,I h,I g,I r,I q,I z){
    assert(10000000<p&&p<50000000&&p%4==3&&q*r==std::lcm(h,g));
    assert(h%q==0&&g%q==0&&std::gcd(r,q)==1);
    const I dh=h/q,dg=g/q;
    assert(dh==std::gcd(h,r)&&dg==std::gcd(g,r));
    assert(powp(9,h,p)==1&&powp(25,g,p)==1);
    std::vector<int> seen(p,-1);
    std::vector<I> count(dh*dg);
    I x=3,y=1,n=0;
    for(I i=0;i<h;++i){
        assert(seen[x]<0);
        seen[x]=int(i);
        x=(9*x)%p;
    }
    for(I j=0;j<g;++j){
        I a=(p+z-y)%p;
        I i=seen[a];
        if(i>=0){
            assert(a!=0&&a==3*powp(9,i,p)%p);
            ++count[(i%dh)*dg+j%dg];++n;
        }
        y=(25*y)%p;
        assert(y!=1||j==g-1);
    }
    assert(x==3&&y==1);
    assert(*std::max_element(count.begin(),count.end())<=q);
    std::printf("%ld %ld %ld %ld %ld %ld %ld",p,h,g,r,q,z,n);
    for(I a:count) std::printf(" %ld",a);
    std::puts("");
}
int main(){
    label(18999451,1055525,42221,25,42221,4);
    label(14777351,1477735,1477735,35,42221,4);
    label(26599231,4433205,886641,105,42221,4);
    label(44332051,7388675,1477735,175,42221,4);
    label(24425171,2442517,2442517,77,31721,8);
    label(46629871,3330705,3330705,105,31721,8);
    label(10467931,5233965,1046793,165,31721,8);
    label(14655103,2442517,666141,231,31721,8);
    struct rusage r{};
    getrusage(RUSAGE_SELF,&r);
    std::fprintf(stderr,"cpu %.4f rss %ld\n",double(std::clock())/CLOCKS_PER_SEC,r.ru_maxrss);
}
