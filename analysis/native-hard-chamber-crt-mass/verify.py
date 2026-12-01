from math import atanh,sqrt,log
a=atanh(sqrt(.5))
s=1/sqrt(.5)-a
assert abs(a-log(1+sqrt(2)))<1e-14
assert abs(1-a-.118626412980457)<1e-12 
assert abs(1-s-.467160024646448)<1e-12
assert abs((1-a)**2-.0140722258566)<1e-12
assert abs(atanh(sqrt(.02))-.142375643167)<1e-9
assert 6.928 < 1/sqrt(.02)-atanh(sqrt(.02)) < 6.930
