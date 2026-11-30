#include <gmpxx.h>
#include <iostream>
using Z=mpz_class;
Z matrix_clock(unsigned long a,unsigned long b,Z exponent){
  Z mod,base,val,tmp;
  mpz_ui_pow_ui(mod.get_mpz_t(),a,25UL*696150UL);
  mod-=1;
  mpz_ui_pow_ui(base.get_mpz_t(),b,696150);
  mpz_powm(val.get_mpz_t(),base.get_mpz_t(),exponent.get_mpz_t(),mod.get_mpz_t());
  val-=1;
  mpz_gcd(tmp.get_mpz_t(),val.get_mpz_t(),mod.get_mpz_t());return tmp;
}
int main(){
  Z w=Z(25)*8965133,j=w*3*19*239*9497;
  std::cout<<matrix_clock(3,5,w)<<"\n"<<matrix_clock(5,3,j)<<"\n";
}
