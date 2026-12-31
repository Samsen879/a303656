# 研究快照与审阅顺序

**C 档，(5600) 待证。** 本次按要求停止研究，保留截至交接时的全部研究稿、程序、收据和失败记录。先读 [REPORT §§1–4](REPORT.md) 的精确陈述，再读 [CORRECTION](CORRECTION.md) 和 [SHAREDCUT](SHAREDCUT.md)。假设沿用 P212 两族 Dedekind zeta 的 GRH。冻结结论的状态不变。

## 主线与限制

- [GRH](GRH.md) 区分实算、模型和尾部预算。外推没有给出 D 档的充分证据，也不能充当尾部上界。
- [CORRECTION](CORRECTION.md) 撤回 (1149) 原系数产生的旧估价。正确系数为 9/r。按 [TRIANGLE47](TRIANGLE47.md)、[RADICALDISC](RADICALDISC.md)、[TRIANGLE88](TRIANGLE88.md) 和 [FULLMASS](FULLMASS.md) 核对更新路径。对基线 (R18) 的尺度计数问题用 [PACKETWIDTH](PACKETWIDTH.md) 单独处理。
- [SHAREDNORM](SHAREDNORM.md) 与 [SHAREDCUT](SHAREDCUT.md) 将前缀、桥段和远段放在同一历史下。还须对每个截点选取允许的删格集并证明联合上界。没有证明 GRH 在逻辑上不能推出这个算术条件。
- [ZEROMASK](ZEROMASK.md)、[CHORDS](CHORDS.md)、[TRANSPORT](TRANSPORT.md) 提供局部约束。[COMMONHIGH](COMMONHIGH.md) 和 [SIFTCROSS](SIFTCROSS.md) 分别处理共同指标和中段的部分余项。尚未完成的设想还包括按支撑重新优化各类平方价，以及对大于 2^24 的 top 按方向与非零方差分别收费。这两项未形成可用的全表证书。

## 随本次交接收录的四份补充稿

以下保留作者在稿内标明的局部证明、算例及适用条件，尚未逐行独立复核。四稿均不作为 REPORT 主结论的前提。各列、各方案按原文分别使用，不能把不同权下的余量叠加。

|文件|可以先查的数值或命题|仍缺什么|
|---|---|---|
|[LOWEXCEPTION §§13–16](LOWEXCEPTION.md)|37 至 241 的 42 轮。§16.4 的 same 方案沿用 (5660) 权，10 列门槛从 .016525858103 改为 .020800244258|剩余最大值的上界。区分实际见证与一般可行点|
|[SIFTLOW §§3、8](SIFTLOW.md)|10 列 D3 的组 2 平方价 .008429582915913687，可留 .018483155233。另给连续选权对偶|其余份额和远段|
|[SIFTREST §§3、7](SIFTREST.md)|D3 加 B224 再付 .008736403700135606 后可留 .009746751532，用两族 (dva,d,d) 的 GRH|top 下降的其余情形和其它组|
|[COMMONSMALL §§1、9](COMMONSMALL.md)|在 (6201) 范围按逐素数方向和重数筛远段零格。附两行同窗、同真 d 的实例|全体剩余方向的合计|

原有子结果与异常记录分别见 [CLAIMS](CLAIMS.md) 和 [LOG](LOG.md)。最新大表见 [FOLD §4.17](FOLD.md)。GitHub 的文件列表可能截断，建议按本页链接阅读，完整文件可从 PR 的 head 取出。超过 5 MB 的生成物按原规则只保留哈希与重放方法。
