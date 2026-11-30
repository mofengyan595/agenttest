# A2 确定性只读调度

基线为已交付 A1 `eaa88782e8bde24bfed017e5fb00e20cd64aec54`。A2 在 Deep Agents 原图中直接选择一类必须执行的只读义务，仍由原 `run_open_obligation`、可信预检和统一 Executor 执行。[A1 对照](agent-tool-context-a1.md)

## 适用范围

- 只判断功能测试的首个业务动作。原文须直接要求测试或验证一个明确的 `operationId`。Planning IR 同时须有与原文可核对的单一必做请求、同一操作及批准策略。由批准范围和实时准入事实确认仅有一项未测义务及对应只读候选。
- 目标必须禁用写入。仅接管匿名、无参数、无请求体、无资源依赖的 GET，使用已审查的业务预期和已批准的 2xx 状态。身份、权限、待填输入、额外断言、清理和顺序依赖均会让任务沿原入口处理。即使只有一个合法候选，缺少明确必做证据也由 Agent 或原待审规则决定。
- 使用 Deep Agents 的 `wrap_model_call` 生成带来源的原生工具消息。工具执行前重新核对候选，随后进入原任务守卫、策略、预检、预算及步骤账本。确定性消息占用图内一轮额度及一次工具调用，模型用量账本只记录真正提交到适配器的请求。模型仍可读原动作回执、解释结果或调查。HITL 启用、用量未决、预算不足时走原入口和停机规则。恢复使用检查点里的原动作及回执。[LangChain Middleware](https://docs.langchain.com/oss/python/langchain/middleware/custom) · [LangGraph 持久化](https://docs.langchain.com/oss/python/langgraph/persistence)

## 离线对照

从 Git 对象读取已交付 A1 的运行入口。两臂复用同一任务原文、Planning IR、批准策略、断言、MockTransport 和脚本化 Chat Completions 响应。A1 脚本先读范围，再选原候选，最后根据回执总结。A2 直接调度，最后使用同一脚本总结。统计关闭 Skills 以减小干扰，另有开启 Skills 的定向用例。字节数按模型收到的 UTF-8 内容计算。[测试用例](../tests/test_a2_required_read.py) · [契约夹具](../tests/test_a1_tool_context.py)

| 契约及请求 | 工具调用 | 脚本化模型调用 | 工具结果各计一次 | 跨轮可见工具结果累计 | 模型消息 JSON 累计 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 观测站 3.0.3，`GET /measurements` | 2 → 1 | 3 → 1 | 1,402 → 493 B | 2,311 → 493 B | 6,768 → 2,062 B |
| 资产登记 3.1.0，`GET /registration/status` | 2 → 1 | 3 → 1 | 1,406 → 493 B | 2,319 → 493 B | 6,782 → 2,064 B |

四个对照臂均恰好派发一次内存 GET。每个契约的两臂候选 ID、请求顺序、断言、用量扣减口径和可读取报告一致。观测站验证 HTTP 200，资产登记验证 HTTP 204，均为 1/1 义务已测、`PASS`、`COMPLETE`。A2 的账本各记录一次脚本化模型调用。累计模型消息约减少 70%。明细保存在本地 `.eduwork/a2-required-read-comparison.json`。

历史范围核对使用本地 `.eduwork/p3b28-acceptance-bec965f/`。其中 `release-v2/phase-05.json` 有 14 条上下文快照、9 次分组工具选择和 7 个 IR 实例，`release-v4/phase-07.json` 有 16 条快照、13 次分组工具选择和 7 个实例。用归档原文、Focus 模式和 IR 投影重放首决策，两条轨迹在 A1 与 A2 均先进入脚本化模型，自动动作和 HTTP 均为零。节省只适用于上述单义务对照，真实模型的 Token、延迟和完成率仍待独立验证。

## 准入与恢复证据

- 多候选继续让 Agent 逐项选择。唯一但未获必做证明、开放输入、无有效候选、请求预算耗尽和历史 UNKNOWN 均无自动派发。允许写入的目标或启用 HITL 时仍走原 Agent 路径。
- 候选在图内选择后失效时，原动作零派发并报告准入变化。原任务守卫再次发现失效时返回原 `UNKNOWN_CANDIDATE_ID`。已测候选的重复调用零派发。固定异常回执仍产生 `ASSERTION_FAILED`，记录一次已测义务并保留失败断言及报告。
- SQLite 持久化路径在工具执行后暂停。暂停前没有模型请求，已有一条 `EVIDENCE_COMMITTED` HTTP 步骤。恢复后仅做一次脚本化总结，保留原 `run_id`、步骤回执和一次派发。审批、未知写入及 UNKNOWN 用量继续由原机制处理。

A2 专项 **16 passed**。工具、准入、预算、审批、步骤恢复及用量定向组 **161 passed**，该组包含部分 A2 专项用例。Focus、Design 候选入口和完成判据定向组另有 **62 passed**。Ruff、`git diff --check` 和新增报告相对链接检查通过。真实模型及外部业务 HTTP 均为零。

P3-B2.8 保持 **0/5、NO-GO**，原门槛 **4/5**。C1.2 未完成，C1.1 和 C2 默认关闭。下一阶段建议优先验证现有 Web 审批和恢复入口。在获得陌生契约上的证据前，保留 A2 当前只读范围。
