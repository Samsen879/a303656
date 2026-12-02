#include <gmpxx.h>
#include <iostream>
#include <vector>
using Z=mpz_class;
int main(int argc,char **argv){
  if(argc!=2)return 1; int s=std::stoi(argv[1]); if(s<2||s>64)return 2;
  Z R,L,P=1; unsigned n; size_t updates=0;
  if(!(std::cin>>std::hex>>R)||R<=1)return 3;
  auto mod=[&](Z &x){mpz_mod(x.get_mpz_t(),x.get_mpz_t(),R.get_mpz_t());};
  while(std::cin>>std::hex>>L>>std::dec>>n){
    if(L<=0||!n)return 4; unsigned blocks=n/s;
    if(blocks){
      std::vector<Z> d(s+1); Z a=L; mod(a);
      for(int k=0;k<=s;k++){Z x=a; d[k]=1;for(int i=0;i<s;i++,x++){d[k]*=x;mod(d[k]);updates++;}a+=s;}
      for(int j=1;j<=s;j++)for(int i=s;i>=j;i--) {d[i]-=d[i-1];mod(d[i]);}
      for(unsigned b=0;b<blocks;b++){
        P*=d[0];mod(P);updates++;
        for(int j=0;j<s;j++){d[j]+=d[j+1];if(d[j]>=R)d[j]-=R;}
      }
    }
    Z y=L+s*blocks;mod(y);
    for(unsigned i=s*blocks;i<n;i++,y++){P*=y;mod(P);updates++;}
  }
  if(!std::cin.eof())return 5;
  Z g;mpz_gcd(g.get_mpz_t(),R.get_mpz_t(),P.get_mpz_t());
  std::cout<<g.get_str(16)<<" "<<updates<<"\n";
}
