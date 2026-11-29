# An exact 151-adic obstruction to one H91 t_H+9 norm chart

Set y+w*sqrt(250)=(39480499+2496966*sqrt(250))^m, Z=2yw and t_H=500Z^4+180Z^2. The particular norm chart with rational eta^2=1+(100/3)Z^2 would give t_H+9=(9/20)*(eta^2+9)*(eta^2+1), a product of rational Gaussian norms. Its auxiliary square requirement is essential.

For every exponent m=6 mod 2265, the unit has the certified period 2265 modulo 151^2. The required eta^2 residue is 151*80 mod 151^2, hence has odd 151-adic valuation and cannot be a rational square. Nevertheless t_H+9 is 7622=9487^2 mod 151^2 with nonzero root mod 151, so the actual remainder is a square over Q_151. This strictly distinguishes failure of the chart from a local obstruction to the norm itself.

The simultaneous prescribed phase m=40 mod 1209556 is compatible (the two periods are coprime) and gives the separate e=73 guard 2t_H+73=4259*4017 modulo 4259^2. The e=73 edge remains an odd valuation at the inert prime 4259; the chart test did not alter the exponent or discard that guard. The neighboring positive identity t_H+17=(20Z^2+4)^2+(10Z^2+1)^2 also holds identically. In a relaxed model without the doubling condition, Z=6/5 has H^2=1+250Z^2=19^2 and eta^2=49, giving t_H+9=3^2+36^2; neither (1+H)/2 nor (1-H)/2 is a rational square, so this does not yield an actual doubled Pell parameter. No claim about other Gaussian norm charts or a tenth positive is made.

Run `python3 pell_chart.py` for the independent standard-library modular replay.
