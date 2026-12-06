# K07 GitHub 标签计划

Dry run 使用 integration commit `0d2986aa7aeba37d9f40a87f31aae860998838cc` 中的 K03c ledger。
输入 SHA256 为 `33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c`。
[冻结 ledger](https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/K03c/ledger.jsonl)

计划包含 27 个标签定义和 8,709 次分配，覆盖 ledger 的 3,734 个 PR。
每个 PR 有 1 个 status 标签和 1 个 route 标签，1,241 个 `NEGATIVE` PR 另有 `polarity/negative`。
范围包含 3,667 个 open PR、66 个 merged PR 和 1 个 closed unmerged PR，以冻结 ledger 状态为准。

## 标签定义与 PR 计数

表中的标签定义供 root 在 G3 后按需创建。计数来自 dry-run assignments，GitHub 上的标签与分配状态未查询。

| 标签 | 颜色 | 描述 | PR 数 |
| --- | --- | --- | ---: |
| `ledger/abandoned` | `#e4e669` | `consolidation ledger status ABANDONED` | 1 |
| `ledger/drift` | `#fbca04` | `consolidation ledger status DRIFT` | 0 |
| `ledger/duplicate` | `#cfd3d7` | `consolidation ledger status DUPLICATE` | 1 |
| `ledger/infra` | `#d4c5f9` | `consolidation ledger status INFRA` | 132 |
| `ledger/spine` | `#0e8a16` | `consolidation ledger status SPINE_CANDIDATE` | 79 |
| `ledger/superseded` | `#bfdadc` | `consolidation ledger status SUPERSEDED` | 27 |
| `ledger/supporting` | `#c2e0c6` | `consolidation ledger status SUPPORTING` | 3,494 |
| `polarity/negative` | `#b60205` | `ledger: negative result (barrier, no-go, counterexample)` | 1,241 |
| `route/algebraic` | `#ededed` | `ledger route ALGEBRAIC` | 251 |
| `route/boolean_sieve` | `#ededed` | `ledger route BOOLEAN_SIEVE` | 295 |
| `route/class8_q4` | `#ededed` | `ledger route CLASS8_Q4` | 99 |
| `route/d13` | `#ededed` | `ledger route D13` | 387 |
| `route/early_phases` | `#ededed` | `ledger route EARLY_PHASES` | 46 |
| `route/gap24` | `#ededed` | `ledger route GAP24` | 174 |
| `route/h91` | `#ededed` | `ledger route H91` | 561 |
| `route/lean` | `#ededed` | `ledger route LEAN` | 194 |
| `route/local_positivity` | `#ededed` | `ledger route LOCAL_POSITIVITY` | 93 |
| `route/meta` | `#ededed` | `ledger route META` | 124 |
| `route/n_series` | `#ededed` | `ledger route N_SERIES` | 40 |
| `route/native_misc` | `#ededed` | `ledger route NATIVE_MISC` | 294 |
| `route/other` | `#ededed` | `ledger route OTHER` | 18 |
| `route/padic_lifts` | `#ededed` | `ledger route PADIC_LIFTS` | 240 |
| `route/pell_jr` | `#ededed` | `ledger route PELL_JR` | 178 |
| `route/pointwise` | `#ededed` | `ledger route POINTWISE` | 67 |
| `route/rank7` | `#ededed` | `ledger route RANK7` | 263 |
| `route/tooling` | `#ededed` | `ledger route TOOLING` | 8 |
| `route/transfer_density` | `#ededed` | `ledger route TRANSFER_DENSITY` | 402 |

## Status 示例

各组按 PR 编号升序取前 20 条。少于 20 条时列出全部。
历史 head SHA 取自对应 ledger 行。链接指向这些固定 ref，K07 未复查历史内容或 evidence。

### `ledger/abandoned` · `ABANDONED`

此状态共 1 条。

| PR | 历史 head SHA |
| ---: | --- |
| #375 | [`50e332e0cadcae204e5b429bf951744419217fd1`](https://github.com/Samsen879/a303656/commit/50e332e0cadcae204e5b429bf951744419217fd1) |

### `ledger/drift` · `DRIFT`

此状态共 0 条。

### `ledger/duplicate` · `DUPLICATE`

此状态共 1 条。

