// Here: bash code/rowclip.sh 0 32
#pragma once
#include <fstream>
static ofstream clips;
namespace rc {
constexpr U scale=1<<24;
constexpr U bound[]={26987,42055,65536,102126,159146,248003,386470,602248,938501,1462494,2279048,3551507,5534417,8624443,13439722,20943511};
static U cap(U L){
    constexpr U tiny[]={3,5,7,11,13,17,19,23,29,31};
    constexpr U rest[]={37,41,43,47,53,59,61,67,71,73};
    U a=1,w=Z,best=w;
    for(U i=0;i<=10&&a<=L;i++){
        U h=w,v=a;
        for(U k=0;k<=10;k++){
            best=max(best,h);
            chk(k<10);if(v>L/rest[k])break;
            v*=rest[k];if(k)h*=2;
        }
        if(i==10)break;
        a*=tiny[i];chk(w%3==0);w=w/3*4;
    }
    chk(best<=Z*1024);
    return best;
}
static B up(B a,B d){return a/d+(a%d!=0);}
static U mincost(int j,U c,U u,U v){
    B X=B(1)<<j,P=B(u)*v;
    // ceil((27P^2/X)^(1/3)), without forming 27P^2.
    B q=27*P*(P/X)+up(27*P*(P%X),X);
    U lo=0,hi=min(u,v);
    while(lo+1<hi){
        U mid=(lo+hi)/2;
        if(B(mid)*mid*mid<q)lo=mid;
        else hi=mid;
    }
    chk(B(lo)*lo*lo<q&&(hi==min(u,v)||B(hi)*hi*hi>=q));
    return max(c,hi);
}
struct Group{
    U rows=0,vis=0,freehits=0,qrows=0,base=0,nonzero=0,linear=0,tied=0,cleared=0;
    B prelo=0,prehi=0,finalLo=0,finalHi=0,largest=0;
    U x=0,y=0,n0=0;
    void add(U u,U v,U n,int j){
        U c=gcd(u,v),m=u/c*v,X=U(1)<<j;
        B P=B(u)*v;
        chk(P<=B(m)*m&&m<X&&n<=X/m);
        rows++;vis+=n;
#ifdef CENSUS_VIEW
        chk(j>=38&&j<=43&&P<(B(1)<<56)&&n>0&&n<(1ull<<32));
        U f=critical::floors[j-38]/P;
#else
        chk(j>=23&&j<=38);
        U f=bound[j-23]/P;
#endif
        freehits+=min(f,n);
        if(n<=f){base++;return;}
        n-=f;
        B s=B(n)*scale;
        B num=X,den;
        if(m<=(U(1)<<(2*j/5))){num*=4;den=5*j*totient(m);}
        else{num*=5;den=4*m;}
        num*=scale;den*=P;
        if(num/den>=s){base++;return;}
        ++qrows;
        B a=s-up(num,den),b=s-num/den;
        chk(b>0&&b>=a&&b-a<=1);
        chk(P<=B(-1)/b/b);
        B l=P*a*a,h=P*b*b;
        chk(h>=l&&prelo+l/scale>=prelo&&prehi+up(h,scale)>=prehi);
#ifndef CENSUS_VIEW
        chk(h<=B(X)*X*scale*scale);
#endif
        prelo+=l/scale;prehi+=up(h,scale);
        B G=0,t=U(1)<<(j/2);
        auto ds=SplitRows::divs(u),dt=SplitRows::divs(v);
        for(U i:ds)for(U k:dt)G+=min(B(i)*k,B(t/(i/gcd(i,k)*k)));
        B r=B(cap(X/c))*mincost(j,c,u,v)*scale;
        B d1=(B(u)*u+B(v)*v)*scale,e1=B(j)*j*j*X;
        B d2=B(G)*scale,e2=B(200)*j*j*j*j*j;
        B L=r/Z,H=up(r,Z);
        B a1=up(d1,e1)+up(d2,e2),b1=d1/e1+d2/e2;
        L=L>a1?L-a1:0;H=H>b1?H-b1:0;
        chk(L<=H&&H-L<=3);
        if(!H)cleared++;
        B g=B(1)<<((j+2)/3);
        chk(H<=B(-1)/b/g);
        B z=g*L*a,w=g*H*b;
        if(w<l)linear++;
        else if(z<=h)tied++;
        B al=min(l,z)/scale,ah=up(min(h,w),scale);
        chk(finalHi+ah>=finalHi&&al<=ah);
        finalLo+=al;finalHi+=ah;
        if(ah)nonzero++;
        if(ah>largest){largest=ah;x=u;y=v;n0=n+f;}
    }
    void save(int j,int k){
        chk(qrows+base==rows&&nonzero<=qrows&&linear+tied<=qrows&&finalHi<=prehi);
        clips<<j<<" "<<k<<" "<<rows<<" "<<vis<<" "<<freehits<<" "<<base<<" "<<qrows
             <<" "<<cleared<<" "<<nonzero<<" "<<linear<<" "<<tied<<" "<<wide(prelo)
             <<" "<<wide(prehi)<<" "<<wide(finalLo)<<" "<<wide(finalHi)<<" "<<wide(largest)
             <<" "<<x<<" "<<y<<" "<<n0<<"\n";
    }
};
}
