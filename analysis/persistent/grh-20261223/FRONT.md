# 合并读入完整流和短流

## 1. 范围及数值检查

这是 [FOLD](FOLD.md) 的补充。在计算小 top 的前缀价格时，可利用第 256 块以前的完整流，直接把更大的前缀作为一个矩形，按 $(q,p)$ 归并所有素数后再算一次 (314) 或 (317)。这样保留了方向和跨窗重叠。只在定义 BRIDGE_FUSED 时，读取器以 $2^{39}$ 为分界对旧文件检查全部 35 片的完整长度，对新文件检查前 16 片的长度，仍只准提取前 16 片。两边分别使用 .work/p 和 .work/lo 加块号与 .pack。

* [selplus.cpp](code/selplus.cpp) 提取 $q\le31$ 的 $(p,q,h,g)$，在 [front.py](code/front.py) 与每批 kept 计数相核对、逐行核旧标签和 fibrekit 真阶。新旧合并后按 [SELECTOR §3.1](SELECTOR.md) 的同一公式计价。放宽入口检查至 $p<2^{42}$、一轮不超过 65536 颗，仍检查单值小于 $2^{70}$ 或保留原小测试的限制。全部 signed 累积量绝对值小于 $16\cdot65536^2\cdot2^{90}=2^{126}$。最初确定 $E$ 的 $N$ 小于 $2^{84}$，根号分子小于 $2^{31}$，故 $N$ 乘它加 $2^{55}$ 小于 $2^{116}$。低侧分子先乘 $S$ 后除以 $1024nD$，再乘轴长时因轴长不超过 $D$，结果小于 $2^{82}$。计算 $w_i$ 的乘积至多 $D$，其它乘加与开根沿用原跨界检查。
* 对 $q\ge37$，按 (299) 和 (317) 使用 [low.cpp](code/low.cpp) 的编译选项，检查两套 $G$ 分子相同。合并块至多 1024 个，故按 [FOLD §2.1](FOLD.md) 的单轮限制同片有序对至多翻倍到 $2^{58}$ 以下。旧前缀恰有该段的全部素数轮时才允许用旧轮数相等作检查。新旧合计必须与独立的 profile 旧人数加每批的 kept 新人数相符。对每个 $s$，新旧合计的 $G$ 分子不得低于旧的三列之和。

重放入口检查，预先执行 BRIDGE 的前 256 个整块和 FOLD 的第 256 至 271 块。已有结果来自不同的编译选项，$G$ 分子不受方向识别长度影响。

~~~sh
bash code/selplus.sh 256 3 13
cmp .work/selplus_256_3_13.rows.csv code/receipts/sel.csv
cmp .work/selplus_256_3_13.csv code/receipts/sel_3_13.csv
bash code/selplus.sh 272 3 13
cmp .work/selplus_272_3_13.csv code/receipts/selplus_272_3_13.csv
python3 -I -B -S code/front.py direct 272 | cmp - code/receipts/selplus_272.txt
bash code/fused.sh 256 0 3
cmp .work/fused0_256_0_3.csv code/receipts/fused0_256_0_3.csv
python3 -I -B -S code/front.py fused .work/fused0_256_0_3.csv
~~~

前三个命令重现旧表，两次 selector 提取的上端分别为第 255、271 块末端。增加 713 颗后核 46743 颗的 $(h,g,q)$，抽样 80 颗、408 个非重复表项，另枚举 5475 个选型。最后三步在旧的 1317663 颗上核 144267292 次约数访问及 147599905709 个有序项，三个 $G$ 分子全部一致。仅为交叉检验，不重复计价。

## 2. $2^{40}$ 端点

(256,512) 的 9 批完整流合计 10025598557 颗，其中前 16 片 775705852 颗，压缩后 1298991540 字节。总数与 [FOLD §1](FOLD.md) 的独立计数差一致，$(10^7,2^{40}]$ 因而共 20601232713 颗。各批的保存部分按系列 SHA-256 验收，重放见 FOLD §§2.3–2.4。以下费用计算从第 0 块和已核对的旧数据起，不能再加一个旧表。