| PR | 历史 head SHA |
| ---: | --- |
| #1760 | [`b45635ee67324913df9a413d5e3c5f41344772e9`](https://github.com/Samsen879/a303656/commit/b45635ee67324913df9a413d5e3c5f41344772e9) |

### `ledger/infra` · `INFRA`

| PR | 历史 head SHA |
| ---: | --- |
| #10 | [`ef975b42116a089ac694f940b9d21bd17dd52d78`](https://github.com/Samsen879/a303656/commit/ef975b42116a089ac694f940b9d21bd17dd52d78) |
| #25 | [`2f4f44b8eeaa95c973aba5f0d3941fbd4d387e26`](https://github.com/Samsen879/a303656/commit/2f4f44b8eeaa95c973aba5f0d3941fbd4d387e26) |
| #42 | [`d01498ecef9fa9641280cdd287e4c1d19714c70e`](https://github.com/Samsen879/a303656/commit/d01498ecef9fa9641280cdd287e4c1d19714c70e) |
| #48 | [`aeaaeeea66561d66d2744fc8b1d294553e6b039c`](https://github.com/Samsen879/a303656/commit/aeaaeeea66561d66d2744fc8b1d294553e6b039c) |
| #787 | [`92cbc829fb5eb88adaf74e267c6c582bba410749`](https://github.com/Samsen879/a303656/commit/92cbc829fb5eb88adaf74e267c6c582bba410749) |
| #2185 | [`19ecea6ed4889adaa445ea0673fd0c3b9ccd9f6b`](https://github.com/Samsen879/a303656/commit/19ecea6ed4889adaa445ea0673fd0c3b9ccd9f6b) |
| #2192 | [`ef90910216f57b350fb769790ae75b6f9b338ce9`](https://github.com/Samsen879/a303656/commit/ef90910216f57b350fb769790ae75b6f9b338ce9) |
| #2200 | [`9bf51d19b808605a23ddb2cc6d77c83b9e6eabcc`](https://github.com/Samsen879/a303656/commit/9bf51d19b808605a23ddb2cc6d77c83b9e6eabcc) |
| #2206 | [`30d1945ad0f527ad96524f22741f466de3527d59`](https://github.com/Samsen879/a303656/commit/30d1945ad0f527ad96524f22741f466de3527d59) |
| #2882 | [`38266d0c9b9de6628996d0c105a107ef988dbfd1`](https://github.com/Samsen879/a303656/commit/38266d0c9b9de6628996d0c105a107ef988dbfd1) |
| #2886 | [`61d088062908875456aa48c723a85d4194e86435`](https://github.com/Samsen879/a303656/commit/61d088062908875456aa48c723a85d4194e86435) |
| #2889 | [`764544835b2e2ed355c7bcfd26de5f8b3466af2c`](https://github.com/Samsen879/a303656/commit/764544835b2e2ed355c7bcfd26de5f8b3466af2c) |
| #2894 | [`784397709247c7d744fe6dcd3b10c54478767e83`](https://github.com/Samsen879/a303656/commit/784397709247c7d744fe6dcd3b10c54478767e83) |
| #2899 | [`e62e7f2d664c8438de021ff17f40e90c020270dd`](https://github.com/Samsen879/a303656/commit/e62e7f2d664c8438de021ff17f40e90c020270dd) |
| #2904 | [`59b80c34f830ecad90aca63a834675e4215aa1f8`](https://github.com/Samsen879/a303656/commit/59b80c34f830ecad90aca63a834675e4215aa1f8) |
| #2909 | [`50e3537a8f1eb75a07ff5546392ea9e581979798`](https://github.com/Samsen879/a303656/commit/50e3537a8f1eb75a07ff5546392ea9e581979798) |
| #2914 | [`10c473c1b153080ea6ac9944aca3c479a14efd14`](https://github.com/Samsen879/a303656/commit/10c473c1b153080ea6ac9944aca3c479a14efd14) |
| #2919 | [`98426064e1c8a9f1d5e97fda03e550b068266cc1`](https://github.com/Samsen879/a303656/commit/98426064e1c8a9f1d5e97fda03e550b068266cc1) |
| #2923 | [`5d149b16cd432aea29a44a85f368e6dc765f792f`](https://github.com/Samsen879/a303656/commit/5d149b16cd432aea29a44a85f368e6dc765f792f) |
| #2928 | [`230e7128dbdb4a57a75a7ebcc792ecab204423df`](https://github.com/Samsen879/a303656/commit/230e7128dbdb4a57a75a7ebcc792ecab204423df) |

