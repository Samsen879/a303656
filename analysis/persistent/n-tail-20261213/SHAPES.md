# 把全尾部化为正系数的一元整除和

## 1. 精确命题（P-NTAIL-113 · PROVED）

下面证明 $\mathrm T\iff S_{\rm ratio}$。其中 $S_{\rm ratio}$ 的真值仍 **UNRESOLVED**。与 [ENERGY.md (E2)](ENERGY.md) 的等式相比，没有辅助积分或带符号的平方和。与 (E3) 相比，没有几何平均放宽。整个系统只需要每种约分阶比的一元 cyclotomic gcd 及普通一元约数和。不同阶比仍要做双线性配对。这一点不能用 Cauchy 免费去掉，见 [GRAM.md](GRAM.md)。

沿用 [TARGET.md §2](TARGET.md) 的 schedule C，写 $q$ 为 top，$\kappa_q=1/[4\delta_q(1-\delta_q)]$，$I(r)=\prod_{l\mid r,\ l\ {\rm prime}}(1-\delta_l)^{-1}$。$q$ 总是奇素数。$\sigma=(a,b)$ 遍历奇正互素数对，$t=\max(a,b)$，$\alpha=a/q^{v_q(a)},\ \beta=b/q^{v_q(b)}$，$c=ab/(\alpha\beta)$。对奇 $n\ge1$，令
$$
 C_\sigma(n)=\#\{p>10^7:p\text{ 为素数},\ p\equiv3\bmod4,\ p\nmid abn,\
                   p\mid\gcd(\Phi_{bn}(9),\Phi_{an}(25))\}.        \tag{Y1}
$$
取整数 $M\ge1$。对 $x$ 奇且 $q\nmid x$，定义
$$
 W_{\sigma,q}(x)=I(\alpha\beta x)
 \sum_{\substack{j\ge0,\ 1<ab q^j x\le M\\P^+(ab q^j x)=q}}
               \frac{C_\sigma(q^j x)}{t q^j x}.                   \tag{Y2}
$$
这里和以下均允许 $j=0$。第二个阶比 $\tau=(a',b')$ 的各量加撇。给定 $(\sigma,\tau,q)$，置 $S=\alpha\beta\alpha'\beta'$，
$$
 A=\min(t/b,t'/b'),\quad B=\min(t/a,t'/a'),\qquad
 \Gamma(u,v)=
 \frac{\min\{A\gcd(\beta u,\beta'v),B\gcd(\alpha u,\alpha'v)\}}
      {I(\gcd(\alpha\beta u,\alpha'\beta'v))}.
$$
$u,v$ 各自的全部素因子须整除 $S$，可取 1。令
$$
 X_{\sigma,u}(d)=\sum_{\substack{z\ {\rm odd},\ (z,Sq)=1\\d\mid z}}W_{\sigma,q}(uz),
 \qquad J(d)=\sum_{l\mid d}\mu(d/l)\,l/I(l).
$$
$X$ 隐含 $q,S,M$。$J$ 在奇整数上乘性，$J(1)=1$，
$J(l)=(1-\delta_l)l-1>0$ 对奇素数 $l$ 成立，
$J(l^i)=(1-\delta_l)(l^i-l^{i-1})>0$ 对 $i\ge2$ 成立。

**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。

**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。

### 1.1 相同阶比时的精确平方

记 $I_S^*(l)$ 为 $I(l)$ 只乘 $S$ 外素数的部分。若 $\sigma=\tau$，可直接把整个 $(x,y)$ 的分子化为 $(t/c)\gcd(x,y)$，因为 $a,b$ 互素。将 $S$ 取为 $\alpha\beta$，得扣掉 $\kappa_q$ 后该格全费
$$
 \frac{t}{cI(S)}
 \sum_{\substack{d\ {\rm odd}\\q\nmid d}}
 J_S(d)\left(\sum_{d\mid x} W_{\sigma,q}(x)\right)^2,\qquad
 J_S(d)=\sum_{l\mid d}\mu(d/l)l/I_S^*(l)>0 .                    \tag{Y4}
