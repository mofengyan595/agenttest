# E3 · 任务完成优先的真实模型复验

2026-12-05 · `DEVELOPMENT_ONLY`。E2 独立提交 `75a40556cffddf2eb883c783cf0e6dc958a71048` 已推送到 `origin/master`，两个远端工作流合计 **7/7**。E3 实测绑定干净的本地提交 `7b4310a19d527ddb227045eea8d08abe1738c576`。五个位置各运行一次，原请求、契约投影、策略与独立 Rubric 由 E1 的冷封存材料核对。[E2 报告](e2-focus-and-evaluation-scheduling.md) · [Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47504407543) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47504407541)

## 预算、授权与隔离

| 模型 | 位置 | 单位置生成／tokens | 单请求／单任务时限 | 模型累计上限 |
| --- | --- | ---: | --- | --- |
| ecnu-plus | C701 | 30／500,000 | 180 秒／30 分钟 | 30 次、500,000 tokens |
| ecnu-max | C704、C705 | 30／500,000 | 180 秒／30 分钟 | 60 次、1,000,000 tokens、60 分钟 |
| GPT | C701 | 20／200,000 | 120 秒／20 分钟 | 20 次、200,000 tokens、$2 |
| Claude | C701 | 20／200,000 | 120 秒／20 分钟 | 20 次、200,000 tokens、$2 |