### `ledger/spine` · `SPINE_CANDIDATE`

| PR | 历史 head SHA |
| ---: | --- |
| #45 | [`cae74bb74b3fe4d9af6ba3415e50492b78812b5b`](https://github.com/Samsen879/a303656/commit/cae74bb74b3fe4d9af6ba3415e50492b78812b5b) |
| #49 | [`59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82`](https://github.com/Samsen879/a303656/commit/59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82) |
| #50 | [`4548059e32dbbec29cc6bf597bea3591698a380c`](https://github.com/Samsen879/a303656/commit/4548059e32dbbec29cc6bf597bea3591698a380c) |
| #166 | [`e758a42be8f61cc3ee5091f3ee6e2b04a195aefe`](https://github.com/Samsen879/a303656/commit/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe) |
| #197 | [`9fdecea0dffc32192dba31318407beedea1d32eb`](https://github.com/Samsen879/a303656/commit/9fdecea0dffc32192dba31318407beedea1d32eb) |
| #208 | [`44bbb5b97bad5ff75649cb48895be9ed92d0f390`](https://github.com/Samsen879/a303656/commit/44bbb5b97bad5ff75649cb48895be9ed92d0f390) |
| #212 | [`6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60`](https://github.com/Samsen879/a303656/commit/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60) |
| #238 | [`2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a`](https://github.com/Samsen879/a303656/commit/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a) |
| #326 | [`d500629173b741501781f839e681b50d8471c9e7`](https://github.com/Samsen879/a303656/commit/d500629173b741501781f839e681b50d8471c9e7) |
| #327 | [`1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b`](https://github.com/Samsen879/a303656/commit/1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b) |
| #553 | [`d0fe6d7d58254808cf6b1e792a6a8f70dfb93614`](https://github.com/Samsen879/a303656/commit/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614) |
| #661 | [`f307bfd85f6d8f97173e1b71c0a49a83a0c9c834`](https://github.com/Samsen879/a303656/commit/f307bfd85f6d8f97173e1b71c0a49a83a0c9c834) |
| #769 | [`92c2a50c4eb015331ab439a556666e93cc0238c9`](https://github.com/Samsen879/a303656/commit/92c2a50c4eb015331ab439a556666e93cc0238c9) |
| #1484 | [`07fae0785f49e42c7834d71d8e4ace1ab4853c81`](https://github.com/Samsen879/a303656/commit/07fae0785f49e42c7834d71d8e4ace1ab4853c81) |
| #1491 | [`8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c`](https://github.com/Samsen879/a303656/commit/8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c) |
| #1529 | [`dde725a74d7c85258f0a086ea28888298dd135af`](https://github.com/Samsen879/a303656/commit/dde725a74d7c85258f0a086ea28888298dd135af) |
| #1548 | [`635fd6d6e473fec8aa9da730e89c61599eefafb4`](https://github.com/Samsen879/a303656/commit/635fd6d6e473fec8aa9da730e89c61599eefafb4) |
| #1629 | [`f1834f55f37f11fee90d809ce113af5555fb6618`](https://github.com/Samsen879/a303656/commit/f1834f55f37f11fee90d809ce113af5555fb6618) |
| #1664 | [`ac355b91da74bad52030bc287cc7196a08e19565`](https://github.com/Samsen879/a303656/commit/ac355b91da74bad52030bc287cc7196a08e19565) |
| #1674 | [`d424a6f1c64204019ff4058943373ab21f732656`](https://github.com/Samsen879/a303656/commit/d424a6f1c64204019ff4058943373ab21f732656) |

### `ledger/superseded` · `SUPERSEDED`

