# A signed martingale moment certificate from compressed CRT seeds

This is a theoretical and finite-summary improvement for the five-row reciprocal-moment tool. It does not recompute the true integer exception rate in [#340](https://github.com/Samsen879/a303656/pull/340).

Let R_j be the normalized survivor mass martingale starting at 1, D_j its increments, v_j=E[D_j^2], and suppose on each preceding history R_{j-1}>=ell_{j-1}>0 and D_j>=-rho_j R_{j-1}, with 0<rho_j<=1. Zero-rho increments vanish. The third centered moment g of the terminal mass satisfies

    g >= sum_j [ v_j^2/rho_j - (3-(3-rho_j)*ell_{j-1})*v_j ].

For fixed preceding history set d=rho_j R_{j-1} and nu=E[D_j^2|history]. Nonnegativity of (D_j+d)*(D_j-nu/d)^2 and E[D_j|history]=0 give E[D_j^3|history] >= -d*nu+nu^2/d. Expanding the centered third moment across the step adds 3*(R_{j-1}-1)*nu. Their linear coefficient combines to (3-rho_j)*R_{j-1}-3. The bound on R_{j-1} controls this coefficient; Cauchy-Schwarz yields E[nu^2/R_{j-1}] >= (E nu)^2 since E R_{j-1}=1. Summing proves the stated inequality.

For the actual 43,127,211,631,883 block, use the common (315,35) exponent grid from #340. Given a phase and k surviving old seed cells, the expanded count is t=7k. For every projection, exact integer water filling minimizes the sum of squared cell counts subject to the global capacities and total t, and descending capacity filling maximizes it. The extrema divided by t^2 give lower and upper collision probabilities. The variance of a step is the difference of the two consecutive normalized second moments; explicitly for prefix S and new p it is

    (product_{q in S} q/(q-1)^2)/(p-1)^2
      * sum_{D subset S} (product_{q in S-D}(q-2))*(p*M_{D+p}-M_D).

Thus lower and upper projection intervals must be used in opposite directions at positive and negative terms. Do not independently maximize all signed terms. This gives a box on the increments' nonnegative variances; martingale orthogonality and the terminal projection bound give one total-variance cap. For each new row, the same v mod 7 fibre ensures a conditional atom cap of 1/(7-j) after j earlier rows. The prior atom relative to the lower bound on the surviving unnormalized mass gives the second cap. Both are valid for the same complete history.

Apply the secant reciprocal bound of [#342](https://github.com/Samsen879/a303656/pull/342) to g and the sum of the step variances. The resulting concave objective can be relaxed by dropping negative square terms and solved by filling the variance budget in descending order of the linear coefficients. All coefficients are nonnegative in the replay: the prefix lower mass bound cannot exceed its mean one, and terminal ell+u-1>=ell since u>=1. This keeps the linear relaxation rigorous even when the budget does not fill.

Run `python3 replay.py` using rational arithmetic and the standard library. Across every one of 17,316 summaries (36 phases, 1095<=k<=1575), the relaxed reciprocal excess improves by at least 0.4952% relative to #340's second-moment capacity certificate. The frozen actual selector has no smaller k. At the fixed actual seed (0,5), k=1341, the two upper numerators are 1000305734928058 and 1000299302023519 at scale 10^15. A complete enumeration for rows 43/127 at that seed verifies the exact third moment lies above the stated signed lower bound. No aggregate ppm value is asserted here.
