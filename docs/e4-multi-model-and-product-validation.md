# E4 · 多模型兼容与综合产品验证

2026-12-05 至 12-06 · `DEVELOPMENT_ONLY`。E3 交付提交 `dd86eb4e1a94b1697ca5373303223dac820d5aa5` 已推送至 `origin/master`，该 SHA 的 Python 和 Web 检查共 **7/7**。真实运行和 GPT 修复后的离线重放仍在各自的原目录 `.eduwork/e3-live-dec05/` 和 `.eduwork/dry-e3-gpt-probe-attribution-dec05/`。E3 冻结评分仍为 2/5，产品任务完成为 4/5，GPT 原结果仍为 `TASK_MISMATCH`。[E3 报告](e3-completion-first-evaluation.md) · [E3 Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47508148319) · [E3 Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47508148294)

## Claude 中转与严格结构化提案

E3 的 HTTP 200 回包把 Focus JSON 放进 Markdown 围栏，导致严格解码触发 `JSON_SYNTAX`。审计时只读比较内部文本，另发现 `candidate_id`、`response_expectation_ids` 替代了必填 `actions`、`response_checks`。E1 也有合法性失败。客户端会保存拒绝及用量证据，校验器拒绝这些回复。现有证据只能说明该配置的 `response_format` 未得到符合 Schema 的输出，无法确定中转内部怎样转换它。[E1 归档说明](e1-product-evaluation-plan.md) · [E3 归档说明](e3-completion-first-evaluation.md)