| PR | 历史 head SHA |
| ---: | --- |
| #158 | [`65654dac4bea8b100bb501c8ddb1e069fba9f6a7`](https://github.com/Samsen879/a303656/commit/65654dac4bea8b100bb501c8ddb1e069fba9f6a7) |
| #319 | [`6f47e0b9a2e57c1d5d66184cca8c727210a0f912`](https://github.com/Samsen879/a303656/commit/6f47e0b9a2e57c1d5d66184cca8c727210a0f912) |
| #336 | [`386fddce3763d819c6a91f35ba5b55a6d20f45cf`](https://github.com/Samsen879/a303656/commit/386fddce3763d819c6a91f35ba5b55a6d20f45cf) |
| #522 | [`8983822362dca127772290c488bb860759f587d5`](https://github.com/Samsen879/a303656/commit/8983822362dca127772290c488bb860759f587d5) |
| #552 | [`5e71acd8feba4d2c0a3199dd602b187dd5b8bc02`](https://github.com/Samsen879/a303656/commit/5e71acd8feba4d2c0a3199dd602b187dd5b8bc02) |
| #586 | [`cf423621a0d9a4672587ecddb1f107296cb2c65c`](https://github.com/Samsen879/a303656/commit/cf423621a0d9a4672587ecddb1f107296cb2c65c) |
| #1172 | [`cebc85a9a8349e70a95b64245d95b1f1a0f119b6`](https://github.com/Samsen879/a303656/commit/cebc85a9a8349e70a95b64245d95b1f1a0f119b6) |
| #1520 | [`d94cb68f2e1ed41d6db1924a28d6455c13435d8a`](https://github.com/Samsen879/a303656/commit/d94cb68f2e1ed41d6db1924a28d6455c13435d8a) |
| #1540 | [`b2c6ad16dc2e39323fa151900b7ee8791c09327d`](https://github.com/Samsen879/a303656/commit/b2c6ad16dc2e39323fa151900b7ee8791c09327d) |
| #1554 | [`33b511ddb2d163010b53ed2c326597209340b4e0`](https://github.com/Samsen879/a303656/commit/33b511ddb2d163010b53ed2c326597209340b4e0) |
| #1886 | [`9253c77f012a3373875d20fad6d6c7f53b2e60a6`](https://github.com/Samsen879/a303656/commit/9253c77f012a3373875d20fad6d6c7f53b2e60a6) |
| #1981 | [`a94ccbec67d73490110c2546029a27f6016febf1`](https://github.com/Samsen879/a303656/commit/a94ccbec67d73490110c2546029a27f6016febf1) |
| #1984 | [`cdf42348daea86b7df8df39639d03b82d6784955`](https://github.com/Samsen879/a303656/commit/cdf42348daea86b7df8df39639d03b82d6784955) |
| #1985 | [`b288d384b1d82e279a2ae1b20c078a266111a84a`](https://github.com/Samsen879/a303656/commit/b288d384b1d82e279a2ae1b20c078a266111a84a) |
| #2003 | [`0f47fd9bc0de8c54fb4b389749f537fc031b28e6`](https://github.com/Samsen879/a303656/commit/0f47fd9bc0de8c54fb4b389749f537fc031b28e6) |
| #2152 | [`5dcbe1347de89978d0640ee153e15e03683c7d9c`](https://github.com/Samsen879/a303656/commit/5dcbe1347de89978d0640ee153e15e03683c7d9c) |
| #2258 | [`d455c2e4c65df331ee7be956824c5d80e013ae27`](https://github.com/Samsen879/a303656/commit/d455c2e4c65df331ee7be956824c5d80e013ae27) |
| #2336 | [`ab50c1b3cf5e90887d6a2f60f02d5d9183a65725`](https://github.com/Samsen879/a303656/commit/ab50c1b3cf5e90887d6a2f60f02d5d9183a65725) |
| #2472 | [`ddf68e5b9bb6ab4c47325ad73d6ac65d0612da73`](https://github.com/Samsen879/a303656/commit/ddf68e5b9bb6ab4c47325ad73d6ac65d0612da73) |
| #2763 | [`0460d18d1fe42ee99dad85ae5a0d3dd6fc7def33`](https://github.com/Samsen879/a303656/commit/0460d18d1fe42ee99dad85ae5a0d3dd6fc7def33) |

### `ledger/supporting` · `SUPPORTING`

