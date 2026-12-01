#include <array>
#include <cstdint>
#include <cassert>
#include <cstdio>
#include <algorithm>
#include <climits>
using I=long long;
int pp(int a,int e,int p){int b=1;for(;e;e>>=1,a=a*a%p)if(e&1)b=b*a%p;return b;}
int main(){
 for(int c=0;c<2;c++)for(int d=0;d<18;d++){
   unsigned L[315][11]={},R[315][71]={};int target[21][7];
   for(int u=0;u<315;u++)for(int v=0;v<5;v++){
     int x=(pp(3,c+2*u,11)+pp(5,d+18*v,11))%11;
     int y=(pp(3,c+2*u,71)+pp(5,d+18*v,71))%71;
     L[u][x]|=1u<<v;R[u][y]|=1u<<v;
   }
   for(int i=0;i<21;i++)for(int v=0;v<7;v++)target[i][v]=(pp(3,c+2*i,43)+pp(5,d+18*v,43))%43;
   I best=LLONG_MAX;int states=0;
   int l=(c+d)%2?934000:958000, b=(c+d)%2?1002500:1004000;
   for(int x=0;x<11;x++)for(int y=0;y<71;y++){
     int all[21]={},t9[9][21]={},t15[15][21]={},ov[9][15][21]={};
     for(int u=0;u<315;u++){
       int h=5-__builtin_popcount(L[u][x]|R[u][y]);
       int i=u%21, j=u%9, k=u%15;
       all[i]+=h;t9[j][i]+=h;t15[k][i]+=h;ov[j][k][i]+=h;
     }
     for(int j=-1;j<9;j++)for(int k=-1;k<15;k++){
       int H[43]={},n=0;
       for(int i=0;i<21;i++){
         int v=all[i]-(j<0?0:t9[j][i])-(k<0?0:t15[k][i])+((j<0||k<0)?0:ov[j][k][i]);
         n+=v;
         for(int z:target[i])H[z]+=v;
       }
       if(n<1095)continue;
       states++;
       int subtotal=0;I js=0;
       for(int v:H){
         subtotal+=v;
         I m=(43000000LL*(7*n-v))/(294*n);
         if(m>b){I x=m-b;js+=(m-l)*x*x/m;}
       }
       assert(subtotal==7*n);best=std::min(best,js);
     }
   }
   assert(states==124960&&best==((c+d)%2?51873836:31529377));
   std::printf("%d %d %d %lld\n",c,d,states,best);
 }
}
