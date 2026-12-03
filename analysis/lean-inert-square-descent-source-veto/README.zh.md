# A303656 原菜单源行的无界失败证明

冻结基线为 `Samsen879/a303656 @ 21ca85cc4eb2058ea165ceedabeb60425532a54d`。
新增两份 Lean 源。通用下降只导入 Std。原菜单适配依赖 #3532 未修改的三份源，
重用它们的平方类转移、标签与无界性定理。

## 精确量词和下降

`Anisotropic p` 表示对所有自然数 \(x,y\)，
\(p\mid x^2+y^2\) 蕴含 \(p\mid x\) 且 \(p\mid y\)。
`Cancels p k` 表示对每个自然数 \(z\)，
\(p\mid kz\) 蕴含 \(p\mid z\)。

`no_square_sum` 对任意 \(p,k,u\in\mathbb N\) 成立。
若 \(2\le p\)、上述两个性质成立且 \(0<u\)，
则不存在自然数 \(x,y\) 满足 \(pk u^2=x^2+y^2\)。
包中提供两个具体入口：

- `no_square_sum_of_prime_product` 取显式素性乘积律
  \(p\mid st\Rightarrow p\mid s\lor p\mid t\) 与 \(p\nmid k\)。
- `no_square_sum_of_inverse` 取显式单位证书 \(ki\equiv1\pmod p\)。
  原菜单适配使用此入口。模 7 的 \(k=1,6\) 分别取逆元 \(1,6\)。
  模 3 的 \(k=1,2\) 分别取逆元 \(1,2\)。

若存在等式，先写 \(x=pa,y=pb\)，消去一个 \(p\) 得
\(ku^2=p(a^2+b^2)\)。乘积消去给 \(p\mid u^2\)；
把第二个平方坐标取零，再用同一个各向异性条件得到 \(p\mid u\)。
写 \(u=pw\)，则 \(0<w<u\) 且 \(pk w^2=a^2+b^2\)。
`descend` 直接证明这一严格下降，`no_square_sum` 对 \(u\) 强归纳。
这里没有枚举 \(u\)。对模数 3、7 的有限余数核验分别只检查
\(\mathrm{Fin}\,3\) 和 \(\mathrm{Fin}\,7\) 的两坐标。
将任意自然数坐标缩回对应余数后才调用有限检查。

## 原菜单范围

以下每一行的整体结论都假设正自然坐标 \(u,v\)。

| 完整平方类等式 | 成立的源行失败 | 仍然成功的目标 |
| --- | --- | --- |
| \(n=4+7u^2=32+42v^2\) | 标签 \((1,0),(3,1)\) | 两个移位 28 标签 \((1,2),(3,0)\) |
| \(n=82+7u^2=26+42v^2\) | 标签 \((4,0),(0,2)\) | 移位 34 标签 \((2,2)\) |
| \(n=4+3u^2=10+6v^2\) | 标签 \((1,0),(2,0)\) | 移位 8 标签 \((1,1)\) |

`layer28_arbitrarilyLarge` 与 `layer34_arbitrarilyLarge`
分别对每个自然数下界 \(N\)，给出 \(n\ge N\) 的自然数，
同时满足相应精确层等式、两个源行失败与目标标签成功。
28 层复用已证明严格增长的 \((10,4)\) 轨道。34 层直接复用
上游 `NativeTransfer34.arbitrarilyLarge`，无需再证其递推。
3/6 层结论对所有满足等式的正坐标成立，并以原整数 \(16\) 实例化。
这里没有为 3/6 层额外声明无界性或轨道分类。

两个反控均在 Lean 内核证明。模 5 不满足各向异性，
\(5=1^2+2^2\) 是真实见证。模 7 满足各向异性，但当 \(k=7\)
时原结论失效，\(7\cdot7\cdot1^2=7^2+0^2\)。

## 来源与校验

上游为 #3532 head `227bc53f95a05210b630802a1a7f68f43d9e251f`。
三份依赖逐字节保持不变，并与该提交公开的 SHA-256 清单核对。

| 文件 | SHA-256 |
| --- | --- |
| `upstream/SquareclassTransfer.lean` | `e9eb5a0aab5652dc55a7a18de601cdea35896d573a6cd9fd0777db427fdfbaf3` |
| `upstream/OriginalSquareclass.lean` | `45b0b83bac6da3a35501edc351927dae1617af4f5b5a5d70a08b5dff5a90b12a` |
| `upstream/NativeTransfer34.lean` | `261e69416114ec1c1c86ef6e1d3f7da95888d11f6992d1c52eec60d49abc96dd` |

[固定的 #3532 源目录](https://github.com/Samsen879/a303656/tree/227bc53f95a05210b630802a1a7f68f43d9e251f/analysis/lean-weighted-squareclass-transfer-28-34)

已编译的无界结论覆盖上述两条指定正层和 3/6 的条件转移。
没有使用全部正 Pell 解的轨道分类，且没有形式化一般惰性素数判别
或不带单位假设的合数推广。本证明不处理 70/42 JR4 或原猜想。
声明级公理日志为 `LEAN_OUTPUT.txt`，只出现 `propext` 与
`Quot.sound`。闭合模数表由内核检查 `by decide`。

## 冷复验

在解包目录运行：

```sh
bash replay.sh
```

若编译器不在 PATH，使用 `LEAN=/absolute/path/to/lean bash replay.sh`。
脚本验证完整源哈希和工具链版本，在新临时目录从源编译，最后把
新增声明的完整输出与 `LEAN_OUTPUT.txt` 逐字节比对。

实际使用 Lean 4.28.0，x86_64-unknown-linux-gnu，Release，
提交 `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`。
官方 Linux 发布件 SHA-256 为
`ceb3a3f844f7aebf63245e2b51c28d5b0ed38942c19f93cf3febd520302160bd`。
