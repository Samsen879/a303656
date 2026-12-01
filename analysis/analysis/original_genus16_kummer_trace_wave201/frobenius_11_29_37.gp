default(parisizemax,1000000000)
h=Polrev([0, 7, 2, 3, 2, 6, 4, 9, 8, 8, 5, 7, 5, 3, 7, 3, 8, 3, 9, 9, 4, 8, 8, 2, 7, 5, 4, 3, 1, 1, 1, 7, 3, 1, 8])*Mod(1,11);
c=hyperellcharpoly(h); ans=[subst(c,x,1),subst(c,x,-1)];
if(ans != [68989772900757760, 33540102235790080],error("Frobenius mismatch at 11")); print(11," ",ans);
h=Polrev([0, 19, 15, 25, 20, 28, 14, 14, 14, 0, 10, 14, 5, 9, 7, 18, 26, 12, 12, 19, 24, 15, 25, 22, 4, 13, 8, 26, 6, 21, 4, 4, 26, 10, 5])*Mod(1,29);
c=hyperellcharpoly(h); ans=[subst(c,x,1),subst(c,x,-1)];
if(ans != [211625269628628265701120, 323885187517692903693600],error("Frobenius mismatch at 29")); print(29," ",ans);
h=Polrev([0, 24, 30, 16, 5, 31, 25, 14, 7, 26, 28, 2, 14, 13, 6, 9, 9, 14, 36, 12, 20, 26, 17, 24, 20, 33, 26, 13, 35, 11, 18, 7, 21, 31, 26])*Mod(1,37);
c=hyperellcharpoly(h); ans=[subst(c,x,1),subst(c,x,-1)];
if(ans != [11206447986102837091433472, 13853085900882160599113728],error("Frobenius mismatch at 37")); print(37," ",ans);