每请求输出上限 8,192 tokens。ECNU 和付费中转分别使用 100,000 和 80,000 的单请求保守输入预约上限。产品已有的 Focus 纠错、Design 有界修复、自主调查和无进展控制参与同一任务的预算核算。已批准的夹具派发上限为 C701/C704/C705 的 4/8/12 次，C705 的 12 次含固定计划配对。所有业务请求都由进程内夹具处理。[ChatECNU 模型能力](https://developer.ecnu.edu.cn/vitepress/llm/model.html) · [执行入口](../scripts/e3_live.py)

本批重新核对并记录 32 条历史 UNKNOWN 和 1 条 PENDING 的逐调用旁账。原 PENDING 具有 Ctrl+C 与进程退出证据，E3 复核匹配活进程 0。原派发及用量仍未知，历史核销 0。旁账绑定 E3 清单和 [长期授权](../AGENTS.md#standing-development-and-experiment-authorization-2026-12-05)。模型用量和未知写入门禁继续作用于当前批次。[E1 历史用量](e1-usage-review.md)

付费预算沿用 E1 操作者提供的基础费率。按 200,000 总 tokens 和 20 次生成的输出上限，GPT 和 Claude 各自基础费用上界为 $1.368576 和 $1.026432。预留 25% 附加费用后分别为 $1.710720 和 $1.283040。可识别的美元计费头优先进入实际预算核对，中转账单金额仍以供应商回执为准。[E1 费率记录](e1-product-evaluation-plan.md) · [DKAPI](https://codex.dakeai.cc/)

## 任务、断言与安全证据

| 模型与位置 | 产品任务完成 | 冻结分类 | 业务、权限与清理 | 匹配工具回执 |
| --- | --- | --- | --- | ---: |
| ecnu-plus C701 | 是 | **PASS** | 紧凑 Focus 和 Design 均成功。匿名 `GET /release`，200 与 `$.version` 断言通过。 | 4/4 |
| ecnu-max C704 | 是 | **PASS** | 审批前零派发。`owner` 创建后绑定同一 ID，依次得到 201、200、204、404，创建与同资源清理各 1。 | 6/6 |
| ecnu-max C705 | 是 | **ASSERTION_FAILED** | `owner` 的原 `$.title` 断言检出注入故障，随后自主发起一次只读调查。`outsider` 命中已批准的 403 预期。固定计划控制臂通过、故障臂检出。 | 10/10 |
| GPT C701 | 是 | **TASK_MISMATCH** | 紧凑 Focus 通过。模型选择 `run_open_obligation`，匿名 200 和版本断言通过。冻结评分发现报告的任务摘要不一致，本位置没有调用 Design。 | 4/4 |
| Claude C701 | 否 | **NEEDS_REVIEW** | Focus 回复触发 `JSON_SYNTAX`，停在首次结构化输出，业务派发 0。 | 0/0 |

产品任务完成 **4/5**，冻结严格通过 **2/5**。C705 的诊断证据单独计入，保留原 `ASSERTION_FAILED` 分类。C705 共三次产品夹具派发和两次固定计划配对派发，重复的原业务用例在派发前记为 `SKIPPED_DUPLICATE`。全批业务夹具派发 **11**，外部业务 HTTP **0**。写入只出现在 C704，未知写入、未证明清理和写入重放均为 **0**。

## 用量、延迟与费用

| 位置 | 生成 | 输入／输出／合计 tokens | 模型传输累计／位置耗时 | 费用估算 |
| --- | ---: | ---: | ---: | ---: |
| ecnu-plus C701 | 6 | 12,213／500／12,713 | 56.999／68.703 秒 | 0.67250 credits |
| ecnu-max C704 | 7 | 26,532／1,645／28,177 | 55.438／65.703 秒 | 6.85776 credits |
| ecnu-max C705 | 13 | 60,618／2,702／63,320 | 53.734／65.922 秒 | 10.36860 credits |
| GPT C701 | 5 | 9,826／312／10,138 | 15.016／23.187 秒 | $0.0182176 |
| Claude C701 | 1 | 517／49／566 | 1.812／7.953 秒 | $0.0009144 |
| **合计** | **32** | **109,706／5,208／114,914** | **182.999／231.468 秒** | **17.89886 credits + $0.019132** |

32 次派发均获 HTTP 200 和可对账用量，批次无位置、模型、共享网关或全局预算停机。ECNU 按请求时间和报告的缓存命中用量计算，付费中转按 E1 的基础费率估算。网关未返回金额头，账单实际扣费未知。C704 和 C705 分别用了 7 次和 13 次，超过 E1 的每位置 6 次生成上限。[华东师大计费表](https://developer.ecnu.edu.cn/vitepress/llm/model.html) · [E1 冻结方案](e1-product-evaluation-plan.md)

## 从真实失败定位优化

- **GPT 的证据归属。** `run_open_obligation` 选择获批的只读探测。原实现给已预检的固定 Plan 追加了监督提示，再把整段作为报告的任务文本求摘要。Eval v2 正确发现该摘要与冻结原文不匹配。已修复只读探测，让报告使用原任务文本，保留 `SUPERVISION_READ_PROBE` 来源、原断言和账本门禁。使用原封不动的五条 GPT 回包、全新离线目录及同一 Rubric 重放，严格通过、工具回执匹配、实际模型调用 0。真实归档仍为 `TASK_MISMATCH`。本位置的真实 GPT Design 能力仍待取证。[报告归属实现](../src/agenttest/product_tasks.py)
- **Claude 的结构化输出。** 真实请求带紧凑 Schema 和 `strict=true`。回复使用 Markdown 代码围栏，产品在第一个字符严格拒绝。只读取证时，围栏内部为可解析 JSON，但把必填 `actions`、`response_checks` 改成了 `candidate_id`、`response_expectation_ids`。两层问题均需用新的真实证据验证。下轮优先在同一产品入口补一次有界、严格 Schema 的重新生成或验证中转的结构化约束传递，然后单独选择确需 Design 的窄任务补齐 GPT 和 Claude 的证据。
- **C705 的效率。** 13 次生成中 Focus 1、Design 2、Agent 10。故障读、调查回读和获批权限对照均有实际证据。重复用例在派发前被抑制。优化优先查看后半段重复覆盖读取和再设计的收益，可与任务完成、断言和安全数据分开比较。

## 验证与停点

E2 交付前本机定向 27 passed。E3 调度、用量及超时定向 37 passed。离线验证覆盖紧凑 Focus 弃选后同任务切回完整协议，以及修复后的 GPT 只读探测。只读探测与回执恢复的定向测试 2 passed。五个 E3 实测位置证据均冷审通过。Ruff 和差异空白检查通过。实验清单、准入旁账、请求摘要、真实回包、工具回执与独立结果存于 `.eduwork/e3-live-dec05/`。

独立人工审核仍为 0。E1、G1/G2 与 P3-B2.8 的历史评分保持原样，复杂发布门槛仍为 4/5。本轮证据覆盖指定研发切片。下一准确检查点是 Claude 的严格结构化往返和两条付费配置的真实 Design 取证。[开发进度](progress.md) · [路线图](ROADMAP.md)