Claude 原生 API 提供 JSON 格式输出和 strict tools，LangChain 也有基于工具的结构化策略。本机配置接入的是 Chat Completions 中转。先用无业务数据的同一个 Schema 做两次定向探测。强制函数选择返回 HTTP 400，明确要求 `auto` 或 `none`，无可核对用量或扣费回执。`auto` 搭配单个 strict 工具声明返回 HTTP 200，恰好一个匹配函数调用、无额外正文，参数经本地逐字段核对，已知 222 输入、106 输出 tokens，按基础费率估算 $0.0009024。原回包分别位于 `.eduwork/e4-carrier-probe-dec05/` 和 `.eduwork/e4-carrier-auto-dec05/`。[Claude 结构化输出](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) · [LangChain 结构化输出](https://docs.langchain.com/oss/python/langchain/structured-output) · [Chat Completions 函数约定](https://developers.openai.com/api/docs/guides/function-calling)

实现复用现有 Chat Completions 适配器与原生提案解包。在显式 `tool_auto` 配置下，把同一份严格 Schema 装入单个函数声明。函数参数继续经过原严格 JSON 解码、产品结构校验、Focus 来源和 Design 策略校验。结构化提案与 Agent 的实际工具调用分别记录。沿用 Focus 的一次有界重新生成，已知用量的格式错误会携带原 Scope 与简短格式反馈，仍按原批准范围验证。默认配置、学校专用协议及历史冻结清单保持原语义。[配置说明](model-configuration.md#e4-chat-completions-兼容配置)

首次 Vikunja 四子句任务中，Claude 先返回只有正文的回复，再返回包含函数参数和附加正文的回复。工具参数也未遵守现有嵌套字段。E4 拒绝正文作为提案，只解析唯一匹配的工具参数。工具声明引用同一 Schema 的顶层必填字段，普通 Focus 的形状诊断也从同一个字段集合生成重试提示。Claude 在三子句新位置收到一次纠错后通过 Focus 校验，首个 Agent 请求随即因显式 `temperature` 被中转以 HTTP 400 拒绝。这是独立于结构化提案的参数限制，现有 Agent 适配器增加显式使用供应商默认采样设置的选项。

## C705 效率核查

E3 C705 的 13 次模型请求中，首个 Focus 为 30,591 字节，最后一个 Agent 请求为 27,273 字节。第 8、12 次调用都选择 `get_test_coverage`，两次之间执行了新的设计和用例，新增的是已批准的 `outsider` 403 对照。第二次读取看到新的覆盖状态。同批再次提出的 `owner` 原用例在派发前已去重。针对真实标题断言失败的调查有单独的只读回读。末次请求报告 6,144/6,828 输入 tokens 命中缓存。这条轨迹尚未定位到能安全删去的模型往返，E4 保留已有限制与去重行为。[E3 结果](e3-completion-first-evaluation.md#从真实失败定位优化)

## Vikunja Web 环境与生命周期修复

使用固定的 Vikunja 2.8.0 二进制和一次性 SQLite，业务请求只走回环代理白名单。Web 使用原项目接入、任务服务、Deep Agents、审批恢复、Executor、报告和资产入口。评测适配器提供独立模型作用域、预算、用量归档及局部故障注入。每个位置上限为 24 次、140,000 tokens、每次输出 8,192、每任务 15 分钟，两个付费模型各按 $2 的防失控上限管控。E4 重审 32 个历史 UNKNOWN、1 个已终止但派发不明的 PENDING，用逐条旁账记录，不改原始状态。首次启动与接入配置的错误各留在独立目录，未进入模型任务。

实测发现原始 OpenAPI 同时提供 209 个可枚举操作及全局认证，`/info` 未覆盖全局认证。直接导入后，ecnu-plus 返回需确认身份，未派发业务请求。随后从同一实际服务匿名测得 `/api/v2/info` 返回 200 和 `v2.8.0`，在待审输入只对该操作显式设定 `security: []`。保留原始全量文件和校核版。校核版通过 Web 预览、选取并确认一个操作，真实自然语言任务通过原版本断言。

首次四子句生命周期的 `owner` 实际响应为 201、200、204、404、404。Planning IR 将跨路径的原文回读和派生清理回读各编译一次，写入账本因此拒绝确认唯一本次资源的清理回执。修复依据是已声明的 `read_operation`、同一角色、原文同资源见证，以及已批准的路径字段、生产者和选择器绑定。显式回读保留原文 404/410 断言并承担清理验证。两个独立契约的定向反例验证此边界。新隔离实测只执行四步并得到 `CREATED_AND_CLEANED`，Web 批准和恢复之前均为零派发。该位置的产品总完成仍缺 `APPROVED_SUBJECT_RESOLVED`，需与用例 PASS、义务满足和已确认清理分开记录。

真实缺陷调查用回环代理仅更改 `owner` 的已知项目 GET 回包标题。初次 200 触发原 `$.title` 断言失败，只读调查复现失败，`outsider` 403 对照通过。任务完成为真，失败在业务证据中保留，缺陷归因于隔离注入。调查位置出现一次没有补充约束的宽组再设计，其三个重复用例均在 HTTP 前拦住。最后的单义务设计另产生了独立的权限对照。归档表明前一次设计未带来请求或新覆盖，尚缺能预先区分这一调用和合法补测的安全规则。E4 未扩大运行时调度，后续可用已测证据验证是否适合优先走现有单义务入口。

Web 保存了真实版本回归包。首个浏览器脚本误用至少选择两项的批量按钮，超时后在新隔离会话通过正确的单项入口复验。来源报告 `d7c2d308a085d8d1feaebc8c5e7b9210` 执行原 `$.version` 断言通过。从该报告保存资产，关闭模型后提交“再次运行固定测试”，新报告 `398fe284fa5249acadf9a98b2f3d4dbe` 通过，模型调用 0、用量 0、真实匿名 GET 1。资产版本、来源报告、Web 截图、导出的 pytest 包与固定复跑摘要一并存档。

## 付费配置的真实停点

- Claude 使用供应商默认温度后，在正常 Web 任务中通过 Focus。有 8 个原生工具调用，7 个有后续同 ID 回执，含 `get_test_scope`、`get_contract`、`get_approved_policies` 和 `run_test_group`。Design 使用相同的严格工具提案。两次绑定设计要求 `inputs={}`，中转回包给了自拟输入及绑定，本地以 `DESIGN_INSTANCE_INPUTS_INVALID` 拒绝。第三次原流程补测的资源写槽位被 `DESIGN_RESOURCE_SLOT_INVALID` 拒绝，业务请求为零。收到真实 Design 回包和拒绝证据，尚无通过验证的真实 Design。
- GPT 首次完整生命周期 Focus 先漏掉 `interpretation`，纠错又换成 `understanding`。另一位置返回 `invalid_json_schema`，中转在 HTTP 400 拒绝请求。显式切换为原有 Schema 的单工具提案后，中转返回 HTTP 502，内层代码 `invalid_function_parameters`，公开消息表示上游暂时不可用。传输记录留有中转请求 ID，该 ID 对应的派发及用量未核对，账本保留 `UNKNOWN`。本批付费共享组停机，后续 ECNU 独立网关和无模型复跑继续适用各自门禁。GPT 本轮取得拒绝证据，真实 Design 仍待验证。

用 JSON Schema Draft 2020-12 冷核对实发声明，Claude 和 GPT 的记录均通过声明语法检查。Claude 产品通过的 Focus 仍偏离发送的 Schema，固定输入操作额外携带 `existing_resource:false`，本地原兼容规则允许该字段，授权、身份和来源仍走原校验。这项结果证明产品 Focus 被接受和真实工具往返，不证明中转落实了 `strict:true`。Claude 的 Design 参数冷核对分别证实空 `inputs` 有额外属性，以及资源计划分支不符合 `anyOf`。

最小后续用例应让 Design 实际选择已批准的输入，例如让模型为隔离任务生成合法标题，再绑定读取和清理本次资源。付费共享组须先取得 502 对应调用的状态证据。E4 的范围理解、工具回执、Design 验证和业务完成分别计数。

## 真实调用与费用

以下列出实际派发。模型传输耗时为单个位置请求之和，已知用量只加总提供方回执。美元与 ECNU credits 分别计。没有账单金额头，费用均为按公开表或已记录的中转基础费率估算，拒绝与未知调用的扣费仍无法核对。[ECNU 计费表](https://developer.ecnu.edu.cn/vitepress/llm/limit.html) · [中转费率记录](e1-product-evaluation-plan.md)

| 位置 | HTTP 派发 | 已知输入／输出／合计 tokens | 模型传输 | 已知部分估算 | 匹配原生回执 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Claude 无业务 Schema 探测 | 2 | 222／106／328 | 见两个探测目录 | $0.0009024 | 结构化协议探测 |
| Claude 首次四子句生命周期 | 2 | 1,472／4,295／5,767 | 18.499 秒 | $0.0275364 | 0/0 |
| GPT 首次四子句生命周期 | 2 | 45,447／1,955／47,402 | 32.750 秒 | $0.0883552 | 0/0 |
| ecnu-max 首次四子句生命周期 | 7 | 26,360／1,553／27,913 | 61.294 秒 | 6.79944 credits | 7/7 |
| ecnu-plus 上游原契约版本读取 | 1 | 2,828／255／3,083 | 11.562 秒 | 0.38480 credits | 0/0 |
| Claude 原生采样参数拒绝 | 3 | 8,148／4,177／12,325 | 20.469 秒 | $0.0348396 | 0/0 |
| GPT 严格 Schema 400 | 1 | 无生成回执 | 1.359 秒 | 无核对金额 | 0/0 |
| ecnu-max 跨路径单次回读复验 | 7 | 25,818／1,544／27,362 | 32.172 秒 | 6.07308 credits | 6/6 |
| ecnu-plus 校核契约版本读取 | 6 | 14,697／750／15,447 | 75.953 秒 | 1.02090 credits | 4/4 |
| ecnu-max 标题故障调查 | 15 | 73,343／3,699／77,042 | 111.126 秒 | 14.34570 credits | 12/12 |
| Claude 默认温度的原生往返 | 11 | 19,442／8,547／27,989 | 89.296 秒 | $0.0746124 | 7/8 |
| GPT 工具提案 502 | 1 | UNKNOWN | 26.937 秒 | UNKNOWN | 0/0 |
| ecnu-plus 固定资产来源任务 | 7 | 17,384／714／18,098 | 21.500 秒 | 1.03904 credits | 4/4 |
| 导出资产后的 Web 固定复跑 | 0 | 0／0／0 | 0 秒 | 0 | 不调用模型 |

E4 合计 65 次模型 HTTP 派发，61 次回有可信用量，已知 262,756 tokens，已知部分估算 **29.66296 credits + $0.226246**。产品任务及固定复跑共派发 15 次真实本机业务请求，外部业务 HTTP、越权派发和写入重放均为 0。第一次生命周期的产品清理缺口在原记录中保留，第二次单回读已有清理回执。

## 归档与交付验证

本地 `.eduwork/e4-web-live-r3-dec05/` 保留首次 Web 产品轨迹，`e4-web-live-r4-dec05/` 保留 Claude Focus 通过及采样参数拒绝，`e4-web-live-r5-dec06/` 保留生命周期、版本及缺陷调查，`e4-paid-live-r7-dec06/` 保留 Claude 工具回执、Design 拒绝和 GPT 502，`e4-asset-live-r8-dec06/` 保留资产、固定复跑和独立网关准入证据。每处使用独立目录。模型请求摘要、回包、可信用量、批准证据、任务报告与目标观察保留在本地，提交只包含代码、测试和文档。

本机定向 152 项通过，覆盖严格 JSON 函数参数、路径身份、产品 Focus、模型冻结和协议。最终跨路径绑定收紧后，Planning IR 和 G2 定向再验 56 项通过，Ruff 和差异空白检查通过。E3 原始五个位置和 GPT 离线重放共六份归档通过冷审。

历史与本轮真实失败分别归档。独立人工审核为 0。E1、E3 和 G1/G2 原评分保持记录，P3-B2.8 仍为 0/5、NO-GO，复杂自主发布门槛仍为 4/5。
