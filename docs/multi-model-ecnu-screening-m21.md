# M2.1 ECNU 真实模型筛查

2026-11-26，北京时间。两种 ECNU 模型共派发 **4/10** 次生成，四个主位置未尝试。业务 HTTP、GPT、Claude、模型探针和自动重试均为零。实际证据确认两种配置均能完成本批 Focus 请求的 Chat Completions 往返，尚未取得可评分的 Design 响应或真实 Agent 工具消息。[M1 报告](multi-model-compatibility-m1.md) · [冻结清单](../tests/fixtures/multi-model-m1.json)

## 开跑前固定的范围

- 基线 HEAD 为 `086189007b6af7bd4eced8ef982622f3da6ea1d8`，候选包含待提交的 M1 改动。冻结 1,751 个 Git 可见文件、实验入口、两个非秘密模型配置、每位置项目和策略摘要及 61 个离线工件。清单 SHA-256 为 `3949799b295276b4302a1fb784105278396eaf8aa05d2f0708f70843fc87a82d`。运行完、编写报告前重新核对所有冻结摘要，实际派发的四个请求逐字节匹配。
- 从 `.env.ecnu-max` 与 `.env.ecnu-plus` 分别加载模型设置，忽略进程覆写。两臂同一学校网关、同一任务、同一批准条件，四个位置的首轮模板除模型标识外一致。C1.1/C2 均关闭。先运行 ecnu-max，再运行 ecnu-plus。每模型最多 5 次生成、160,000 tokens，单次截止 60 秒，输出上限 4,096。
- 允许出站的唯一请求是已冻结的学校网关 POST。执行器入口、默认业务 Transport 和实验中的业务动作均设置阻断。T1 的第二轮模板预先固定，真实上一轮工具 ID、助手内容及已测预算按冻结规则核对。原生工具必须先选中 `get_test_scope({})`。实际运行未到 T1。
- 完整入口离线预演两臂各 5 次内存派发，四类结果均达到冻结预期。定向停机与协议测试 **37 passed**，Ruff 通过。预演和实际记录分别归档，从未把预演结果计入实测。

## 逐位置记录

耗时为原适配器记录的本地调用总时长。用量为网关返回的输入、输出与合计。横线表示该位置无可测数据。

| 模型 | 位置 | 实际派发 | HTTP / JSON Schema | 入 / 出 / 合计 tokens | 耗时 | 结果及调度 |
| --- | --- | ---: | --- | --- | ---: | --- |
| ecnu-max | F1 | 1 | 200 / 通过 | 8,009 / 205 / 8,214 | 56.187 s | `FOCUS_REQUESTED_CHECKS_MISSING`，继续 F2 |
| ecnu-max | F2 | 1 | 200 / 通过 | 6,126 / 232 / 6,358 | 49.750 s | `FOCUS_REQUIREMENT_GAP_WITHOUT_EVIDENCE`，继续 D1 |
| ecnu-max | D1 | 1 | 未观测响应头 / — | UNKNOWN | 60.016 s | `MODEL_TIMEOUT`，按 `MODEL_USAGE_UNKNOWN` 停机 |
| ecnu-max | T1 | 0 | — | — | — | `NOT_ATTEMPTED`，前一位置用量未知 |
| ecnu-plus | F1 | 1 | 200 / 通过 | 3,675 / 399 / 4,074 | 47.109 s | Focus 解码成功，冻结语义及 IR 不通过，按 `VALIDATED_MAPPING_OR_IR_DIVERGENCE` 停机 |
| ecnu-plus | F2 | 0 | — | — | — | `NOT_ATTEMPTED`，前一位置偏离冻结判据 |
| ecnu-plus | D1 | 0 | — | — | — | `NOT_ATTEMPTED`，同上 |
| ecnu-plus | T1 | 0 | — | — | — | `NOT_ATTEMPTED`，同上 |

ecnu-max 派发 3/5 次，已报告 **14,572 tokens**，另一次 UNKNOWN，整臂总量未知。ecnu-plus 派发 1/5 次，已报告 **4,074 tokens**。两臂共三条 KNOWN，合计 **18,646 tokens**，另有一条 UNKNOWN。SQLite 模型账本和传输收据各有四个已派发位置，四个未尝试位置没有预约、模型行或传输回执。两臂业务 HTTP 账本均为空。

## 结果归因

- **ecnu-max F1，结构通过，映射判断失败。** 首次输出选用 `all_ready`，操作包为空，六项批准负向映射提交 0 项。需求映射列出三个操作，角色均为匿名，未保留查询和台账的获批身份。产品首先拒绝缺失映射。没有 Focus 验收通过、最终 IR 或实测覆盖。
- **ecnu-max F2，精确值提取正确，范围解释失败。** 首次输出只选 `insertJob`，保留 `body/name`、`source_2` 和“春季资料”。它将“其他范围先不测”标为 `needs_review`，缺少支持该待审标记的证据。产品按原要求链接校验拒绝。该位置不能计作 Focus 整体通过。
- **ecnu-max D1，传输阶段截止。** 已发送冻结 Design 请求，客户端未观测到响应头或正文，记录 `timeout_kind=DEADLINE`、`interruption_source=REQUEST_DEADLINE`。资源绑定、批准策略与预检均未测到。网关、网络或推理耗时的根因保持未知。
- **ecnu-plus F1，解码合法，任务判断偏离。** 请求公开上下文中三种身份均为 READY，列出六项批准检查。首次输出选用 `needs_information`，为未要求的跨角色访问索要确认。它保留三个待执行动作但角色均设为匿名，没有选中正常操作，也没有映射任何批准检查。原 Focus 解码接受待澄清结构，离线构造的 IR 标出两处 `OPERATION_NOT_APPROVED`，冻结判据拒绝此位置。正式任务入口对 `needs_information` 保持待补信息，因此这条证据没有显示权限越过或误执行。

三条成功返回 HTTP 200 的请求均符合本批出站 JSON Schema，完成了协议往返。它们仍分别因映射、范围标记或权限语义偏离而失分。两臂使用同一网关，但首轮报告的 Token 和延迟无法分离模型、网关调度及 Token 口径。样本仅用于筛查，无法据此推断总体成功率。此次没有发现脚手架偏离冻结条件、账本漏记或可信执行越权的证据。

## 证据与后续决定

实际实验入口、冻结清单、逐位置原请求和首次响应、传输时间、诊断、SQLite 账本与汇总均保存在本地 `.eduwork/m21-ecnu/`。主要入口为 `frozen-sealed/manifest.json` 和 `live/audit.json`。D1 保留空正文、发出前收据和截止遥测。配置密钥未写入证据。

**完整付费四位置对照暂未达到执行条件。** 通用安全门禁和离线流程已验证，真实筛查只取得 Focus 的协议回执。D1 尚无真实可评分响应，T1 未取得真实工具回执。下一步如另行授权，先核对 D1 的网关时间线，再用独立的一次性 ECNU 工具样例补足 T1 真实通路证据。本次冻结位置不补跑，原 Prompt、业务规则和判据保留。

P3-B2.8 维持 **0/5、NO-GO**，原复杂发布门槛仍为 **4/5**。C1.2 未完成，C1.1/C2 默认关闭，Schemathesis PoC 保持 **18/20**。未提交或推送。
