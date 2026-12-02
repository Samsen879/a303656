# Relative rational norm certificate for the original frozen quotient

**同一个余因子 \(C=D/101\) 可以降为 \(\mathbb Q(\sqrt{31})\) 中一个显式原始整数的范数。** 这给出一个无需已知 \(\sqrt{-1}\bmod C\) 的正证书接口。若找到相对有理范数见证，只需在其**分母平方**模数上做高斯 gcd，即可恢复整数两平方坐标。另有一个严格障碍：把见证限制为代数整数，会漏掉真正的高斯范数，即使遍历整个全正单位轨道。

在原冻结 \(k=6721\)，尚未找到这个有理见证，也没有新的奇赋值惰性因子。第十项仍未判定。

### 原余因子的精确降阶

写 \(s=\sqrt{31}\)，\(H=9+50Z^2\)。原冻结轨道满足 \(Z\equiv72\pmod{101}\)，故 \(H\equiv1659\pmod{5050}\)。令 \(\ell=(H-1659)/5050\)，则
\[
\gamma=\frac{H+s}{73-3s}
      =(24+73\ell)+(1+3\ell)s=a+bs,
\qquad
N(\gamma)=C=5050\ell^2+3318\ell+545.
\]
因为 \(3a-73b=-1\)，有 \(\gcd(b,C)=1\)。因此在最大整环 \(\mathbb Z[s]\) 中
\[
\mathbb Z[s]/(\gamma)\cong\mathbb Z/C\mathbb Z,\qquad
s\longmapsto-ab^{-1}\equiv-H\pmod C.
\]
最后一个等式由 \((73-3s)\gamma=H+s\) 直接得到。乘任意单位不会改变理想 \((\gamma)\)，所以**换单位代表不会产生一个新的商环根**。已知的商环数据仍是 \(H^2\equiv31\)，而 #963 只保证 *若有高斯见证，其取向正确*。

### 无需 \(\sqrt{-1}\bmod C\) 的正证书

若给出 \(u,v\in\mathbb Q(s)\) 使 \(u^2+v^2=\gamma\)，取 \(u+iv\) 沿 \(s\mapsto-s\) 的相对范数，得到
\[
w=(A+iB)/d\in\mathbb Q(i),\qquad A^2+B^2=Cd^2.
\]
先约掉 \(\gcd(A,B,d)\)。若 \(d>1\)，则 \(\gcd(B,d)=1\)，否则同一素数也会整除 \(A\)。取 \(r=AB^{-1}\bmod d^2\)。此时 \(r^2\equiv-1\pmod{d^2}\)，且
\[
\Delta=\gcd_{\mathbb Z[i]}(d^2,r+i)
\]
的范数恰为 \(d^2\)，因为理想 \((d^2,r+i)\) 是代入 \(i\mapsto-r\) 的核。又有 \(\Delta\mid A+iB\)，故 \((A+iB)/\Delta\) 就是范数为 \(C\) 的高斯整数。\(d=1\) 时直接返回。这是对所给见证位长的多项式时间复验和恢复算法，无需求 \(C\) 的因子或模根。

**不能把这一步改成只找整见证。** 在同一商形式的非 Pell 对照 \(Z=72\) 上，\(\ell=51\)，\(\gamma=3747+154s\)，\(C=13304813\)。有理见证为
\[
u=\frac{742+77s}{20},\qquad v=\frac{171-154s}{20}.
\]
相对范数约分为 \((13409+12362i)/5\)。只在模 \(25\) 上计算，得到 \(r=7\)、\(\Delta=-3-4i\)，最终恢复 \(-3587+662i\)。乘回已知范数 \(101\) 和 \(10\) 的因子，得到真实整数等式
\[
t+10=106563^2+45631^2.
\]

但这个 \(\gamma\) **没有**从 \(\mathbb Q(i,s)\) 最大整环来的积分相对范数见证。否则对同一代数整数取到 \(\mathbb Q(is)\) 的相对范数，会给出一个范数为 \(C\) 的整数，从而有 \(4C=x^2+31y^2,\ x\equiv y\pmod2\)。下方代码精确排除 \(0\le y\le1310\) 的全部可能。这个障碍也覆盖全正单位轨道：基本全正单位 \(\varepsilon=1520+273s\) 本身是积分单位 \((39+7s)/(1+i)\) 的相对范数。后者的整性可由 \(\omega=(1+is)/2\) 和展开式 \(23-7\omega-i(16+7\omega)\) 验证。故乘 \(\varepsilon^j\) 前后的积分可提升性等价。

严格反控使用原冻结 \(k=0\) 的**同一个商** \(C=D/101\)。模 \(302851^2\) 的余数是 \(231654\cdot302851\)，所以 \(v_{302851}(C)=1\)，确为非范数。一正一反都使用上述商形式。正控没有计入冻结正项。


## Replay

Run `python3 -I -S -B replay.py`. The literal k=6721 quotient remains undecided. The positive control is not on the frozen Pell orbit, and no tenth protected positive is claimed.
