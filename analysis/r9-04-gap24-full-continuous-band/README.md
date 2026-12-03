# Original Gap-24: entire continuous spectrum of the bounded real band

On the open spectral band X^(1/6) < |t| < X^(3/8), the exact
continuous contribution is O_C(a_v X^(215/384) (1+log X)^30)
= o(H a_v), where v=floor(X^(1/128)) and H=C X^(2/3). The estimate
is uniform at every real start Z in [X/3,X], separately in phases
73 and 181 mod 216, retaining both physical endpoints and the
original centered Brun weights. It includes the previously
unpaid double-high support.

The reusable step contracts each positive local line at the actual
Gaussian CM cusps, then descends to the lower squarefree-supported
level without losing the opposite-prime primitive exclusion. See
[PROOF.md](PROOF.md). The two inherited inputs are pinned:
[finite local decomposition](https://github.com/Samsen879/a303656/blob/d0328d3716569b96133b33af497f290c303416d4/analysis/r8-04-finite-steinberg-operator/PROOF.md)
and [R8 all-cusp mean and original scalar](https://github.com/Samsen879/a303656/blob/85c17a187874eb83672d8a89fd085c77c9689ea9/analysis/r8-04-gap24-continuous-spectrum-payments/LOCAL_SUPPORT_CONTINUOUS_PAYMENT.md).

Run `python3 -I -B independent_lattice_descent.py` in this directory
for the exact finite controls. They are not a numerical proof of the
uniform estimate. An independent mathematical audit checked the
local contraction, descended normalization, inherited Gaussian
mean, and radial endpoint transfer. The real discrete band and the
original every-window Boolean lower bound remain open.
