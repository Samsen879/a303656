#include <gmpxx.h>
#include <iostream>
#include <string>
int main(){
 std::string ns,xs,ms; if(!(std::cin>>ns>>xs>>ms))return 2;
 mpz_class n(ns,16),x(xs,16),m(ms,16),a=2,b=x,z,t;
 auto mod=[&](const mpz_class &u){mpz_class v; mpz_mod(v.get_mpz_t(),u.get_mpz_t(),m.get_mpz_t());return v;};
 for(char bit:n.get_str(2)){z=mod(a*b-x);if(bit=='1'){b=mod(b*b-2);a=z;}else{a=mod(a*a-2);b=z;}}
 std::cout<<a.get_str(16)<<"\n";
}