$$
这里 $I(\gcd(r,r'))=I(S) I_S^*(\gcd(x,y))$，$J_S$ 在 $S$ 上改用普通 Euler $\varphi$ 局部因子。公式同时保留同阶比下不同 $j$ 的 pair。$\sigma=(1,1)$ 给出 (E6) 的正系数平方形式。

## 2. 一次对一个阶比求费（P-NTAIL-113 续）

固定轮、第二个阶比 $\tau$。记 $Z(e)=\sum_{e\mid y}W_{\tau,q}(y)$。第一个素数用 $h,g,H,m=h/q^{v_q(h)},n'=g/q^{v_q(g)},r=[m,n']$ 表示。令
$$
 Y_r(l)=\sum_{(y,r)=l}W_{\tau,q}(y),\qquad l\mid r.
$$
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。

若 $(y,r)=l$，置
$$
 u_l=(m,\beta'l),\quad v_l=(n',\alpha'l),\quad d_l=(r,\alpha'\beta'l).
$$
三者正是把 $l$ 换成 $y$ 的结果。局部若 $v_s(y)<v_s(r)$，则 $v_s(l)=v_s(y)$，反之三种 gcd 的第一个参数的 $s$ 部都已饱和。故这一端对整个第二阶比贡献恰为
$$
 \kappa_q\frac{I(r)}{H}\sum_{l\mid r}
  \frac{Y_r(l)}{I(d_l)}\min\{u_l H/h,u_l t'/b',v_l H/g,v_l t'/a'\}.   \tag{Y5}
$$
只计算两阶比中的一个方向时对异阶比乘 2，对同阶比不乘，前者覆盖有序计费，后者已包括全部方向。

**检验。** `python3 -I -B code/shape.py` 用 Fraction 将 (Y3)、(Y5) 与原始三项最小值的 (9) 逐面板比较，另在每个相同阶比内核对 (Y4)，逐格对照 gcd 分桶。$p\le500,4000,14000$ 三个参考面板分别有 49、279、832 个惰性素数，151、1537、6844 个有序项。另用含 448 种阶格的形式面板检验 567262 个带重数有序项，含 $q=3,5,7,37$、$j=0$、两轴方向互换及重复阶。全部精确相等。

## 3. 同时核算 (9) 与 (K2)

### 3.1 算法与误差方向

`code/raydata.cpp` 对 $p=4i+3$ 分段筛素数。同一段把每个奇素数 $s$ 的倍数筛加入 $2i+1$ 的分解，即 $i=(s-1)/2\bmod s$。筛合数时用 $4i+3=0\bmod s$ 的另一列。程序要求下端 $Y$ 大于上端的平方根，所以素数本身不会误筛。分解处理至该段上界的平方根，最后余因子若非 1 必为更大的素数。由 $(p-1)/2$ 对每个不同素因子连续试除，幂仍为 1 时删除，最后的 $h,g$ 即准确阶。排序文件每行用本机小端 4 个 uint32 表示 $p,q,h,g$，不依赖结构填充。`code/rays_profile.cpp` 计半阵及粗略工作量，不用于费用证明。

`code/rays.cpp` 每次装入相同 top 的所有记录。除阶比外再按 [COMPRESS.md (K1)](COMPRESS.md) 中 $M_p^2=H_p^2/J_p$ 的最简分数分组。两个 top 幂相同则 $J_p=h_pg_p$，否则按 (K1) 枚举。按组大小降序，组大小至少 16 时，把此组作为 (Y5) 的第二端，对自身及后面所有组的每个第一端计费。否则对剩余半阵直接算三个 gcd 并按对称性还原有序计数。程序核对每次反演后各格个数之和等于该组人数，全轮最后核对还原出的有序项数。对同一阶比但 $M_p^2$ 不同的组，仍算异组，乘 2。对同一组，两个方向都直接算到。

对 (K2) 也能用 (Y5) 的分桶。给定第一端 $x$ 和第二组，$u_l,v_l,d_l$ 给出 $\sqrt{u_l v_l}$、$I(d_l)$ 及 $3\mid d_l,3\nmid u_lv_l$ 的交叉标志。长轴方向与两个 $M_p^2$ 已知，所以 (K2) 在第二端求和时恰好只需两个权重
$$
       \frac{I(r_y)}{H_y},\qquad \frac{I(r_y)}{\sqrt{J_y}} .
$$
方向不同时，两端都用第一种。方向相同时，较小 $M$ 的一端改用第二种，平局改第一端。$\kappa_q$ 和交叉标志乘数 $\eta$ 留到 Python。两端都等阶时与 (9) 真值相同，网格误差可不同。

**取整。** 令 $S_0=2^{60},B_0=2^{32}$。第二端逐标签先对 $S_0/H_y$ 和 $S_0/\sqrt{J_y}$ 取整数下整，下整加一作上界。后者用 $\lfloor\sqrt{\lfloor S_0^2/J_y\rfloor}\rfloor$，浮点起点后有整数平方两向校正。再乘 $I(r_y)$ 做外向取整。上下端点由每个标签的整数权重**分别**做 §2 反演，所以每个 gcd 格的上下界仍正确，没有作有符号的区间运算。

第一端对 (9)，记 $A,B$ 如 §1，直接将 $S_0\min(Au_l,Bv_l)/H_x$ 的有理值下整并加一包围。具体用 $A=a_0/\min(a_0,b_0),B=b_0/\min(a_0,b_0)$，长轴相反时两者都为 1，同向时另一个为两个长短比的较小者。对 (K2) 用第一端相应的 $S_0/H_x$ 或 $S_0/\sqrt{J_x}$ 的上下取整，乘 $B_0\sqrt{u_lv_l}$ 的下整或下整加一，再除以 $B_0$。两费用都再乘 $I(r_x)/I(d_l)$，外向取整到 $S_0$ 网格。非空格的两个区间相乘后下、上端点分别取整至 $2^{84}$ 网格。实际计算中各分母为正，格的质量非负。最后 `code/rays_check.py` 用 Fraction 乘 $\kappa_q$ 和 (K2) 中的 $\eta$，比较 (9) 用不到 $\eta$。

**范围。** $p\le2\cdot10^9$，各阶与 $D\le10^9$。$q=3$ 时 $r=1$，其余 $r\le2\cdot10^8$。$r$ 含至多 8 个不同奇素数（前 9 个之积 $>2\cdot10^8$）。故 $I(r)=2^z/v$ 有 $z\le16,v\le3^8$。$u_lv_l\le(2\cdot10^8)^2$，故 $B_0^2u_lv_l<2^{120}$。$\sqrt{u_lv_l}\le\sqrt{h_xg_x}\le\sqrt{J_x}\le H_x$，因此第一端放大至 $S_0 B_0$ 后的乘积在乘 $2^z$ 前小于 $2^{94}$（两因子至少为 1，上端点分别至多翻倍）。(9) 的下整分子不超过 $2^{60}\cdot 10^{18}$。枚举 $J$ 时单项小于 $10^{36}$。均用 uint128。64 位权重累加、两端乘积及总额有溢出检查，反演每一步检查不为负。大约数表用带组号的线性探查，不是用哈希指纹判断相等。

### 3.2 小窗及四亿交叉重放（P-NTAIL-114 · FINITE COMPUTATION）

`code/rays_check.py test` 对 $(20,320],(100,2000],(2000,18000],(1000,50000],(1990000,2000000]$ 的全部惰性素数，核对 fibrekit 每个 $p,q,h,g$，按每个有序项直接用 Fraction 算 (9) 及 (K2) 的平方，后者再用 $2^{130}$ 网格开平方。费用分六个 top 段、四个阶比类别和交叉标志，分别验证门槛 1、2、8、16、100000 所有下上界包含独立区间。各窗口分别有 70、516、5979、30906、404 个有序项。

对 $10^7<p\le4\cdot10^8$ 全部 10336320 个惰性素数，2083816 轮，含对角共 11009436174 项。实测 94.431 s，峰值 72100 KiB（从大前缀文件读取）。分六个 top 段均与 `code/receipts/ex400.txt`、`comp400.txt` 的独立逐对区间相交。总计按 $10^{-18}$ 网格外向取整得
$$
 0.002790834859898407\le B\le0.002790834859991901,\qquad
 0.003949149912423438\le\mathcal D\le0.003949149912652899.
$$
两端计数及 (9) 的含义同 [HEIGHT.md](HEIGHT.md)，$\mathcal D$ 同 (K9)。附录收据为 `code/receipts/ry400.csv`。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
for name in raydata rays_profile rays
do
    g++ -O3 -std=c++17 -Wall -Wextra code/$name.cpp -o .work/$name
done
python3 -I -B code/rays_check.py test .work/raydata .work/rays
timeout 1600 .work/raydata 10000000 2000000000 .work/rays2b.bin
sha256sum .work/rays2b.bin
timeout 300 .work/rays_profile .work/rays2b.bin
timeout 1400 .work/rays .work/rays2b.bin 400000000 16 > .work/ry400.csv
cmp .work/ry400.csv code/receipts/ry400.csv
python3 -I -B code/rays_check.py summary .work/ry400.csv
```

### 3.3 二十亿的所有 top 和全部交叉项（P-NTAIL-115 · FINITE COMPUTATION）

现在令 $Y=2000000000$，$A$ 为 $10^7<p\le Y$ 的全部惰性素数。48780228 个标签，8972994 个非空轮，最大轮 20361 个。共有 **137318399654 个同轮有序项**，包含自配对。程序处理 257468 个大组、1468860005 个反演约数格、531158053 个直接半阵项。外向端点均乘 $10^{-18}$，行间先合计有理数再取整。

|top|有序项数|$B$ 下|$B$ 上|$\mathcal D$ 下|$\mathcal D$ 上|
|---|---:|---:|---:|---:|---:|
|3|4|1279|1280|1279|1280|
|5–31|17409584|185708848225950|185708848233289|317065264549645|317065264565601|
|37–97|1012449515|945033387372155|945033387438569|1457659841544869|1457659841691503|
|101–997|48232932285|2826320644380341|2826320644694718|3840239275387923|3840239276069806|
|1009–9973|68299131456|463379032589238|463379032664416|566218435215442|566218435370067|
|大于 9973|19756476810|30897209711672|30897209718120|34865623234800|34865623247176|
|全部|137318399654|4451339122280637|4451339122750389|6216048439933961|6216048440945430|

按 (Y3) 的阶比拆分，其中两端 $h=g$、仅一端 $h=g$、两个相同的不等阶比、两个不同的不等阶比的原价分别至多
$$
 (1133431507327448,\ 1465903723145448,\ 812802758574927,\ 1039201133702567)
                  \cdot10^{-18}.
$$
故仅以等阶估算两端，会漏掉此窗原价的 74% 以上。该百分比是有限窗事实，无外推。

**双重前缀。** 承接 [COMPRESS.md §6](COMPRESS.md) 的 $D\le300001$ 完整证书，增加 $p>Y,\ D\le300001$ 的全部惰性素数，所得面板记为 $A_*$。按 [HEIGHT.md (H1)–(H3)](HEIGHT.md) 把 $Y$ 改为二十亿后，还有 5 个非单位 signed gcd，其中 $D=207513,217155,259653$ 的计数上界为 0。余下两项上界均为 1，与直接阶计数一致：
$$
 (p,h,g,q)=(8705089891,178215,35643,109),\quad
          (5415470351,295121,295121,701).
$$
两轮在 $A$ 中分别有 14610、18305 项。对每项用有理数求 (9) 和 (K2) 的平方，均对正值在 $10^{-30}$ 网格向外取整，含两方向及两对角共 65832 项。两种增量的上端点分别为
$$
         (106356970104174088615853,\ 133515883017847247300543)
          \cdot10^{-30},
$$
下端可各减 $65832\cdot10^{-30}$。因此
$$
       B(A_*)\le0.004451445479720493,\quad
       \mathcal D(A_*)\le0.006216181956828448 .                   \tag{Y6}
$$

**重放。** §3.2 的排序文件 SHA-256 为 `ed6a2b0bfaac79a1e896e7d2460fa5b5d3ec299ce38a852d0b4b3e30e65733c0`，780483648 字节，不提交。生成用 151.949 s、770044 KiB。二十亿费用用 501.378 s、236196 KiB。以下接在 §3.2 的重放后，$D$ 的完备枚举重算另依 COMPRESS.md §6 和 HEIGHT.md §4 的两个区间，`rays_cross.py` 只消费那两段收据，不能单独排除遗漏行。

```sh
timeout 3600 .work/rays .work/rays2b.bin 2000000000 16 > .work/rays2b.csv
cmp .work/rays2b.csv code/receipts/rays2b.csv
python3 -I -B code/rays_check.py summary code/receipts/ry400.csv .work/rays2b.csv
python3 -I -B code/rays_cross.py .work/rays2b.bin .work/rays2b.csv
```

## 4. 一个只读大整数 gcd 高度的剩余输入（P-NTAIL-116 · CONDITIONAL）

令 $a_*$ 为 §3.3 的 $A_*$ 按精确阶对计的重数。用 $\mathcal Y(f)$ 表示对任何非负有限重数 $f(h,g)$ 用 (Y3) 的左侧求值，(Y2) 中的 $C_\sigma(n)$ 换成 $f(bn,an)$，$M$ 取到容纳全部非零阶。令 $Y=2000000000$，按 [HEIGHT.md (H1)–(H3)](HEIGHT.md) 计算 $b_Y(h,g)$。对每个整数 $M\ge1$，令
$$
             v_M(h,g)=\mathbf1_{\{300001<[h,g]\le M\}} b_Y(h,g),
$$
只取奇正整数阶对。固定前缀以外不须分解 signed gcd。

**假设 $S_*$ 逐字为**　对每个整数 $M\ge1$，
$$
       \mathcal Y(v_M)+2\sum_x L_{A_*}(x)v_M(x)
                          \le 0.039548554520279507 .                \tag{Y7}
$$
这里 $x=(h,g)$，$L_{A_*}$ 是 [COMPRESS.md §4](COMPRESS.md) 对 $A_*$ 的原价单端函数，用 (Y5) 也能精确计算。**结论为 T。** 任一有限新集都包含在 $A_*$ 和某个 $v_M$ 逐格控制的剩余集之并。由非负性、(Y6)、(Y7) 得总价 $\le11/250$。严格性仍由再添一颗新惰性素数得到。若把 $v_M$ 中的 $b_Y$ 换成 (Y1) 在新下端 $Y$ 的准确计数，并把右端换成 $11/250-\mathcal Y(a_*)$，则同一论证及反向取实际面板给出**等价**输入。

**另一独立假设 $S_{*,2}$ 逐字为**　对每个整数 $M\ge1$，有 $\mathcal D(v_M)\le0.018247734229$，其中 $\mathcal D$ 按 (K1)、(K9) 定义。**该假设推出 (Y7)**。以 $t=0.018247734229$，用 (K3)、(K9) 对两个方向都放宽得
$$
 \mathcal Y(v_M)+2\sum_xL_{A_*}(x)v_M(x)
        \le t+2\sqrt{0.006216181956828448\,t}
        <0.039548554520279507 .
$$
末式用两边减 $t$ 后平方。若只扣除 $A$，不扣共同阶窗，则同证对 $1<D\le M$ 上的 $b_Y$ 可用 $0.018247945839$，取 §3.3 表中 $A$ 的上端点。直接 (Y7) 比先对余项使用 (K2) 再要求同一个右端的输入弱，比较是逐项的，未把不同 $Y$ 下的两个数值门槛直接比较。这些假设均未证明，适用性与 (Y3) 一样，对任意固定 targets 和所有先前历史共用。
