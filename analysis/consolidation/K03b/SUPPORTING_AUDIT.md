# SUPPORTING 依赖警告机械审计

警告来自 [K03a validation.json](../K03a/validation.json)，方向为 `SPINE_CANDIDATE` → `SUPPORTING`。
当普通 dispute packet 收录来源 PR，并在其 `pass1.depends_on_prs` 中列出目标 PR 时，该边记为已收录。仅出现目标 PR 的条目时，该边仍列入剩余清单。
此表记录 packet 覆盖情况。W1 负责判定依赖与状态。

共 **142** 条警告，来源涉及 **61** 个 PR。普通 packet 收录 **138** 条，剩余 **4** 条。

## 逐条核对

| 来源 PR | SUPPORTING 目标 PR | 警告边已收录 | 来源 PR 条目 | 目标 PR 条目 |
| ---: | ---: | --- | --- | --- |
| #55 | #54 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #56 | #51 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | [W1_packet_05.md](packets/W1_packet_05.md) |
| #135 | #119 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #213 | #195 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #256 | #254 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #273 | #267 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #303 | #217 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #303 | #219 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #303 | #223 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #321 | #302 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #321 | #307 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #331 | #302 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #331 | #307 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #331 | #323 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #217 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #397 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #401 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #403 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #407 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #410 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #412 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #415 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #420 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #423 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #427 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #439 | #431 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #488 | #438 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #503 | #498 | 是 | [W1_packet_01.md](packets/W1_packet_01.md) | — |
| #561 | #495 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #561 | #526 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #561 | #534 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #561 | #540 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #561 | #548 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #561 | #555 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #661 | #631 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #661 | #642 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #772 | #766 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1099 | #1090 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1099 | #1093 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1192 | #938 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1252 | #1231 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1252 | #1249 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1422 | #1398 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1422 | #1402 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1422 | #1405 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1484 | #367 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1484 | #1174 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1484 | #1464 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1484 | #1482 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1491 | #367 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1491 | #1488 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1529 | #367 | 是 | [W1_packet_07.md](packets/W1_packet_07.md) | — |
| #1529 | #1488 | 是 | [W1_packet_07.md](packets/W1_packet_07.md) | — |
| #1529 | #1522 | 是 | [W1_packet_07.md](packets/W1_packet_07.md) | — |
| #1548 | #376 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1607 | #380 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1607 | #1589 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1607 | #1592 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1629 | #380 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1629 | #1560 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1629 | #1592 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1629 | #1616 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1629 | #1625 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1661 | #1654 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1694 | #1691 | 是 | [W1_packet_02.md](packets/W1_packet_02.md) | — |
| #1771 | #1769 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #1819 | #1803 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #1819 | #1810 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #1819 | #1814 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #1830 | #1763 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #1830 | #1770 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #1830 | #1828 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #1838 | #1823 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #1944 | #1642 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #1968 | #1967 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #2060 | #1592 | 否 | — | — |
| #2487 | #2485 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #2529 | #2526 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #2556 | #2550 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #2560 | #2558 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #2605 | #2602 | 是 | [W1_packet_03.md](packets/W1_packet_03.md) | — |
| #2646 | #2623 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2646 | #2637 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2704 | #2690 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2704 | #2698 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2752 | #2623 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2752 | #2631 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2752 | #2634 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2752 | #2743 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2773 | #2765 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2792 | #2743 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2792 | #2776 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2792 | #2778 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2792 | #2788 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2805 | #2802 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2885 | #2881 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2981 | #2976 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #2981 | #2972 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3066 | #3039 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3066 | #3054 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3066 | #3058 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3066 | #3062 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3153 | #3144 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3230 | #2691 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3230 | #2757 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3230 | #3016 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3230 | #3021 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3230 | #3160 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3230 | #3165 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3230 | #3209 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3251 | #3092 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3251 | #3138 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3251 | #3246 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3333 | #3321 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3333 | #3330 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3350 | #3208 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3350 | #3348 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3355 | #3092 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3355 | #3106 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3355 | #3113 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3355 | #3132 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3355 | #3138 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3355 | #3145 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3355 | #3352 | 是 | [W1_packet_04.md](packets/W1_packet_04.md) | — |
| #3563 | #3560 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3563 | #3561 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3563 | #3562 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3569 | #3564 | 否 | — | — |
| #3569 | #3565 | 否 | — | — |
| #3569 | #3566 | 否 | — | — |
| #3570 | #3550 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3599 | #3580 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3599 | #3584 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3599 | #3589 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3599 | #3591 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3622 | #3534 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3622 | #3612 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3622 | #3617 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3661 | #3653 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3661 | #3656 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3678 | #3663 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |
| #3678 | #3673 | 是 | [W1_packet_05.md](packets/W1_packet_05.md) | — |

## 普通 packet 未收录的警告边

| 来源 PR | SUPPORTING 目标 PR |
| ---: | ---: |
| #2060 | #1592 |
| #3569 | #3564 |
| #3569 | #3565 |
| #3569 | #3566 |
