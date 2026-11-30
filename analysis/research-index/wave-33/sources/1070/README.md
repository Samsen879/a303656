# 原 rank‑7 全部 h=81：两根类零解

在严格固定的原 \(N=3^{540}+5^{270}+7986363-3^{113}-5^{200}\) 上，若原坐标有一项被 \(5^{81}\) 整除，除以共同因子 21 后仍满足同一门。令 \(n=N/441\)、\(M=5^{162}\)，另一坐标的绝对值只能取 \(r+Mt\)，其中 \(r\) 为模 \(M\) 的两个单位平方根之一，\(0\le t\le\lfloor(\lfloor\sqrt n\rfloor-r)/M\rfloor\)。候选最终用精确 GMP 整数平方判定。没有覆盖低于此估值的任意表示，原余因子 C 仍 UNKNOWN。

两根类的完整闭区间分成 8 个首尾相接的分片，实际处理 370,176,438,568,939 个原地址所属区间；CRT 访址 181,965,840,108 次，精确平方判定 1,776,510,908 次，无真解。`verify_shards.py` 枚举五个下一位而非复用 C++ 的逆元提取规则重建两个单位根，从原半径重算边界，并确认八份独立落盘的计数与扫描收据完全并齐。

算法使用 [#1063](https://github.com/Samsen879/a303656/pull/1063) 的模 37 小桶，在已验证的三个局部窗/分片正反控上与两组 CRT 和精确开平方一致。`benchmark.txt` 是这份发布的重跑证据。无需信任经验密度或区间外推。

```bash
g++ -O3 -std=c++17 third81-full.cpp -lgmpxx -lgmp -o third81-full
# 无参数运行全套有限正反控；再逐个重跑 2×4 分片。
./third81-full
for root in 0 1; do
  for shard in 0 1 2 3; do
    ./third81-full "$root" "$shard" 4 confirmed-run > "root${root}_shard${shard}.out"
  done
done
python3 -I -S -B verify_shards.py
```