~~~sh
bash code/selplus.sh 512 3 13
bash code/selplus.sh 512 17 31
cmp .work/selplus_512_3_13.csv code/receipts/selplus_512_3_13.csv
cmp .work/selplus_512_17_31.csv code/receipts/selplus_512_17_31.csv
python3 -I -B -S code/front.py direct 512 | cmp - code/receipts/selplus_512.txt
bash code/fused.sh 512 2 3
cmp .work/fused0_512_2_3.csv code/receipts/fused0_512_2_3.csv
python3 -I -B -S code/front.py fused .work/fused0_512_2_3.csv
~~~

两次提取均得同一份 54727 行，新增 8697 行。每行的惰性、$(h,g,q)$ 由 fibrekit 复算且全体旧行按原序逐个相符。90 颗抽样还检验 492 项和 8411 个选型。第 2 片的 1668232 颗合计 204535359 次约数访问，257675874802 个有序项。

~~~sh
bash code/fused.sh 512 3 5
bash code/fused.sh 512 5 6
for f in fused0_512_3_5 fused0_512_5_6
do
    cmp ".work/$f.csv" "code/receipts/$f.csv"
    python3 -I -B -S code/front.py fused ".work/$f.csv"
done
~~~

第 3、4 片共 38074902 颗，2704684903 次约数访问，30454236212742 个有序项。第 5 片 36659009 颗，1910749370 次访问，43445930216515 项。两批的主程序墙钟 2966.43 与 2356.41 秒，各批最高内存 2196604 与 2272128 KiB。

第 6、7 片也逐轮合并。

~~~sh
bash code/fused.sh 512 6 7
bash code/fused.sh 512 7 8
for f in fused0_512_6_7 fused0_512_7_8
do
    cmp ".work/$f.csv" "code/receipts/$f.csv"
    python3 -I -B -S code/front.py fused ".work/$f.csv"
done
~~~

两片分别为 30321120、49760763 颗，1391028090、2056053462 次约数访问，39985917930560、68790375173769 个有序项。墙钟 1737.03、2432.25 秒，峰值 2250112、2198140 KiB。与先前 (299) 的交叉一致性检查覆盖至第 7 片。

以下第 8–15 片只计算新增部分，在最后定价时合用旧表。

~~~sh
bash code/low.sh 256 512 8 10
cmp .work/low256_512_8_10.csv code/receipts/low256_512_8_10.csv
python3 -I -B -S code/fold.py check .work/low256_512_8_10.csv
~~~

这两片共 73052845 颗，耗时 2628.48 秒，峰值 1111536 KiB。

~~~sh
bash code/low.sh 256 512 10 11
cmp .work/low256_512_10_11.csv code/receipts/low256_512_10_11.csv
python3 -I -B -S code/fold.py check .work/low256_512_10_11.csv
~~~

第 10 片 65682570 颗，耗时 2032.94 秒，峰值 936300 KiB。

~~~sh
for s in 11 12
do
    bash code/low.sh 256 512 "$s" "$((s+1))"
    file="low256_512_${s}_$((s+1)).csv"
    cmp ".work/$file" "code/receipts/$file"
    python3 -I -B -S code/fold.py check ".work/$file"
done
~~~

第 11、12 片分别为 109807595、110031706 颗。墙钟 3128.91、2889.80 秒，峰值 817004、669808 KiB。各自只合并第 256 至 511 块的新段，交叉尚须在定价时加入。

~~~sh
bash code/low.sh 256 512 13 14
cmp .work/low256_512_13_14.csv code/receipts/low256_512_13_14.csv
python3 -I -B -S code/fold.py check .work/low256_512_13_14.csv
~~~

第 13 片 94455980 颗，墙钟 2453.40 秒，峰值 565356 KiB。

~~~sh
bash code/low.sh 256 512 14 15
cmp .work/low256_512_14_15.csv code/receipts/low256_512_14_15.csv
python3 -I -B -S code/fold.py check .work/low256_512_14_15.csv
~~~

第 14 片 149207462 颗，墙钟 3919.08 秒，峰值 501084 KiB。