| PR | 历史 head SHA |
| ---: | --- |
| #3 | [`9ae583fcaa7b0a46ed638d7ab25423b55e1a8f8d`](https://github.com/Samsen879/a303656/commit/9ae583fcaa7b0a46ed638d7ab25423b55e1a8f8d) |
| #5 | [`fec5b8f9a8d92df036e9628696e9e4e7ac72d6ea`](https://github.com/Samsen879/a303656/commit/fec5b8f9a8d92df036e9628696e9e4e7ac72d6ea) |
| #6 | [`504bf0e81b17b637897471796bebf3badca8379f`](https://github.com/Samsen879/a303656/commit/504bf0e81b17b637897471796bebf3badca8379f) |
| #7 | [`964d2079eba370fbd14875b06ea981f1b7c80a94`](https://github.com/Samsen879/a303656/commit/964d2079eba370fbd14875b06ea981f1b7c80a94) |
| #8 | [`3f5a8331efe2a7eb5a633715cf6dfceaaa472472`](https://github.com/Samsen879/a303656/commit/3f5a8331efe2a7eb5a633715cf6dfceaaa472472) |
| #9 | [`83adfb227c99db45d09fb79e1f251865cd99fb1f`](https://github.com/Samsen879/a303656/commit/83adfb227c99db45d09fb79e1f251865cd99fb1f) |
| #11 | [`eac022fb2f2a2d309a275d9b53a88e86b0759cd0`](https://github.com/Samsen879/a303656/commit/eac022fb2f2a2d309a275d9b53a88e86b0759cd0) |
| #12 | [`e37c32b17a67d838aa335cc7078fa66a00c4ae98`](https://github.com/Samsen879/a303656/commit/e37c32b17a67d838aa335cc7078fa66a00c4ae98) |
| #13 | [`b57edfb765f8fc6132cbc591171e52a47620e76b`](https://github.com/Samsen879/a303656/commit/b57edfb765f8fc6132cbc591171e52a47620e76b) |
| #14 | [`722d97cdaf1338fca88c20cac72fb77be6483ea4`](https://github.com/Samsen879/a303656/commit/722d97cdaf1338fca88c20cac72fb77be6483ea4) |
| #15 | [`d911a2daa090b911f157cc65242790d661f71068`](https://github.com/Samsen879/a303656/commit/d911a2daa090b911f157cc65242790d661f71068) |
| #16 | [`95402190ab015956733d95719bfd010b4d222628`](https://github.com/Samsen879/a303656/commit/95402190ab015956733d95719bfd010b4d222628) |
| #17 | [`6271c271a1e479029d049ab3f595dea556773ebc`](https://github.com/Samsen879/a303656/commit/6271c271a1e479029d049ab3f595dea556773ebc) |
| #18 | [`0c6475f42791ee0e7a7d11dcb98dfc02bf7416c8`](https://github.com/Samsen879/a303656/commit/0c6475f42791ee0e7a7d11dcb98dfc02bf7416c8) |
| #19 | [`b9a6065349c7e6fa0c81c241184169df2f074b77`](https://github.com/Samsen879/a303656/commit/b9a6065349c7e6fa0c81c241184169df2f074b77) |
| #20 | [`4baf86edd8c566348a34f34af6e9087e22a5e19e`](https://github.com/Samsen879/a303656/commit/4baf86edd8c566348a34f34af6e9087e22a5e19e) |
| #21 | [`fd4d65d82f76d26ffc62245b7d3ef65507efff7f`](https://github.com/Samsen879/a303656/commit/fd4d65d82f76d26ffc62245b7d3ef65507efff7f) |
| #22 | [`673e6bff249ade539999a2c0355aed1c9d19f6ca`](https://github.com/Samsen879/a303656/commit/673e6bff249ade539999a2c0355aed1c9d19f6ca) |
| #23 | [`9eb29fbc9d63c68a2b7201f4e81b3f40c873cd4c`](https://github.com/Samsen879/a303656/commit/9eb29fbc9d63c68a2b7201f4e81b3f40c873cd4c) |
| #24 | [`ce8ce47132cf8144db73211f0e6cd60434421a49`](https://github.com/Samsen879/a303656/commit/ce8ce47132cf8144db73211f0e6cd60434421a49) |

## Root apply 命令

仅供 root 在 G3 通过并取得 owner 明确批准后，从 repo 根目录使用。K07 仅执行了 dry run。

```bash
python3 analysis/consolidation/_seed/tools/labels_plan.py analysis/consolidation/K03c/ledger.jsonl \
  --out labels_plan.json --apply --repo Samsen879/a303656 --i-have-owner-approval
```
