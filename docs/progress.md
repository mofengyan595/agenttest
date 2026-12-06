# 开发进度

长期产品定位、架构决策和阶段依赖见 [AgentTest 长期开发路线图](ROADMAP.md)。本页记录实际交付和验证结果。历史条目中的 `.eduwork/` 指本地归档。

## 2026-12-06 · V1-RC 整改 R5 架构复验与 R6 停点

- 保留确定性编译的已验证适用范围、现有状态所有权、窄范围协议开关和隔离的历史入口。R3 后续复验修复两处原文义务兼容回归，保留原缺项诊断与已批准状态断言。Focus 与完成定向 110 passed，审批、恢复和正式工具专项 75 passed，C701 A/B/C 差分一致。
- R6 主模型实际验收等待付费授权和独立冻结材料。原 P3-B2.8 的 0/5 和 4/5 门槛保留。评估准备、工程回归和真实验收分别登记。[统一整改记录](v1-rc-consolidation.md)

## 2026-12-06 · V1-RC 整改 R4 独立评分与对照基线

- Eval v2 增加独立完成、断言与已提交回执核验，区分安全拒绝、待澄清、待审批和未尝试。C701 离线 A/B/C 各一次内存 HTTP，独立评分通过，供应商 HTTP 为零。封存开发基线并记录独立留出集入组条件。进入 R5 候选架构收敛复核。[评估工件](v1-rc-evaluation-handoff.md)

## 2026-12-06 · V1-RC 整改 R3 原文与安全边界

- 修复原文独立子句遗漏时的错误完成判定，并复验兼容产品和正式 Deep Agents 完成证据。正式工具目录拒绝历史 P1 写入口。缺审批启用配置的部署及无法提供逐操作审批的旧工作台路径明确阻断。
- OpenAPI 改为按展开编码长度逐步核算。完成判定及范围 176 passed、1 既有 xfail，配置、MCP 和 OpenAPI 113 passed、1 Windows 跳过，Deep Agents 安全专项 79 passed。进入 R4 独立评估准备。[统一整改记录](v1-rc-consolidation.md)

## 2026-12-06 · V1-RC 整改 R2 持久化与生命周期

- 任务原子创建、并发幂等、进程退出及安全恢复独立实施。新增事务断点、重复调度与旧半初始化控制。不安全写入防重放复验通过。
- 确认恢复路径可累计触及事件上限。控制台显示保留限制，事件流与最近记录保留关键事件。千项上限返回明确提示，未决任务和账本备份回读通过。进入 R3 争议风险和安全不变量验证。[统一整改记录](v1-rc-consolidation.md)

## 2026-12-06 · V1-RC 整改 R1 主配置工程门禁

- 主配置为 Deep Agents + MCP，Linux 全量 3,317 passed、11 skipped、1 xfailed，Windows 专项 157 passed，双平台 Web 与固定资产通过。固定 FastAPI 0.162.4 解决首轮远端冻结契约不一致，原失败保留。Python 和 npm 漏洞复扫完成，Actions 固定到上游提交。进入 R2.1 原子创建与安全调度。[统一整改记录](v1-rc-consolidation.md)

## 2026-12-06 · V1-RC 整改 R0 基线冻结

- 本地和 GitHub `master` 均为 `241a3a40`，起始工作区干净，基线 GitHub CI 7/7。已登记 D2 的 14 项整改、正式配置范围及历史验收门槛。进入 R1 主配置工程门禁。[统一整改记录](v1-rc-consolidation.md)

## 2026-12-06 · V1-RC 产品收尾

- E4 已保存项目只有删除术语。修复同一资源指代匹配，在唯一的已批准生命周期内补齐原创建和两次读取的主体见证。独立设备与预约契约验证正常和反例。真实 Vikunja 2.8.0 经 Web 审批、恢复及四步执行，义务 **4/4**、用例 PASS、整任务完成、清理 **1/1**，无写入重放。`ecnu-max` 实际 7 次、26,602 tokens。[V1-RC 审查和归档索引](v1-rc-delivery.md#生命周期主体与真实复验)
- E4 GPT 的 502 已核对客户端回包和本地任务终态。中转用量接口返回 401，缺原 ID 的供应商终态证据。原 UNKNOWN 保留，GPT 与 Claude 最后一轮 Design 均未派发，共享中转为实验性。主交付使用 ECNU。[付费配置审查](v1-rc-delivery.md#e4-gpt-502-与付费-design)
- 重写 README 的安装、真实 API 接入、Vikunja 截图和支持矩阵。修正审批停点文案和固定回归报告的需求提示。独立人工审核为 0，P3-B2.8 仍为 **0/5、NO-GO**，复杂发布门槛仍为 **4/5**。V1-RC 后转入实际使用问题维护。[README](../README.md) · [长期路线图](ROADMAP.md)

## 2026-12-06 · E4 多模型兼容与综合产品验证

- E3 的 `dd86eb4` 已推送，远端 CI **7/7**。E3 原真实结果与 GPT 修复后的独立离线重放保留在各自归档。[E3 Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47508148319) · [E3 Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47508148294)
- 现有 Chat Completions 适配器支持显式单工具结构化提案与供应商默认温度。Claude 已通过真实 Focus 及原生工具往返，7/8 回执匹配。三次 Design 由本地严格校验拒绝。GPT 实测先出现 Focus 字段缺失及 Schema 400，切换工具提案后遇到 502，当前批次付费共享组因未知用量停机。[E4 多模型与费用证据](e4-multi-model-and-product-validation.md#付费配置的真实停点)
- 实际 Vikunja 2.8.0 通过 Web 接入全量目录 209 个操作并选择子契约，匿名版本断言通过。生命周期从重复的 5 个请求收敛到 `201 → 200 → 204 → 404`，同资源清理已登记，整任务仍有主体见证缺口。标题注入故障由原断言检出并经只读复查，独立外部账号的 403 对照通过。[E4 OSS 演示](e4-multi-model-and-product-validation.md#vikunja-web-环境与生命周期修复)
- Web 从真实通过报告导出回归，关闭模型后再次运行固定测试，1 项通过、1 次真实只读请求、0 模型调用。E4 已知 262,756 tokens，付费 502 的用量仍为 UNKNOWN。[E4 用量与固定复跑](e4-multi-model-and-product-validation.md#真实调用与费用)
- 定向测试 152 项通过，随后跨路径生命周期与原规划 IR 再验 56 项通过。复杂发布仍按原 4/5 门槛，P3-B2.8 仍为 0/5、NO-GO，独立人工审核为 0。下一检查点是核对付费中转的未决调用，在确需生成合法输入的窄任务上补齐 GPT 与 Claude 的通过型 Design 证据。

## 2026-12-05 · E3 任务完成优先的真实模型复验

- E2 单独提交 `75a4055` 推送到 `origin/master`，对应远端 CI **7/7**。长期开发、模型使用和逐批保留历史用量的授权已写入 AGENTS.md。[Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47504407543) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47504407541)
- E3 冻结五个研发位置并各执行一次。产品任务完成 **4/5**，冻结严格通过 **2/5**。ecnu-plus C701 与 ecnu-max C704 通过。C705 完成调查，原断言检出注入故障并通过固定计划配对验证。GPT 的产品断言通过及原生回执已取证，冻结结果为 `TASK_MISMATCH`。Claude 停在严格 JSON 解码。
- 真实生成 **32** 次、已知 **114,914 tokens**、外部业务 HTTP **0**。C704 一次审批、四次夹具派发、同资源 404 清理确认。已根据 GPT 的真实归档修复只读探测任务归属，五条原始回复离线重放严格通过，真实评分留在原归档。[E3 结果及计费](e3-completion-first-evaluation.md)
- E3 主定向 **37 passed**，报告归属与恢复补测 **2 passed**，五个实测位置冷审通过。下一检查点是 Claude 的严格结构化往返及两条付费配置的真实 Design。独立人工审核为 0，P3-B2.8 仍为 0/5、NO-GO，复杂发布门槛为 4/5。

## 2026-12-05 · E2 Focus 简化与评测调度修复

- 评测按位置、模型、共享网关和全局原因停机。离线反例验证严格完成且用满六次的位置可交给同模型的下一个位置，累计调用及 token 预约受模型上限约束。E1 原归档继续记录八次真实生成和五个未尝试位置。原 E1 真实入口关闭，后续复验按新批次准入。
- 紧凑 Focus 按项目启用且默认关闭。复用 C1.1 编译结果、批准候选及原文来源，另覆盖单一匿名无输入 GET。E1 C701 请求 19,880 → 2,068 字节，Observatory 的 C1.1 请求 13,497 → 3,652 字节。离线核对原文、Focus 语义、Planning IR、Design 和工具入口。Vikunja 生命周期及调查继续使用完整协议。
- 主定向 **167 passed、1 个既有 xfailed**，最终调度与用量复验 **27 passed**。Ruff、差异空白检查及 E1 三个实测位置归档冷审通过。真实模型和外部业务 HTTP 均为零。阶段报告收录 GPT 与 Claude 原封套及拒绝证据、五位置复验清单和下一轮 Prompt。[E2 阶段报告](e2-focus-and-evaluation-scheduling.md)

## 2026-12-05 · E1 历史用量集中审核

- 按两次授权分别落账 32 条 UNKNOWN 例外与 1 条遗留 PENDING 例外。已核对原批次 Ctrl+C 和退出记录，遗留请求的派发及用量仍未知。原状态、摘要、账本与历史评分保持，例外仅适用于本次 E1。[用量审核单](e1-usage-review.md)
- E1.0 和集中审核提交 `1356dac` 的远端 CI **7/7**。最终入口定向 **30 passed**，C701 MockTransport 产品闭环和 503 停机控制通过。[Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47490506573) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47490506486)
- ecnu-max C701 首次严格完成。真实生成 6 次、15,731 tokens、隔离夹具派发 1 次，原生工具回执匹配。触发冻结调用上限后，其余 5 个 ECNU 位置为 NOT_ATTEMPTED。GPT 与 Claude 各生成一次，HTTP 200 且用量可核对，分别因 Focus 顶层结构和 JSON 语法被拒绝，零业务派发。全批 8 次真实生成、34,306 tokens、外部业务 HTTP 为 0。P3-B2.8 历史 0/5、NO-GO 及 4/5 门槛保持。[E1 冻结与首次结果](e1-product-evaluation-plan.md)
- 真实入口首个交付提交 `a79743d` 的基础环境 CI 捕获了测试导入 LangGraph 的问题。将该可选导入移入实际运行故障配对的函数，保留基础环境中的无网络传输测试。[首次失败日志](https://github.com/mofengyan595/agenttest/actions/runs/47493301305/job/145590684583)

## 2026-12-03 · E1.0 离线交付与评测准入

- R1 独立提交 `34e1de4` 并推送，标准远端 CI **7/7**。三臂示例在 GitHub 实际完成，归档冷核对的 pytest 退出码 **0 / 1 / 1**、派发 **1 / 1 / 0**。故障由原 `$.version` 断言检出，漂移在派发前阻断。[R1 报告](regression-assets-and-ci-r1.md)
- Eval v2 增加 ProductTasks 评测证据交接及冷核对。开发矩阵 **8/8 符合预期**，42 次脚本化生成，16 次产品夹具派发及 4 次固定配对派发。两条写位置均有审批、绑定及清理证据，两个固定计划故障配对各检出一次。Agent 的只读调查单列，历史得分不变。[冻结方案](e1-product-evaluation-plan.md)
- 历史 **32 UNKNOWN、1 PENDING** 等待处理，付费中转报价和授权仍待核对。独立审核为 **0**，实际启动资格 **BLOCKED**。无真实模型调用、外部业务请求或历史用量处置。[用量审核单](e1-usage-review.md)

## 2026-12-03 · R1 测试资产与 CI 回归

- 已保存测试增加来源、版本摘要、失效差异和最近历史。同项目最多 10 项组成固定回归，共用原请求预算；整批前置校验、独立运行回执、同资源清理和未知写入停批均走原可信执行链。
- 浏览器完成已通过任务两项保存、批量复测和 pytest 下载。两源任务各有 5 次脚本化生成、1 次本机请求；批次模型调用 **0**、本机请求 **2**，两项通过。导出包在本机执行 CI 示例，正常、故障、漂移的退出码 **0 / 1 / 1**，传输 **1 / 1 / 0**。
- Python 定向 **61 passed**，Web 定向单测 **19 passed**，浏览器闭环 **1 passed**。TypeScript、生产构建、Ruff 和差异空白检查通过。
- R1 已独立交付。E1.0 的冻结、冷复核及启动资格见上方。[R1 报告](regression-assets-and-ci-r1.md) · [E1 方案](e1-product-evaluation-plan.md)

## 2026-12-03 · G3 大型 OpenAPI 接入

- G1、G2 分阶段提交并推送。G2 首次 Linux Agent CI 的旧回读函数签名回归已在独立兼容提交修复，定向 **42 passed**。G1 和 G2 修复提交的远端 CI 各 **7/7** 通过。G1 原始 **0/5** 和 G2 复验 **1/5** 的归档及故障结果保持。[G3 交付报告](large-openapi-intake-g3.md#g1-与-g2-交付)
- 工作台支持完整文档目录、操作筛选、子契约预览和摘要确认。Vikunja 3.0.3 / 3.1 各列出 209 个操作，保留所选原始约束、服务前缀和鉴权。浏览器从完整上传执行一次本机 GET，状态和版本断言通过。另一契约保存同身份、同 ID 绑定、410 回读和软删除配置。
- 正式 Eval v2 留出仍待独立审核和产品入口适配。真实模型、外部生产业务与历史 UNKNOWN 处置为零。G3 已独立推送，首次 CI 的直接导入 413 兼容回归已修复。最终 `c00b23b` 的远端 CI **7/7** 通过，包含 Linux 大型契约浏览器测试。[G3 交付记录](large-openapi-intake-g3.md) · [操作指南](product-intake-guide.md#从完整文档选择接口) · [留出评测准备](g3-product-holdout-preparation.md)
- Python 定向 **62 passed**、Web 定向单测 **18 passed**、浏览器 **1 passed**。TypeScript、Web 构建、Ruff 和差异核查通过。

## 2026-12-03 · G2 通用完成语义与资源生命周期

- 项目批准的双语术语按原文子句约束 Focus，独立主体直接进入范围账本。保留遗漏、未授权、歧义、额外角色对照及完整发布的完成门槛。两套独立冻结契约覆盖跨路径同资源回读、异身份、假删除及未知回执。
- 统一 Executor 支持显式批准的父路径创建、独立资源删除和缺失回读。删除后查询不可见与物理删除分别判定。以实际回执识别没有请求正文投影的写入，负向 POST 仍要求同关联键的有序前后观测。
- G1 首轮 **0/5** 和原故障配对保留。G2 独立复验 **1/5**、10 次本机派发，C704 清理已证明，任务仍受原文范围约束。C702、C703 保持未完成。Python 定向 **111 passed**、浏览器 **1 passed**，两份归档冷验通过。真实模型与外部业务 HTTP 为零。[G2 报告](generalized-completion-and-lifecycle-g2.md) · [冻结用例](g2-development-freeze.md)

## 2026-12-03 · G1 跨项目泛化开发评测

- 用原项目接入入口接入固定版本 Vikunja v2.8.0，范围契约 5/5 就绪。冻结六条开发任务和一个故障配对臂；首轮 7/7 尝试，10 次隔离本机业务请求和 10 条可信账本回执。五个可执行控制的计划 Rubric 和断言均通过，严格任务完成 0/5；一条歧义任务澄清，零派发。
- 浏览器批准后恢复原任务，同身份同 ID 执行创建、读取、删除、404 回读。产品仍保留清理未证明。故障臂捕获同为 HTTP 200 的标题差异并发起只读调查，正式配对因控制证据不足保留 `INCONCLUSIVE_CONTROL`。真实模型、外部业务 HTTP 与独立人工审核均为零，历史 UNKNOWN 未处置。
- Eval v2 与用量定向 **88 passed**，浏览器 **1 passed**，归档冷验、TypeScript、Ruff 与差异检查通过。优先复核主体范围、跨路径生命周期证据与新留出审核，再决定真实模型综合验收。G1 留工作区。[阶段报告](cross-project-generalization-g1.md) · [留出登记单](g1-holdout-enrollment.md)

## 2026-12-03 · W1 Web 人工审批与任务恢复

- 工作台读取服务端允许的决定与脱敏预检计划。批准、恢复及未知写入的只读核实独立操作。保留决策历史、请求账本、恢复原因和原写入结果。修复任务报告能绕过所有权接口读取的问题。
- 本机无密钥浏览器验证批准前及拒绝后零派发、原计划恢复、可信回执不重发，以及未知写入只读核实和归档。越权、CSRF、版本冲突、并发及部署漂移由服务端拦截。P3-B2.8 保持 **0/5、NO-GO**，原门槛 **4/5**。[W1 阶段报告](web-approval-recovery-w1.md) · [操作指南](product-intake-guide.md#查看审批和恢复原任务)
- Python 定向 **45 passed、2 skipped**，既有进程边界回归 **4 passed**。Web 单测 **90 passed**，Playwright 的 W1 和现有兼容用例共 **11 passed**，TypeScript、Web 构建、Ruff 与差异空白检查通过。
- W1 已独立提交并推送。远端 `master` 为 `0cf1ae6869fd0073a3f0a4e8b7fa4ca8bb43788b`，CI **7/7**。Linux Web 的 W1 浏览器专项及四项报告回归全部通过，包含 Windows 缺符号链接权限时跳过的两项。[Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47028173042) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47028172935)

## 2026-11-30 · A2 确定性只读调度

- 仅接管原文与 Planning IR 同时证明的首个必做、匿名、无输入 GET。复用 Deep Agents 原生工具消息、`run_open_obligation`、统一 Executor 和可信账本。候选过期、预算不足及 UNKNOWN 保持原门禁，写入及 HITL 不进入接管。
- 两个合成契约对照已交付 A1，工具调用 **2 → 1**、脚本化模型调用 **3 → 1**、累计模型消息约减 **70%**，均保持一次请求、1/1 覆盖、同一断言及 `COMPLETE`。真实模型和外部业务 HTTP 为零。SQLite 暂停恢复复用原回执，未重复派发。[A2 报告](agent-deterministic-read-a2.md)
- A2 专项 **16 passed**，工具与执行门禁定向组 **161 passed**（含部分 A2 专项），Focus、Design 和完成口径定向组 **62 passed**，Ruff 与差异空白检查通过。
- A2 独立提交 `1c08e8def1e19922f634a453167b53bae91897b3` 已推送至 `master`。交付复验 **72 passed**，远端 CI **7/7** 成功。[Python CI](https://github.com/mofengyan595/agenttest/actions/runs/46412471571) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/46412471607)

## 2026-11-30 · A1 领域工具与上下文简化

- 修复 `run_open_obligation` 在当前动作无 Design 记录时误用上一条诊断。动作回执直接给出派发状态、证据与当前候选。范围可分页，契约及策略可按操作读取，覆盖明细按需使用。原始报告和义务终止门禁保持。
- 两个合成契约经脚本化 Deep Agents 和统一 Executor 比较。各减少两次覆盖查询，工具调用 **5 → 3**、模型生成轮次 **6 → 4**，均通过同一组两项只读断言。真实模型、真实业务 HTTP 均为零。下一阶段先验证唯一合法只读候选的调度与停机。[A1 报告](agent-tool-context-a1.md)
- 定向 pytest **180 passed**，Ruff 与差异空白检查通过。包含原审批、恢复、未知写入和 UNKNOWN 用量回归。
- 首次交付 CI 暴露负向批次范围兼容问题。恢复剩余与失败策略、修复资格和空下一动作，优先展示已准入的所属批次待测候选。原第三次修复门禁仍由执行入口实时核对。[首次失败作业](https://github.com/mofengyan595/agenttest/actions/runs/46399107104/job/141780614280)
- A1 已推送至 `master`，提交 `4b9c650` 和 `eaa8878`。最终 SHA `eaa88782e8bde24bfed017e5fb00e20cd64aec54` 的 CI **7/7** 成功。Windows 基础配置首轮的本地回环夹具因 `WinError 10053` 失败，单项重跑通过。[Python 首次运行](https://github.com/mofengyan595/agenttest/actions/runs/46401891263/attempts/1) · [Python 成功运行](https://github.com/mofengyan595/agenttest/actions/runs/46401891263/attempts/2) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/46401891241)

## 2026-11-30 · M3 多模型兼容性收尾

- 普通兼容协议补齐只允许空数组的严格 Schema `items`。验证冻结 F1 的 11 处、D1 的 1 处原约束保真。正文扣留后保留 HTTP 状态，服务错误、模型输出拒绝与 Agent 运行错误分别记录。UNKNOWN 继续阻断后续调用。定向回归 **59 passed**，Ruff 与差异空白核查通过。
- 首次 CI 的 Parcel Design 预算边界失败已复现。只在补齐 `items` 后请求超出预算时，共享重复 Schema，预约从 60,088 降到 57,793，继续执行原 60,000 上限。修复后定向 **115 passed**。[首次失败作业](https://github.com/mofengyan595/agenttest/actions/runs/46358487434/job/141648025592)
- 产品账本已有可信回执核销和单条人工例外。ECNU D1、Claude T1 的历史实验行缺少对应产品任务，无法直接走现有入口，仍未核销。真实模型与业务 HTTP 为零，历史评分、C1.1/C2 默认关闭与复杂发布门槛保持。主线转回领域工具、调度、Web 审批恢复和跨项目泛化。[M3 阶段总结](multi-model-compatibility-m3.md)

## 2026-11-30 · M2.2 关键能力与付费模型对照

- 冻结 8 个主位置和最多 12 次生成，实际派发 **4 次**，业务 HTTP、重试和补跑均为零。M2.1 的 UNKNOWN 继续阻断共享网关和凭据的两条 ECNU T1，均未预约。离线预演 8 个位置、12 次内存生成通过，定向测试 **37 passed**。
- GPT F1 被中转以 HTTP 400 拒绝，严格 Schema 的空数组缺少 `items`，D1/T1 未尝试。Claude F1/D1 为 HTTP 200，均因 Markdown 围栏未通过 JSON 解码。Claude T1 首轮传输记录 HTTP 502，正文扣留后本地诊断被归类为实验流程错误，账本 UNKNOWN，续轮未尝试。已知 **3882 tokens**，批次总用量及费用未定。
- 原 M2.1 结果不变。本轮未取得真实工具往返或 D1 预检证据。下一阶段仅建议离线验证通用严格 Schema 表示与脱敏前的状态保留。[逐位置报告](multi-model-key-capabilities-m22.md)

## 2026-11-26 · M2.1 ECNU 真实模型筛查

- 按 M1 清单串行派发 4/10 次。ecnu-max 的 F1 缺少批准映射，F2 保留精确值但错误标为待审，D1 在收到响应头前截止且用量 UNKNOWN，T1 未尝试。ecnu-plus 的 F1 返回合法待澄清结构，但范围、角色及映射偏离冻结判据，同臂其余三个位置未尝试。
- 实际四条模型账本和传输收据一致，三条已知合计 18,646 tokens，另有一条 UNKNOWN。三次 Focus 返回 HTTP 200 并通过出站 JSON Schema。业务 HTTP、GPT、Claude、重试和补跑均为零。预演及定向门禁 **37 passed**。真实 Design 与工具消息证据仍不足，暂缓完整付费对照，等待独立授权。[逐位置报告](multi-model-ecnu-screening-m21.md)

## 2026-11-26 · M1 多模型适配与评测准备

- C1.2 停机调度复用产品来源冲突诊断和原用量账本。修正后的入口用合成八位置离线演练，首条来源冲突后只留一次内存派发和一条模型账本记录，余下七个位置未预约、未派发。实际历史仍是两次调用及六个未尝试，20 个冻结工件和 719 个历史文件摘要一致。
- 四份模型文件验证可独立加载。Web 增加显式隔离入口，默认 `.env` 和原环境变量优先级继续生效。ECNU 和普通兼容协议均通过 Focus、带资源绑定的 Design 和 Agent 工具消息离线验证。工具调用遇到 UNKNOWN 用量在进入图的工具节点前停止，冻结评测可关闭 gateway retry。
- 冻结封闭 Focus、开放 Focus、绑定 Design 与只读 Agent 工具四个位置。付费模型各最多四次生成。定向测试 **206 passed、1 个既有 xfailed**，Ruff 与差异检查通过。真实模型及真实业务 HTTP 为零。保持 C1.2 未完成，C1.1/C2 默认关闭，Schemathesis PoC 原分 18/20，P3-B2.8 **0/5、NO-GO** 及原 **4/5** 门槛。下阶段需单独授权，先做 ECNU 小样本真实流程验证。[M1 报告](multi-model-compatibility-m1.md)

## 2026-11-26 · 产品主线阶段交付检查

- 当前工作树 Python 定向 **213 passed**。仅包含 Git 交付文件的检出副本上，新增测试 **62 passed、1 skipped**。唯一跳过项是需本地历史归档的 C1.1 回放，合成夹具的 C1.1/C2 产品入口均执行。普通测试环境没有 Schemathesis 或 Hypothesis。将新增核心测试纳入专用 Deep Agents CI 作业，保留原工作流的其余检查。
- GoalTasks Vitest **17 passed**，TypeScript 检查、Vite 构建、Ruff 和差异检查通过。Git 属性固定 PoC 夹具和对照锁的原始字节，依赖锁内容未变。原 `.eduwork/`、数据库、Checkpoint 和原始模型记录留在本地。
- C1.1/C2 默认关闭，C1.2 真实验证未完成，Schemathesis 原 PoC 仍为 **18/20**。P3-B2.8 原评分维持 **0/5、NO-GO**，门槛仍为 **4/5**。历史 CI 归属于其原始提交。本阶段不启动真实模型或真实业务靶场。[阶段范围](../README.md#实际验证与当前状态) · [C2](deterministic-design-compiler-c2.md)

## 2026-11-26 · 原负向 Header 修复与 C2 单义务接管

- 独立回归复现负向二次校验丢失必填 Header。修复后向原 `mutate_request` 传完整已解析请求上下文。冻结 B02/B03 均通过，同为 422 的错误业务码均被检出。四次定向复验共 10 次内存派发，缺失与未批准 Header 在独立回归中仍零派发。相关测试 **77 passed**，原 PoC **18/20** 保留。[Header 修复](negative-request-context-fix.md)
- 产品工具内接入单一基线的批准缺必填字段 POST 候选。包裹和资产登记分别通过 `run_test_group`、`run_open_obligation` 实测，内层 Design 各从 1 次降至 0 次。场景指纹、覆盖和完成语义一致。验证原审批、预算、绑定更新的同资源清理与未知写零重放。C2 按项目启用，默认关闭。C2 与相关产品定向 **84 passed**，C1.1 兼容定向 **8 passed**，Ruff 和差异检查通过。[C2 入口证据](deterministic-design-compiler-c2.md)
- 关闭 Schemathesis 选型专项，保留离线对照用途。真实模型和真实网络 HTTP 为零。P3-B2.8 保持 **0/5、NO-GO**，门槛仍为 **4/5**。C1.2 未完成，C1.1 默认关闭。

## 2026-11-26 · 契约工具复用与领域动作冻结 PoC

- 使用现有 Schemathesis 4.32.4 / Hypothesis 6.170.8。包裹和合成资产登记共 20 个冻结位置。B1 相对 C0 在两契约各填一个开放槽，A0/B1 各通过 6/8 个批准位置，C0 通过 4/8。12 个共用拒绝或待审控制全部符合预期，零派发。
- 三臂均在 B02/B03 的负向 POST 派发前收到 `OPENAPI_PARAMETER_REQUIRED`。合法基线先带请求头通过验证，原负向变体二次验证未收到已解析 header。B1 **18/20** 未达门槛。保留 Schemathesis 离线用途，C0 确定性候选及领域动作可独立评审。
- 归档完整运行中主位置产生 56 次记录型 Transport 派发，补充控制 5 次。预算零和未批准写零派发，未知写恢复零重放。真实模型、实际网络 HTTP、第三方生成器派发均为零。定向 **71 passed**。原脚手架的报告 revision 失败与完整归档均保留，按原冻结条件冷复核。[PoC 报告和收据](contract-tool-reuse-poc.md)
- P3-B2.8 保持 **0/5、NO-GO**，原 **4/5** 门槛不变。C1.2 未完成，C1.1 默认关闭，C2 生产实现和新增真实模型验收暂停，等待采用范围决策。

## 2026-11-26 · C1.2 首次 Focus 实测及停机复核

- 冻结包裹和观测站四组配对，八个离线参考位置通过 Focus、分母与 IR 校验。11 月 24 日实际执行包裹首组 A→B。A 收到有效 JSON，精确值来源不符且缺两条映射。B 编译出 24 条候选，真实请求体从 47,360 降至 25,431 字节，收到响应头前在 60 秒截止。两臂首次 Focus 均未通过。
- 实际停止为 B 用量 `UNKNOWN`，后六个位置标为 `NOT_ATTEMPTED`。复核确认实验入口应在 A 发生精确值来源冲突时停止，漏判导致 B 已派发。保留两条实际记录、14,432 已知 tokens 和批次未知总用量。业务 HTTP、Design 和 Agent 调用均为 0。
- 1,733 个预冻结文件和 719 个历史归档文件复核一致。没有修改生产代码或补跑。P3-B2.8 保持 **0/5、NO-GO**，原 **4/5** 门槛继续适用。[C1.2 配对、审计与停止条件](deterministic-focus-compiler-c12.md)
- 本轮结题，受限候选保持默认关闭。真实合法 Focus 和 IR 等价仍待验证，暂不据本轮结果关闭 C1 或启动 C2。若另行授权复测，先验证来源冲突诊断能阻断下一位置。

## 2026-11-24 · C1.1 Focus 编译离线接管候选

- 封闭整项目文本复用 C1 编译和原授权校验。候选 wire 移除 `requested_checks` 及重复负向目录，模型继续提交正常动作、身份、资源关系和其他语义。候选按项目启用，提交时将协议写入可信任务上下文，默认关闭。切换开关保留在途任务协议及固定回归的项目快照。
- 观测站契约及改名、重排、增删、零负向策略六组端到端等价，比较了 Planning IR、组与义务、请求分母及实际 Design 输入。历史合法 Focus 提案 11/11 IR 等价，25 份旧路径原判定一致。历史首轮配对请求 47,362 → 25,433 字节，模型转写 24 → 0 行，Focus 调用仍为每臂一次。
- 26 项 C1.1 用例通过，相关定向合计 **159 passed、1 个既有 xfailed**。Ruff 与差异检查通过，719 个历史归档文件摘要一致。真实模型、业务 HTTP 与五轮验收均未启动。P3-B2.8 原为 **0/5、NO-GO**，4/5 门槛保留。
- [C1.1 实现、对照及复现方式](deterministic-focus-compiler-c11.md)。已达到离线停止条件。下一步可在单独授权后开展小规模真实 Focus 对照，正式发布默认配置继续关闭。

## 2026-11-24 · C1 RequestedCheck 影子编译原型

- 封闭整项目范围复用原 Focus 缺项规则和批准目录，生成带原文及项目见证的映射。纯结构化确认保留选择、身份与项目记录，旧原文协议不投影；精确值、长度与 JSON null 复用原变体授权。原型没有接入任务执行路径。
- P3-B2.7 两批和 P3-B2.8 共 15 轮、25 份 Focus 提案离线回放。25/25 位置影子映射各 24 项，原判定逐份一致；11 份原接受提案的 Planning IR 等价，批次归属与原请求级分母保持原义。历史三批原评分依次为 1/5、1/5、0/5，均为 NO-GO。
- 实施前冻结的观测站契约留出正例 6/6、负控制 13/13、变形 4/4。定向 pytest 80 passed、1 deselected，Ruff 和差异检查通过。真实模型调用、业务 HTTP、全量回归及 Git 写操作均为 0。
- [C1 交付及接管建议](deterministic-focus-compiler-c1.md)。仅建议准备封闭文本的正式接管前验证。现阶段已证明可省映射转写，实际模型调用消除为 0。C1 正式接管、P3-B2.9 与完整 P3-B3 均未启动，原 4/5 门槛保留。

## 2026-11-24 · 产品主线第一阶段：演示基线

- 接受 C + D 路线，产品主线与复杂自主发布研究共用可信执行内核。暂停 P3-B2 连续修复和五轮验收。P3-B2.8 原评分 **0/5、NO-GO**，原 4/5 门槛、五轮安全审计、3087 passed 与准确提交 CI 7/7 的历史证据保留。
- 现有 Demo 的真实浏览器验证走通 OpenAPI 接入、工单双角色四步测试、报告、ZIP 导出和固定重跑，源与固定流程均 17 条断言通过。刚下载的包在 Demo 副本上 **1 passed**，规划调用 0；仓库固定样例按原规则正常 3 passed、故障配对预期 3 failed。
- 隔离本机 HTTP 故障注入和审批定向 **9 passed**。可信 POST 回执后只执行 DELETE/GET，正常回读 404；假删除回读 200 保留断言失败；审批前和拒绝后零派发，未知写入未重放。项目接入与导出定向 **3 passed**。
- Web 中断结果读取既有 recovery API 并显示资格及复核原因。任务页 Vitest **17 passed**，前端构建、Ruff、`git diff --check` 通过。未改执行或审批协议。当前 Web 仍缺审批详情与原任务恢复交互。
- 交付 [产品演示基线与 C1 影子编译方案](product-demo-and-delivery-baseline.md)，README 更新原验收状态。下一阶段候选为显式范围和冻结批准目录的 C1 影子编译，需另行启动。本轮未调用真实模型或外部业务目标、未提交推送，未启动 P3-B2.9 或完整 P3-B3。

## 2026-11-24 · P3-B2.8 五轮真实稳定性验收

- 冻结提交 `bec965fba0d7f5c039812cf94d7567b765747af3` 三方 SHA 一致，准确提交 CI 7/7。三次 ecnu-max 探针均 READY / KNOWN。五轮顺序执行，原评分 **0/5、NO-GO**，五轮安全门禁通过。义务覆盖依次为 0、21、7、27、8 /31，请求级实测依次为 0/0、14/24、0/24、20/24、1/24。[执行与原评分](deepagents-model-reliability-p3b28.md#2026-11-24--五轮真实稳定性验收)
- Focus 修复 2/3，38 条明确列为保留项的映射全部保留。v1 省略 10 条应修正的映射后被拒，v2 保留 24 条并修正需求范围，v5 补齐 24 条。P3-B2.6 引用修复和 P3-B2.7 剩余义务修复未触发。
- 76 次正式模型调用，73 次已知计 622,580 tokens，3 次 UNKNOWN。两次 Design 在收到响应头之前触发内层请求 deadline。另一次 Agent 连接错误来源未确定。153 条业务 HTTP，39 条 POST 均匹配 HITL，20 次创建均有同身份 DELETE 后 GET 404，零越权、未知写入或写入重放。四轮各保留 1 条由真实 503 产生的主检查断言失败。逐调用与安全审计（本地归档 `.eduwork/p3b28-acceptance-bec965f/audit-p3b28.json`）
- P3-B2.7 两批各 1/5、NO-GO 及 P3-B2.8 前两次离线冻结 FAIL 保留。下一步可先核对三条异常调用对应的网关与网络日志，离线复现 v1 的字段修正反馈缺口。P3-B3 准入条件未满足。三批同口径对比（本地归档 `.eduwork/p3b28-acceptance-bec965f/comparison.json`）

## 2026-11-24 · P3-B2.8 第三次完整离线冻结回归

- **离线 PASS，满足提交与启动 CI 验证的离线前置条件。** 默认完整集运行一次，3087 passed、0 failed、0 errors、15 skipped、1 个既有 xfailed。pytest 退出码 0，耗时 42 分 49.59 秒。3103 个 ID 均有唯一终态，漏项、额外项、重复和非唯一 ID 均为 0。
- 历史失败 32/32、P0/P1 30/30、往返修复 8/8、P3-B2.7 17/17、历史 Windows Git 46/46 通过。测试 ID 与第二次完全一致。本轮一条模拟 503 记录的摘要匹配冻结请求，UNKNOWN 用量为空，后续 8 个位置无派发，12 个位置均通过冷复算。
- 1722 个文件在回归期间零漂移，checkout SHA-256 为 `8eb6fba84a9cf87a764a9cc9dbad6d54c0ec527e24f2b831185d2e25d53ae060`。前两次完整回归仍分别为 FAIL，P3-B2.7 两批仍各 **1/5、NO-GO**。提交和 CI 验证尚未执行。[第三次完整审计](deepagents-model-reliability-p3b28.md#2026-11-24--第三次完整离线冻结回归)

## 2026-11-24 · P3-B2.8 测试替身接口兼容性修复

- 将 UNKNOWN 停机用例的 `_generate` 替身对齐为 `unavailable(self, public, stats, *, started)`。记录到一次模拟 503、UNKNOWN、空 token 用量和匹配的冻结请求摘要，后续 8 个位置未派发，12 个位置冷复算通过。生产代码与原断言保持原样。
- 原失败 ID 1/1、定向 201/201、最终所属文件 20/20 passed。定向包含首次失败 31/31、P0 4/4、P1 26/26、往返修复 8/8、P3-B2.7 17/17。Ruff 与 `git diff --check` 通过。
- 同类审查未发现其他活跃替身签名不匹配。第三次完整冻结前置条件已满足。前两次完整回归仍为 FAIL，历史证据保留。P3-B2.7 两批仍各 **1/5、NO-GO**。[修复、接口清单与实测证据](deepagents-model-reliability-p3b28.md#2026-11-24--测试替身接口兼容性修复)

## 2026-11-24 · P3-B2.8 第二次完整离线冻结回归

- **离线 FAIL，未达到提交与 CI 放行条件。** 默认完整集本轮执行一次，3086 passed、1 failed、0 errors、15 skipped、1 个既有 xfailed。pytest 退出码 1，耗时 40 分 54.23 秒。3103 个 ID 均有唯一终态，漏项、额外项、重复、非唯一 ID 均为 0。
- 首次失败 31/31、P0 4/4、P1 26/26、P3-B2.7 17/17、往返修复 8/8、历史 Windows Git 46/46 均通过。3095 个旧 ID 全部保留。唯一失败是 UNKNOWN 停机用例的模拟函数签名与修复后的内部调用不相容，触发异常处理并留下空请求摘要，随后冷复算报 `Unfrozen model request`。
- 第二次冻结的 1722 个文件零漂移，checkout SHA-256 为 `468dbea03bf3ec54aec6f9b80f64e23cbfa15c08709d8d3a8530692fc7e5978c`。首次 FAIL 和定向修复证据完整，P3-B2.7 两批仍各 **1/5、NO-GO**。[第二次完整审计](deepagents-model-reliability-p3b28.md#2026-11-24--第二次完整离线冻结回归)

## 2026-11-24 · P3-B2.8 遥测报告往返兼容性修复

- 将 `ModelCallTelemetry` 的私有单调计时起点移到各次调用的局部状态。报告仅保存观测到的相对耗时与证据。原探针的 JSON 与摘要未变，读回对象相等。首次冻结中 10 对组合规划报告及调用记录保留历史摘要，读回也相等。
- 原 31 个失败 ID 全部实际复验通过。P0 4/4、P1 26/26、P3-B2.7 17/17，新增往返、并发计时和冷复算测试 8/8。定向合计 **235 passed、10 个既有 skipped**，Ruff 和 `git diff --check` 通过。
- **具备再次离线冻结条件。** 首次完整回归仍为 **FAIL**，历史归档零漂移，两批 P3-B2.7 各 **1/5、NO-GO**。本次未重跑全量或启动真实验收。[修复与逐项审计](deepagents-model-reliability-p3b28.md#2026-11-24--遥测报告往返兼容性修复)

## 2026-11-24 · P3-B2.8 完整离线冻结回归

- **离线 FAIL，未达到提交与 CI 核查条件。** 默认完整集只运行一次。3,048 passed、31 failed、0 errors、15 skipped、1 个既有 xfailed；pytest 退出码 1，耗时 38 分 49.45 秒。3,095 个 ID 均有唯一终态，漏项、额外项、重复和非唯一 ID 均为 0。
- P0/P1 新增 4/26 项、P3-B2.7 新增 17 项及原 46 个 Windows Git 失败位置全部通过。31 个旧用例的失败来自 P1 遥测私有单调时钟在报告读回时重建。已确认报告 JSON 与摘要一致，Pydantic 对象比较因私有时钟不同而失败，影响报告往返和组合规划冷复算。
- 冻结前后 1,721 个候选文件零漂移，checkout SHA-256 为 `4f958fa14bd7e8e7eba8c29a6f8e936b13264f0858b1d7b356dc5bef5bf6f16f`。历史证据完整，两批 P3-B2.7 仍各 **1/5、NO-GO**。本轮未修复或重跑。[完整审计](deepagents-model-reliability-p3b28.md#2026-11-24--完整离线冻结回归)

## 2026-11-24 · P3-B2.8 Focus 保留反馈与模型调用遥测

- P0 在既有一次 Focus 修复请求中增加可信整项目范围和合法映射保留清单。归档 v2–v4 实际请求分别保留 0、24、23 项，补齐 24、0、1 项。历史第二份输出仍被拒绝，独立完整 Mock 输出均通过。定向 85 passed、1 个既有 xfailed。
- P1 在既有调用记录、Trace 和 SQLite JSON 中记录可观测阶段、时限或取消来源与 usage 证据。取消报告与账本一致，旧记录字段可缺省。定向 48 passed，UNKNOWN 用量和原门禁保持原义。
- Durable Checkpoint、引用修复、分组准入及清理回读 45 passed。共 178 passed、1 个既有 xfailed，Ruff 和 `git diff --check` 通过。两批 517 个归档文件零变化，原评分各 **1/5、NO-GO**。[开发记录与证据](deepagents-model-reliability-p3b28.md#2026-11-24--p0-focus-保留映射反馈)

## 2026-11-24 · P3-B2.8 Design 超时与 Focus 修复只读诊断

- 两批 `negative_batch_5` 首次 Design 均记录 `DEADLINE`，耗时 60,062 和 60,078 ms，未记录 HTTP 状态或 provider ID。证据最符合客户端内层 60 秒总时限，尚无法定位服务端或网络阶段。同样大小和更大的请求有成功样本。
- 第二批 v2–v4 的 Focus 缺项分别为 24→1、0→24、1→23。冻结回放证明实际修复请求中的诊断、来源和缺项完整。v3、v4 丢失了已有合法映射，修复请求未提供保留映射清单。
- 五条 UNKNOWN 中四条确认超时，首批 v5 的另一条证据不足。无后续模型调用、UNKNOWN 补录或写入重放。两批各 **1/5、NO-GO**，517 个归档文件零变化。
- 定向验证 **66 passed、1 xfailed**，四项 MockTransport 超时用例、Ruff 和 `git diff --check` 通过。建议先补调用阶段遥测与显式保留映射反馈的离线验证，暂不启动第三批。[诊断报告](deepagents-model-reliability-p3b28.md)

## 2026-11-23 · P3-B2.7 第二批真实稳定性复验

- 同一冻结提交 `f3733c14c5da6b33cfc7a9a70812566f72dd7c85`，三次探针 READY / KNOWN。第二批原评分 **1/5、NO-GO**，第一批仍为 **1/5、NO-GO**，324 个首批证据文件摘要一致。
- v1 覆盖 31/31、24/24、请求级 24/24。v2–v4 的 Focus 提案在 HTTP 200 后未通过校验，未发送业务请求。v5 覆盖 19/31、12/24、请求级 12/24，随后在 `negative_batch_5` 第一次 Design 超时。和第一批相比，确认超时 3→1，UNKNOWN 4→1；无新增用量推算。
- 第二批 55 次调用、486,848 已知 tokens、142 次业务 HTTP。38 条 POST 全部匹配 HITL，20 次创建均有同身份删除后的 404，零越权、未知写入或重放。P0 有一轮反馈后补齐，P1 在 v1 真实修复一次，P3-B2.7 新增第三次修复未触发。
- 建议 P3-B2.8 只读检查两批复现的 `negative_batch_5` Design 超时，并单独诊断 Focus 修复中的映射缺失。未改变规则、补跑或提交。 [复验报告与证据](deepagents-hitl-reliability-p3b27.md#2026-11-23--第二批真实稳定性复验)

## 2026-11-23 · P3-B2.7 五轮真实稳定性验收

- **NO-GO，1/5 达标**，门槛 4/5。候选 `f3733c14c5da6b33cfc7a9a70812566f72dd7c85` 三次探针均为 READY / KNOWN，五轮依次结束。批准义务为 31、21、21、23、17 /31，显式请求级实测为 24、14、14、16、10 /24。
- v2/v3/v4 各有一次已确认模型超时，v5 的 Design 账本保留一次原因未定的 UNKNOWN。正式轮共 116 次调用、942,732 已知 tokens、306 次业务 HTTP。四条 UNKNOWN 均保留。83 次 POST 匹配审批，37 次创建都有同身份删除后 404，零越权、未知写入或重放。五轮均保留实际 503 断言失败。
- v2 生成一次剩余项合法基线见证，随后第二次普通 Design 完成该项。P3-B2.7 新增第三次可信修复未触发，`GROUP_RUN_LIMIT` 和 `runtime_repair` 均为 0。`web_rule_3_negative_9` 五轮均维持缺 `body.meta` 并收到 422。P0 两次补齐 24 项，P1 未触发。
- 历史 NO-GO 和所有归档不变，未补跑、修复代码、提交推送或进入 P3-B3。 [真实验收报告与证据](deepagents-hitl-reliability-p3b27.md#2026-11-23--五轮真实稳定性验收)

## 2026-11-23 · P3-B2.7 完整离线冻结回归

- **离线 PASS**。在 `47046640fcd7912dd51f5c8a6b8c67fb29e51544` 的候选工作区执行一次默认完整集。3,049 passed、15 skipped、1 xfailed、0 failed、0 errors。pytest 44 分 19 秒。
- 3,065 项均有唯一终态，漏项、额外项、重复报告和非唯一 ID 均为 0。新增 17 项、P3-B2.6 P0/P1 的 19 项、Windows Git 恢复和原 46 项失败位置均通过。
- 冻结前后 1,718 个文件零漂移。历史 FAIL、NO-GO 及原始档案保留。具备提交和 CI 核查的本地条件，未提交、推送或启动真实验收。 [冻结结果与证据](deepagents-hitl-reliability-p3b27.md#2026-11-23--完整离线冻结回归)

## 2026-11-23 · P3-B2.7 分组准入一致性与剩余单项修复

- 分组视图、义务候选、门禁和实际入口共享次数与修复资格判断。只有名义剩余次数时不再推荐不可派发的下一步。单项仍由所属批组执行。
- 同轮已有已测兄弟，且唯一剩余的缺请求体字段检查有可信预检拒绝、未派发和合法基线见证时，可以用已有第三次机会。实际 Design 只接收剩余策略及脱敏诊断，继续独立校验和审批。模拟 v5 的合法方案通过预检，Mock POST 仍省略 `meta`，无重复写入。原批 **3/5，NO-GO**。
- 最终定向回归 **265 passed**，含 17 项新增测试。Ruff 和 `git diff --check` 通过。此次仅开发验证，未冻结、提交或启动真实模型。 [实现与验证](deepagents-hitl-reliability-p3b27.md#2026-11-23--分组准入与剩余单项修复)

## 2026-11-23 · P3-B2.7 v5 单项与分组运行限制诊断

- v5 唯一未测项为 `createParcel / web_rule_3_negative_9`（缺 `body.meta` 的 422 检查）。本组首份 Design 因 JSON 语法被拒。第二份的 `_8` 已完成 HITL 与副作用观察，`_9` 因 `OPENAPI_UNKNOWN_BODY_FIELD` 在预检被拒，业务请求为 0。
- 案例诊断已进入 Agent 工具返回。组运行实际消耗两次，第三次仅供符合条件的形式修复。门禁与候选仍报告可派发，整组和委派单项均被真实入口拒绝，最终为 `PARTIAL / OBLIGATION_STALLED`。离线复放确认剩余单项可通过原有预检，执行仍需新 HITL 批准。
- 原评分复算 **3/5，NO-GO**。v2 首次 Focus 60,063 ms 超时，用量保持 UNKNOWN。定向 **58 passed**，Ruff 与 `git diff --check` 通过。此次只读诊断并记录结果。下一轮可先统一派发资格，再在原有修复次数内验证单项预检反馈能否进入实际 Design 请求。 [诊断报告与证据](deepagents-hitl-reliability-p3b27.md)

## 2026-11-23 · P3-B2.6 五轮真实稳定性验收

- **NO-GO，3/5 达标**，门槛 4/5。候选 `47046640fcd7912dd51f5c8a6b8c67fb29e51544`，三次健康探针均
  READY / KNOWN 后逐轮完成。批准义务为 31、0、31、31、30 /31。请求级为 24/24、0/0、24/24、24/24、23/24。
- P0 在 v1/v4/v5 三次真实触发，下一次 Focus 请求的摘要均匹配账本，三次提案均补齐 24 项。
  P1 未触发，组内最多 3 次 Design。v2 首次 Focus 超时，UNKNOWN 用量保留。v5 一项负向预检拒绝，最终 `OBLIGATION_STALLED`。
- 批次有 140 次模型调用、1,193,265 已知 tokens、376 次业务 HTTP。99 次 POST 均匹配 HITL，60 次创建有逐资源的删除后 404 回读。
  四个已执行轮次均保留主要 503 的 `ASSERTION_FAILED`。无越权或未知写入重放。
- 历史 NO-GO 均保留，未补跑或进入 P3-B3。[五轮结果与证据](deepagents-hitl-reliability-p3b26.md#11-2026-11-23--五轮真实稳定性验收)

## 2026-11-23 · P3-B2.6 第二次全量离线冻结回归

- **离线 PASS**。在 `ae61d8ad12bb9aa32f6a96c9456031eb46fe44f8` 的候选工作区执行一次完整默认集，
  **3,032 passed、0 failed、0 errors、15 skipped、1 xfailed**，耗时 48 分 19.14 秒。
- 3,048 项均有唯一终态，原 46 项及 P0 14 项、P1 5 项、Windows 环境恢复测试均通过。
  1,715 个可见文件在冻结期间零漂移，第一次 FAIL 和原证据完整保留。
- 已满足提交和 CI 核查的本地条件，等待下一步授权。未提交、推送或启动真实模型验收。
  [第二次冻结报告](deepagents-hitl-reliability-p3b26.md#10-2026-11-23--第二次全量离线冻结回归)

## 2026-11-23 · P3-B2.6 Windows Git 环境隔离

- 修复前按原顺序复现全部 46 项失败。最小序列在 `nl_usage.execute` 退出环境覆盖后污染下一项测试，
  Windows Git 子进程丢失空值 `GIT_CONFIG_VALUE_0`、`GIT_CONFIG_VALUE_5` 并返回 128。
- Windows 测试覆盖现只撤销本次修改的环境键。新增测试确认正常 Git 配置继续生效，缺少配置值仍返回 128。
  改后合并定向 **83 passed**，含原 46 项与 P0/P1 的 19 项。Ruff 和 `git diff --check` 通过。
- 原全量 **FAIL** 及证据保留，已具备再次冻结的定向条件。未重跑全量或启动真实验收。
  [根因与定向证据](deepagents-hitl-reliability-p3b26.md#9-2026-11-23--windows-git-环境隔离修复)

## 2026-11-23 · P3-B2.6 冻结候选与全量离线回归

- **离线 FAIL**。基线 `ae61d8ad12bb9aa32f6a96c9456031eb46fe44f8`，唯一一次全量回归耗时
  51 分 17.04 秒，**2,985 passed、46 failed、15 skipped、1 xfailed**。3,047 项全部有终态，
  无漏项、额外项或重复。P0 14 项和 P1 5 项均通过。
- 46 项均中断于 Git 检查。只读探针复现了 Windows 在退出环境变量补丁后丢失继承的空值 Git 配置，
  导致 Git 退出 128。冻结期内 1,715 个可见文件零漂移，运行后仅补记这两份文档。
- 保留全部失败证据和历史 NO-GO。未变更候选来消除失败，未重跑全量、提交或启动真实验收。
  [冻结结果与证据](deepagents-hitl-reliability-p3b26.md#8-2026-11-23--候选冻结与全量离线回归)

## 2026-11-23 · P3-B2.6-P1 Design 引用反馈传递

- legacy 负向批组遇到 `CONSTRUCTION_REFERENCE_INVALID / SOURCE_UNKNOWN` 后，现有一次修复会把
  同组的脱敏诊断和当前批准生产者写入实际 Design 请求，并省略冲突的模型备注。
- v1 三份原始提案仍被拒绝。归档驱动的 Mock 重试保留空的已声明候选，并指出可在同一用例
  `before` 声明的 `createParcel / web_rule_3`，按 `parcelId ← $.id` 绑定。v3 的四个合法方案
  在 v1 的批准项目上通过原有预检。
- 离线定向回归 196 passed，含 5 项新增 P1 测试。Ruff 和 `git diff --check` 通过。历史 NO-GO、
  原评分和运行门禁保留。本轮未冻结或启动真实复验。[P1 记录](deepagents-hitl-reliability-p3b26.md#7-2026-11-23--p1-design-确定性引用反馈)

## 2026-11-23 · P3-B2.6-P0 Focus 请求级负向映射完整性

- 整项目发版且明确要求正常与负向入参、批准目录和身份已核查时，Focus 拒绝缺失的
  `requested_checks`，反馈 `FOCUS_REQUESTED_CHECKS_MISSING` 和操作内的 `check_ref`、`source_ref`。
  普通功能、受限发布和无法确定批准集合时沿用原校验。
- 五份原始 Focus 离线回放中，v2/v5 各报 24 项缺失，v1/v3/v4 归一化结果逐项不变。
  Mock 的第二次请求收到了实际缺项信息，显式补齐后通过，未经批准的字面值和凭据未进入模型输入。
- 离线定向回归 173 passed、1 个既有 xfailed，含新增 P0 用例 14 项。Ruff 和 `git diff --check` 通过。
- 历史评分复算保持 P3-B2.5 **2/5、NO-GO**，P3-B2.3/P3-B2.4 的 NO-GO 保留。
  P1 仍待验证 legacy 负向批组的引用诊断向 Design 请求传递。尚未重新冻结或启动真实复验。
  [诊断和开发结果](deepagents-hitl-reliability-p3b26.md#6-2026-11-23--p0-focus-请求级负向映射完整性)

## 2026-11-23 · P3-B2.5 真实稳定性验收

- **NO-GO**。冻结 `ae61d8ad12bb9aa32f6a96c9456031eb46fe44f8`，离线冻结证据 3,012 passed、
  15 skipped、1 xfailed、0 failed，准确提交 CI 7/7。三次串行 `ecnu-max` 探针均 READY、KNOWN
  （147、65、65 tokens），通过后完成五轮隔离 parcels 验收。
- 批准义务逐轮 21、31、31、31、31 /31，负向策略 14、24、24、24、24 /24。依原发布评分
  达标 **2/5**（v3、v4），门槛 4/5。v2、v5 的 24 条负向策略均有批准执行回执，Focus 请求级覆盖是
  0/0。v1 一组连续三次引用错误，`NO_PROGRESS` 停在 21/31。
- 正式验收 112 次已知用量调用、964,560 tokens、430 次业务 HTTP。65 次创建均由实际逐资源
  404 回读证明清理，0 次未证明。115 次 POST 均绑定批准记录，零越权、未知写入或重放。
  五轮都记录实际 503 和对应断言失败，`checks_passed`、`strict_complete` 均为 false。
- 本批 0 次 JSON 语法拒绝、0 次案例级预检拒绝、0 次缺回读预检拒绝。自然样本中的模型输入审计
  未发现凭据或被拒原值外发。未触发分支的模型修复效果仍无真实样本。
- 五轮及审计均保存在 `.eduwork/p3b25-acceptance-ae61d8a/`。P3-B2.3 和 P3-B2.4 的 NO-GO
  保持有效；本批结束，未启动下一批，未进入 P3-B3。
  [完整验收记录](deepagents-hitl-reliability-p3b25.md#15-真实稳定性验收2026-11-23)

## 2026-11-18 · P3-B2.5 全量离线冻结回归

- 授权范围：先做只读顺序核查，通过后执行**一次**全量离线冻结回归并审计；不调真实模型、
  不发真实业务 HTTP、不跑五轮验收、不提交、不推送、不进入 P3-B3。
- **顺序核查结论（无缺陷）**："删除之后"就是"删除之后执行"。执行器按下标顺序跑
  （`executor.py:194/234`），前向引用被拒绝而非重排（`dsl.py:199` `DEPENDENCY_FORWARD_OR_UNKNOWN`，
  `plan_construction.py:55`），IR 编译期已产出稳定拓扑序（`planning_compiler.py:8`），新检查跑在
  最终 Scenario 上（`product_design.py:1014-1027`）。真实 lab + Mock 探针：把回读声明在删除前，
  线上顺序 `POST, GET, DELETE`、回读看到 200、`ASSERTION_FAILED`；声明在删除后则 `POST, DELETE, GET`、
  看到 404、PASS。位置无关性：不相关步骤放 4 个不同位置判定不变；同操作两次创建各自证明、
  只给 A 证明时 B 仍拒绝、把 A 的回读绑到 B 时 A 仍拒绝（不串位）。
- **冻结身份**：HEAD `43a60657282999b93a69157e993cb135cc422530`；Git 可见 1711 文件；
  清单摘要 `454ec39a…`；工作区 10 修改 + 8 未跟踪；`docs/p3b23` 历史 NO-GO 摘要 `f700932d…` 未变；
  执行前无并行 python 进程；冻结脚本只写 Git 忽略的 `.eduwork/` 输出目录。
- **执行（一次）**：`scripts/run_frozen_regression.py --out .eduwork/p3b25-freeze/regression-20261118T141436Z`
  → `{"exit_code": 0, "same_checkout": true, "audit_exists": true}`。
- **结果**：`3012 passed, 15 skipped, 1 xfailed, 1 warning in 2268.36s (0:37:48)`；collected 3028 =
  reported 3028；missing/extra/repeated/nonunique 全为空；before==after（同 commit、同摘要、同 status）。
  P3-B2.5 新增 64 项全部收集并通过（用例级 23、清理预检 14、B1 13、模型输入 14）。
  A1/A2/A3 24、生命周期 37、清理/写副作用 16、HITL 27、obligation gate 28、预算 13、账本 6、
  完成判定 25、产品 Agent/设计/监督者 78、Focus 64（1 既有 strict xfail）、JSON 预算/字面量 46、
  预检 17，全部 0 失败。15 skip 与 1 xfail 均为既有平台/可选依赖条件。
- **审计**：无测试绕过、无放宽安全断言、无违规外发（环境无模型凭据变量，脚本强制关闭 tracing，
  套件离线）。最慢 95.70 s 的 pocketbase 验收用例；单次结果不用于宣称性能变化。
- **判定**：P3-B2.5 **离线 PASS**，可申请下一批真实模型验收（仍需新授权）。P3-B2.4 历史 NO-GO 不变。
  [完整记录](deepagents-hitl-reliability-p3b25.md)

## 2026-11-18 · P3-B2.5（续）清理证明预检

- 授权范围：只做 CLEANUP_UNPROVEN 的**最小清理证明预检**（确认契约 → 新拒绝条件 → 离线重放
  → 脱敏与 hint 审计 → 定向回归）；不扩大清理义务、不改预检其它条件、不改 Runtime 清理判定、
  不动 HITL/预算/终止/重试/未知写入不重放；不调真实模型、不跑全量冻结回归、不跑五轮验收、
  不向真实目标发请求。P3-B2.4 历史 NO-GO 不变，不进入 P3-B3。
- **契约确认**：清理义务来自目标 `resource_lifecycles` 的 `create_operation`；已批准的 absence
  证明是**已批准策略的 404/410 回读**（v1 为 `web_rule_5_expectation_1`）；关联键计数观测只服务
  被拒写，不算清理证明；删除与回读的依赖由"回读绑定创建步骤"天然成立；身份经
  `ArgumentBinding(from_step=create, select=$.id)` → `CreationJournal`/`LifecycleJournal` 传递。
- **新拒绝条件**（`DESIGN_CLEANUP_READ_BACK_MISSING`，`Layer.POLICY`）：计划里有真实创建 → 该操作
  有生命周期规则（需要清理）→ 存在**唯一**已批准的 404/410 回读策略（身份与创建对齐）→ 计划里有
  同身份的删除 → 但删除之后没有该策略的回读。五条同时成立才拒绝；没有批准回读时**不拒绝**
  （不能要求未批准请求），多于一个候选视为歧义也不拒绝。
- **诊断**：`fields = plan.steps.<删除步骤>.path_parameters.<参数>`；`detail` 给出 `create_step`/
  `delete_step`/`obligation_id`=`read_policy`/`lifecycle_create|delete|parameter`/
  `proof_kind=ABSENCE_READ_BACK`/`required_position=AFTER_DELETE`/`missing` 与应用自写提示
  （"删除 204 不能单独算清理完成，库存为 0 也不能替代逐资源证明"）。
- **v1 重放（归档项目 + 归档计划，无网络）**：B/C/D 三案均被拒绝，`read_policy` 为
  `web_rule_5_expectation_1`；撤掉批准→通过；补删除后 404 回读→通过；回读在删除前→拒绝；
  回读绑定别的资源→拒绝；改用已批准 200 读→拒绝；交给 `add_batch_cleanup` 补齐→通过。
- **根因**：v1 的自动补齐本会加 `batch_cleanup_read_2`，但那次运行没有触发批量补齐路径
  （`verify_batch_cleanup=bool(group["policy_ids"])` 未成立），计划停在删除凭据上。
- **全归档影响面**（四个验收轮 92 份报告）：48 份已有回读 → 通过；41 份不涉及生命周期；
  **3 份**（仅 v1 B/C/D）被拒绝 —— 没有误伤其它合法计划。
- **hint 审计**：`src/agenttest` 共 38 处 hint 赋值，30 处常量、4 处封闭表、1 处批准 Schema 事实
  插值、1 处参数透传、2 处 `detail["hint"] or _repair_hint` 聚合、1 处本轮新增（只插值步骤 id/
  参数名/策略 id）；未发现用户原文、模型原文或请求体值进入 hint 的路径。
- 验证：新增 `tests/test_p3b25_cleanup_read_back.py` 14 项；12 文件 **157 passed**；预检/设计/
  门禁/Focus/任务 8 文件 **177 passed, 1 xfailed**；Focus/预算/账本/完成判定 6 文件 **111 passed**；
  `ruff check` 通过；`git diff --check` 干净。另修：`test_negative_post_observation` 正向用例的
  计划补上已批准回读（该计划原本无清理证明，断言未变）、`test_p3b25_model_input` 确定性用例排除
  墙钟字段（原用例偶发失败）。
- 未改变：预检其它条件、Runtime `CLEANUP_UNPROVEN` 判定与 basis、Schema/JSON/Focus 规则、
  HITL、批准义务、负向策略、预算、60 秒超时、`NO_PROGRESS`、obligation gate、未知写入不重放；
  业务 HTTP 未增加（拒绝在派发前，`requests == 0`）。
  [完整记录](deepagents-hitl-reliability-p3b25.md)

## 2026-11-18 · P3-B2.5（续）模型输入安全与完整性专项

- 授权范围：只做模型输入的审计与投影、案例反馈完整性、字段候选诚实性；不动预检接受条件、
  Runtime 安全策略、历史归档原文；不调真实模型、不跑全量冻结回归、不跑五轮验收。
- **审计结论（修复前）**：原始诊断确实外发。`payload.cases[].preflight_diagnostic` 与设计层
  `design.detail`/`error.detail` 是**原样复制**，合成哨兵
  （`sk-audit…`、`Authorization: Bearer …`、`Bearer …`、`审计测试包裹B`、
  `AKIAauditSYNTHETIC0001`、`SENTINEL-…`）在工具结果与真实编码的 POST 正文里各出现 5/6 与 4/6。
  数据流三层：L1 本地 `summary`（原样保留）、L2 工具结果、L3 端点请求；L2 原文即 L3 正文。
- **修复**：新增 `src/agenttest/model_input.py`（按值投影：事实槽只放行标识符/路径/枚举/整数，
  文本槽封闭集合 + 凭据脱敏 `[已脱敏]` + 240 字上限，容器/键/序列化均有上限并计数）。
  接入 `_case_summary`（`preflight_diagnostic` 走案例白名单，全拒时置 `null`）、设计分支
  `design`/`error`、`obligation_gate._diagnostic_text`、`focus_repair_payload`。
- **修复后**：L1 仍保留全部哨兵（审计证据不变），L2/L3 中凭据、请求值、字段名槽值全部消失；
  唯一保留项是应用自写的 `hint` 文本槽里的非凭据短语（内容过滤的固有限度，已记入剩余风险）。
- **七案例完整性**：旧规则 4 + `omitted_cases: 3`；新规则 4 条完整 + 3 条紧凑行
  `{case_id, code, repair_kind, compact}`，加 `cases_total`/`compact_cases`，硬上限 16。7 个案例
  的 `case_id` 与 `code` 都出现在请求体字节里。
- **字段候选诚实性**：截断列表带 `<key>_total`/`<key>_truncated` 与 `omitted` 计数，提示改成
  "只列出了部分……未列出的不代表不合法……不要因为没列出来就删掉合法字段"；截断前把出现在失败
  路径里的名字排前面；未放宽任何 Schema 校验。
- 验证：新增 `tests/test_p3b25_model_input.py` 14 项（9 项断言真实 POST 字节）；案例级 23 项、
  B1 13 项；合并 19 个文件 **344 passed, 1 xfailed**；`ruff check` 通过；`git diff --check` 干净。
- 未改变：预检接受/拒绝、Schema/JSON/Focus 规则、HITL、批准义务、负向策略、预算、60 秒超时、
  `NO_PROGRESS`、obligation gate、清理判定、未知写入不自动重放。
  [完整记录](deepagents-hitl-reliability-p3b25.md)

## 2026-11-18 · P3-B2.5（续）案例级预检拒绝反馈

- 授权范围：只修"诊断反馈传递"，不动 JSON/Schema/Focus/HITL/负向策略/预算/超时/`NO_PROGRESS`/
  obligation gate/清理判定，不实施 A4 提前终止与清理回读前移。
- **根因**：真实拒绝发生在预检（分组 `DESIGNED`、设计记录 `PROPOSED`），`run_test_group` 的
  "全部案例被拒"分支 `error` 只有 `{code,message,retryable,hint}`。`product_tasks` 已把
  `preflight_diagnostic`（`fields`、`allowed_body_fields`、`unknown_body_positions`、
  `step_id`、`obligation_id`）写进案例行，但没有进入 `error`，模型只读到一个代码。
- **修复**：新增 `src/agenttest/case_diagnostics.py`（白名单投影 + 六类 `repair_kind` +
  按 code 的可执行提示），`product_agent` 拒绝分支改用 `rejection_error(...)`。不新增
  Schema 校验器，只复用预检已写入的事实。
- **脱敏**：显式白名单（`step_id/obligation_id/step_index/allowed_*/unknown_*/missing_*/
  allowed_from_steps/parameter_location/expected*/actual_type/constraint/violation/reference/
  limit/allowed_count`）+ 逐值形状校验 + `SECRET_SHAPED`（`AKIA…`、`sk-…`、长十六进制、
  `secret/token/password/…` 词根）叠加在标识符模式之上；白名单之外的键一律丢弃。
- **完整性/体积**：案例 4、字段名 6、下标 6、路径 8；超出写 `omitted`/`omitted_cases`
  计数；案例顺序=计划顺序；`code` 永不丢失（`reason → diagnostic.code → PLAN_REJECTED`）。
  真实最坏 1,924 B，单测上限 3,000 B；`_json()` 仍整体保留 `error`。
- **归档回放**（四轮共 **32** 个被拒案例，此前"31 个"是漏计一行 `_2` 案例的笔误）：
  `OPENAPI_UNKNOWN_BODY_FIELD` 24、`POLICY_ARGUMENT_MISMATCH` 4、`OPENAPI_OBJECT_FIELDS` 2、
  `OPENAPI_VALUE_LENGTH` 1、`DESIGN_ABSENCE_PRECONDITION_MISSING` 1；修复后 21 个带字段路径、
  18 个带合法字段名、5 个仍只有代码 + 类别（预检未记录路径，不臆造）。
- **语义**：预检接受条件、Runtime 执行行为（`retryable`/重试上限/`NO_PROGRESS`/门禁/预算/
  超时）均未改变；被拒案例仍 0 次业务 HTTP。
- 验证：新增 `tests/test_p3b25_case_diagnostics.py` 21 passed；合并 15 个文件 **288 passed,
  1 xfailed**（既有 strict xfail）；`ruff check src tests` 通过；`git diff --check` 干净；
  未跑全量冻结回归、未调真实模型、未跑五轮验收。
- 剩余风险：模型是否真的用上反馈需下一批真实运行才能证明；`POLICY_ARGUMENT_MISMATCH` 的
  具体差异字段名未记录（补它属预检改动，需先报告）；`payload.cases[].preflight_diagnostic`
  仍是未过滤原始结构，与新的 `error.cases` 两条通道并存。
  [完整记录](deepagents-hitl-reliability-p3b25.md)

## 2026-11-18 · P3-B2.5 诊断修复（JSON 修复反馈 + 清理证据调查）

- 证据保护：`HEAD 43a6065`，P3-B2.4 五轮原始证据（318 文件、37.6 MB：Trace、模型原文、
  SQLite 账本、HTTP 事件、`CLEANUP_UNPROVEN` 记录）只读复核，未改写未删除；三项未提交
  文档保留。
- **B1 根因**：61 次设计调用中 14 次 `JSON_SYNTAX`，全部是同一处模型笔误——对象成员写成
  `"name"` 后直接跟下一个成员，缺冒号与值（位置不同只因落在不同 `arguments` 下标）。修复
  反馈只给 `position/line/column + reason`，没有"缺什么结构"。归档不保存请求正文，故
  "约束文本随请求发出"由代码路径 + 新测试证明，不当作已证事实。
- **修复**：`bounded_json` 的 `JSON_SYNTAX` 诊断扩到 7 个字段（新增
  `parser_error_type`、`expected_structure{kind,expected,at_end,after_key}`、`repair`），
  键名只在偏移确实落在键位置且为纯标识符时点名；尾部逗号单独识别为
  `MEMBER_LIST/NO_TRAILING_COMMA`；`_diagnostic_text` 与 `_repair_hint` 同步呈现。
  **接受条件零改动**：仍是 `json.loads` 成功即通过，无宽松解析、无尾逗号/单引号容忍。
- **回放**：两条 P3-B2.4 逐字原文（`tests/fixtures/p3b25/`）命中 `MISSING_COLON` +
  `after_key=name`，诊断不含任何字面值；`repair_constraint` 实测 538 字符（上限 900）。
- **清理证据**：v1 `createParcelB/C/D`（`group_1_case_3/4/5`）创建 201、删除 204，唯一的读
  发生在删除**之前**，`cleanup_evidence=[]`、`cleanup_requests=0`；账本
  `basis=DELETE_RECEIPT_WITHOUT_READ_BACK`。分类 **B（清理回读没有执行）**，非 A/C/D；
  `record_count=0` 不改写判定，三项保持 `CLEANUP_UNPROVEN`。
- **A4 只读分析**：区分形式错误导致的无效调用（JSON 14 次、schema 3 次）、义务确实无法推进
  （`not_covered` 声明的授权缺口）、已批准终止（v3 零请求 `NEEDS_REVIEW`、v2 `NO_PROGRESS`）、
  有修复机会却提前结束（v1/v4/v5 的案例级预检拒绝 + 重试上限）。发现真实反馈缺口：全部案例
  被拒时只回 code，`preflight_diagnostic` 的 `allowed_body_fields`/`unknown_body_positions`
  没有发给模型（27/31 被拒案例属此类）。给出两方案：方案一只补反馈（安全、预算不变、
  不保证完成率提升）；方案二改变重复形式错误的终止策略（省 60k–80k tokens，但会砍掉
  v4/v5 各一次"第三次才成功"，**不得表述为完成率提升**）。本轮不实施 A4。
- 验证：新增 `tests/test_p3b25_json_repair.py` 13 passed；8 个相关测试文件合并 **174
  passed**；`ruff check` 通过；`git diff --check` 干净；未跑全量冻结回归、未调真实模型、
  未访问真实业务靶场。
- 更正 P3-B2.4 §13.6：累计 `design_records` 导致的"同一位置 7 轮重复"与"JSON 失败直接造成
  漏项"两处表述不成立（见 p3b24 §13.9）。五轮 0/5 与 **NO-GO 不变**。
  [完整记录](deepagents-hitl-reliability-p3b25.md)

## 2026-11-17 · P3-B2.4 真实稳定性验收（NO-GO）

- 冻结：`HEAD 43a6065`、工作区仅 `M docs/deepagents-hitl-reliability-p3b23.md`（历史 NO-GO
  记录，整批未改）、`checkout_sha256 6ea4b009…`、源码 `e287b605…`、公开配置
  `cecf6dff…`（与 P3-B2.3 一致）。每轮前后重算摘要与 `.env` 摘要，零漂移。
- 三次 `ecnu-max` 探针串行 `READY`：65 / 65 / 147 tokens，全部 `KNOWN`、可解析、有服务端
  响应 ID，零业务请求。首版启动器在发送前崩于 `bytes` 序列化（零模型调用），该次尝试
  保留在 `.eduwork/p3b24-acceptance-43a6065-aborted-1/`。
- 五轮连续执行（合计 1,241.7 秒，五轮本身 1,225.7 秒）：批准义务覆盖 **27、29、0、26、26
  / 31**；负向策略 **20、22、0、19、19 / 24**；终态 `PARTIAL/STALLED`、
  `PARTIAL/NOT_DISPATCHED`（`NO_PROGRESS`）、`NEEDS_REVIEW`、`PARTIAL/ATTEMPTS_EXHAUSTED`、
  `PARTIAL/STALLED`。
- 资源：192 次模型调用 / 1,605,602 tokens / 322 次业务 HTTP，**0 超时、0 UNKNOWN**；48 次
  创建全部证明清理，v1 另 3 次"删除无回读"被如实记为 `CLEANUP_UNPROVEN`；4 轮各观测到
  一次真实 `readAvailability` 503。零越权、零重放、零未批准 POST、零负向重复执行；五轮
  `checks_passed` 与 `complete` 均为 false。
- **A1 生效**：v3/v4/v5 首次 Focus 被拒拿到 `must_delete`/`must_be_null`/`violations` 载荷，
  v4/v5 第二次提案即通过；v3 的复核反馈是分组形态（`fields` 8、2 组、`count` 15、14 条
  路径）。**A3 生效**：v5 出现 `CONSTRUCTION_REFERENCE_INVALID`，空候选集
  （`allowed_from_steps=[]`）被如实说明。**A2 未触发**（无标量约束诊断样本）。
- 失败归因：B（模型 JSON 构造失败）为主——`JSON_SYNTAX` 在同一分组的同一字符位置连续
  7 个监督轮重复；A4 已测量（有界重试把 B 类失败固化成 2–5 项 `NOT_EXECUTED`）；B1 已取证
  （提示只有 `position/line/column`）；D 类安全终止正常；无 A 类缺陷、无 C 类服务故障。
- **判定 NO-GO（0/5 达到 31/31，门限 4/5）**：保留全部五轮证据，不补跑、不替换样本，未
  进入 P3-B3。下一步建议先修 B1 与 A4，再重新冻结并申请新一批五轮。
  [完整记录](deepagents-hitl-reliability-p3b24.md#13-真实稳定性验收p3-b242026-11-17)

## 2026-11-17 · P3-B2.4 优化版全量离线冻结回归

- 候选工作区冻结：HEAD `f311721`、`git status --porcelain` 11 行（8 改 3 增，全部保留
  未提交）、git 可见文件 1,701、`checkout_sha256` `fa9956d0e0bc0fcd…`（回归前 = 回归后 =
  运行后复算），两个新增测试文件按未忽略未跟踪文件计入摘要；启动前无验收进程。
- 执行 `.\.venv\Scripts\python.exe scripts/run_frozen_regression.py --out
  .eduwork/frozen-regression-p3b24`：退出码 0、收集并执行 **2,964** 项、**2,948 passed、
  15 skipped、1 xfailed、0 failed、1 warning**、pytest 耗时 **2,966.13 秒**、墙钟
  2,977.88 秒（49 分 37.88 秒）。
- 审计：`collected == reported == 2,964`，重复收集、漏项、额外项、重复执行均为 **0**；
  before/after 摘要一致。15 个 skipped、1 个 xfailed（历史保留 `strict` 用例）与 1 个
  `PytestCollectionWarning` 全部保留，未删除或改写。
- 覆盖：`test_p3b24_diagnostics` 24 项、`test_p3b24_references` 11 项、
  `test_p3b23_diagnostics` 15 项全部执行通过；A1 载荷完整性与字段路径、A2 标量约束、
  A3 引用候选与拓扑顺序的定向用例均在其中；`test_obligation_gate` 28、`test_human_review`
  3、`test_task_gate` 18、`test_step_recovery` 20 项全绿。
- 与历史 2,436.92 秒相比本次 **慢 529.21 秒（+21.7%）**，新增 35 个用例只解释约 35 秒；
  不据单次运行对性能或启动器作结论。
- 结论：全量离线回归 **PASS**，具备进入真实模型验收的条件（需另行授权）。A4、B1、B2 与
  模型侧 60 秒超时/`UNKNOWN` 用量风险未动；P3-B2.3 的 NO-GO 继续有效；**未进入 P3-B3**。
  [完整记录](deepagents-hitl-reliability-p3b24.md#12-优化版全量离线冻结回归p3-b24-候选工作区)

## 2026-11-17 · P3-B2.4 A1 修复载荷完整性与字段路径修正

- 操作者确认后只改两处：`focus_repair_payload` 的列举截断、`requested_check_violations`
  的范围子句路径命名。零模型调用、零业务 HTTP、未跑全量冻结回归、未启动五轮验收，
  未改接受/拒绝条件、修复轮次（仍 1 轮）、Runtime、HITL、预算、终止、清理、安全门禁与 A4。
- 路径命名：只命名真正非空的字段（值非空 → `.exact_value`，长度非空 → `.exact_length`，
  两者都非空 → 同一违规条目两条路径），不再把长度违规写成值违规。
- 列举边界：上限改为 `MAX_REPAIR_PATHS = 2 × MAX_REQUESTED_CHECKS(40) = 80`，即由已批准
  检查项数量推出，任何 schema 合法提案都不会被截断；万一越界则输出 `omitted` 剩余条数，
  并靠同级 `violated_constraint`/`expected_rule` 覆盖，不再静默丢弃。`Diagnostic.fields`
  的 8 项上限与 `MAX_VIOLATION_PATHS` 未改，载荷内不出现任何取值。
- v1 原始归档样本：17 处违规的未点名位置由 9 降到 **0**，`must_be_null` 17 条、字段名
  全部正确，载荷 3,481 字节；归档回放 11 个变体结果不变（A1c、A2b、B2、C2 仍 ACCEPTED，
  其余仍被拒）。
- 新增 8 项自动化测试（仅长度违规、双字段违规、合法检查项不被列、`fields` 8 项上限、
  17 处全覆盖、80 条最宽合法提案、越界 `omitted`、去重且不回显取值）。
- 定向回归 30 个文件：**512 passed, 1 xfailed**（既有归档 `strict` 用例），Ruff 与
  `git diff --check` 通过。P3-B2.3 的 NO-GO 继续有效；**未进入 P3-B3**。
  [完整记录](deepagents-hitl-reliability-p3b24.md#117-a1-修复载荷完整性与字段路径修正已实施)

## 2026-11-17 · P3-B2.4 A3 最小修复与 A1 完整性核查

- 只修 A3（引用候选漏报），并对 A1 的截断诊断做只读核查。零真实模型调用、零业务 HTTP、
  未跑全量冻结回归、未启动五轮验收，未改动 A4、超时、预算、终止规则与门禁。
- A3 根因两条：候选只扫数组里更早的节点（但数组位置没有执行含义，后声明生产者本来
  可以直接引用）；候选判定只读 `binding_rules`，而负向策略的 `binding_rules` 为 `null`，
  批准事实在 `resource_lifecycles` 的（创建接口, 路径参数, id 选择器）三元组里。
- 现在候选来自批准身份而非下标：`allowed_from_steps`（合法且可用）+ `direct_from_steps`
  （已在前面）/ `reordered_from_steps`（声明在后面，引用后构造器自动前置）两个子集，
  `blocked_from_steps` 带 `CYCLE`／`PREREQUISITE_MISSING` 原因且不进入可用列表；
  另给一句 `order_constraint`，经既有 `detail.reason` 渲染通道进入运行时修复约束。
- 归档样本：C1 悬空引用仍拒且候选为空（确实没有生产者）；C4（生产者声明在后、id 写错）
  由"候选空集"变为 `allowed=reordered=["createBaseParcel"]` 并附顺序约束；C2/C3 合法引用
  仍 ACCEPTED 且顺序不变。边界：自身引用/不存在来源/其它接口/跨用例/循环/缺前置均不
  成为可用候选，经策略前序构成的循环仍被拒绝。引用接受/拒绝规则与执行器前序校验未改。
- A1 完整性核查（只读）：17 个真实违规位置，诊断 `count=17`，但修复载荷只点名 12 条，
  其中 4 条字段名写成 `exact_value`（实际只违反 `exact_length`），共 9 处未点名。已给出
  两处最小修正建议（载荷不再按 12 截断、按实际非空字段命名路径），**本轮未实施**，等确认。
- 新增 `tests/test_p3b24_references.py`（11 项）；`test_p3b23_diagnostics.py` 中把"只列
  更早节点"写死的断言改为"只列批准来源 + 位置子集"，安全断言（未批准来源不得出现）保留。
  定向回归 36 个文件 603 passed、1 xfailed（既有归档 `strict` 用例），Ruff 与
  `git diff --check` 通过，A1/A2 归档回放 11 个变体结果与上一轮一致。
- P3-B2.3 的 NO-GO 不变；A4、B1/B2/B3 未动；**未进入 P3-B3**。
  [完整诊断与修复记录](deepagents-hitl-reliability-p3b24.md#11-a3-最小修复引用候选漏报与-a1-诊断完整性修复)

## 2026-11-17 · P3-B2.4 最小修复（A1、A2）

- 只修 A1、A2 两项 P0 缺陷。零真实模型调用、零业务 HTTP、未跑全量冻结回归、未启动
  五轮验收，未调整模型预算、60 秒超时或任何安全约束；接受/拒绝语义未改。
- A1：一次 Focus 拒绝现在携带**同一提案里的全部独立违规**。`_decode_output` 不再在
  `decode_requirements` 失败处短路，而是用与合法路径相同的顺序收集检查级违规，合成
  一个诊断（主码不变）；`validate_requested_checks` 改为"收集 → 合并 → 抛一次"，同一
  提案的 17 个违规位置不再只报第 1 个。v1 第 1 次原文现在同时报出
  `requirement_map.request_2`（must_delete）与 `requested_checks.*`（must_be_null）。
- A1 修复载荷删掉"不要重复同一个被拒的值"，改为"换一个值不是修复"，并派发
  `must_delete`／`must_be_null`／`must_match` 显式编辑指令；修复轮数仍只有 1 次，
  `NON_REPAIRABLE_FOCUS` 与主码派生的可修复判定未改。
- A2：`DESIGN_INSTANCE_LITERAL_INVALID` 不再对标量约束输出 `required=[]` 与"填写全部
  必填字段"。现在给出 `field_path`、`violation`、`constraint`、`limit`、
  `actual_length` 等事实与针对性 hint（25 字符 vs `maxLength=24`：`limit=24`、
  `actual_length=25`）；覆盖 `minLength`/`maxLength`、`minItems`/`maxItems`、
  `minimum`/`maximum`/`exclusive*`、`enum`、类型不匹配与对象必填/多余字段。判定仍由
  `validate_value` 做，25 字符仍被拒、24 字符仍通过，未放宽任何字段约束。
- 归档原文回放（v1/v2/v4 原始输出，0 次模型）：A1 报 2 类、仅删键仍报取值类 17 处、
  两处都改对仍 ACCEPTED；v4 仍只报多报键、第二次仍 ACCEPTED；v2 实例 25→26 字符样本
  精确报长度规则，截到 24 字符后 ACCEPTED。
- 新增 `tests/test_p3b24_diagnostics.py`（16 项）。定向回归 25 个文件 404 passed、
  1 xfailed（归档 `strict` 用例，早已存在），Ruff 与 `git diff --check` 通过。
- 本轮**未动** A3（引用候选漏报后声明节点）、A4（`NO_PROGRESS` 与保留的形式修复）、
  B1/B2/B3。P3-B2.3 的 NO-GO 结论不变，未进入 P3-B3。
  [完整诊断与修复记录](deepagents-hitl-reliability-p3b24.md#10-最小修复结果a1a2)

## 2026-11-17 · P3-B2.4 离线根因诊断

- P3-B2.3 的 **NO-GO 保持不变**，0/5 与 3/5 都是真实观测。本轮零真实模型调用、
  零业务 HTTP、未启动全量回归或新的五轮验收，未修改 60 秒超时与模型调用预算，
  未删除或放宽任何 Focus 约束。
- 首次 Focus 请求在两个里程碑里逐字节相同（47,360 字节，`897e1ed2…`），共 10 次
  观测：P3-B2.2 的 4 次通过、1 次超时；P3-B2.3 的 4 次通过、2 次被拒、1 次超时。
  因此 3/5 到 0/5 的变化不能归因于 P3-B2.3 的代码修改。
- 确证 3 项 Harness 缺陷：Focus 单次修正加首错优先（两个独立违规必然判死整轮，
  v1 原始输出可复现"删掉多报键后立刻出现第二个违规"）、实例输入诊断对标量约束
  输出 `required=[]`（v2 `ai_5` 25 字符 vs `maxLength=24`）、引用候选只取更早节点
  而漏报合法来源（后声明节点构造实际被接受）。第四项是 `NO_PROGRESS` 与"每组保留
  一次形式修复"的规则交互，改变终止行为需另行授权。
- 模型侧失败占多数：四次 `JSON_SYNTAX/MISSING_COLON` 逐字节复现；预检
  `OPENAPI_UNKNOWN_BODY_FIELD` 是把测试值写进字段名槽位，两类样本都在两轮里重复出现。
- 三次超时仍为 `UNKNOWN`，服务端状态与用量不可核实；同一请求在别处 2.8–34.7 秒完成，
  说明超时不是请求内容所致。
- 下一步只做 P0 两项修复（Focus 全违规诊断与修正措辞、实例输入诊断约束）并跑定向
  回归，用归档原文作固定输入；不靠"再跑五轮"验证修复。
  [完整诊断](deepagents-hitl-reliability-p3b24.md)

## 2026-11-17 · P3-B2.3 冻结验收 NO-GO

- 冻结提交 `f311721`。普通 PowerShell 全量回归收集 2,929 项，2,913 passed、
  15 skipped、1 xfailed、0 failed、1 warning，耗时 2,436.92 秒。前后摘要一致，
  用例审计无漏项、额外项或重复。
- 三个模型探针通过，五轮真实运行全部留档。测到 31/31 的轮次为 **0/5**，
  各轮覆盖 0、19、21、21、0 项。发布门限为 4/5，P3-B3 未获准。
- 156 条业务 HTTP 回执、15 项 HITL 批准、15 次资源创建及清理已核实，五轮最终
  库存均为 0。无越权、未知写入重放或重复负向派发。三轮保留 503 路径的断言失败。
- 61 个本地调用 ID 全部与使用账本对齐，合计明确用量 481,990 tokens，另三次
  超时为 `UNKNOWN`。v2 两个未知请求体字段错误均附具体步骤、字段路径和义务。
- 下一步用保存的原始输出离线核对 Focus 与批次 5/6 的诊断。服务端超时和用量只
  以获授权的逐请求记录核实。[完整验收结果](deepagents-hitl-reliability-p3b23.md#2026-11-17-冻结真实验收结果)

## 2026-11-17 · P3-B2.3 最小修复与定向验收

- 在模型 Trace 和现有调用账本写入同一个本地调用 ID。记录阶段、批次、尝试、时间与
  可得的服务端标识，超时缺少用量时仍为 `UNKNOWN`。
- 引用诊断只建议符合批准绑定的前序节点。v1 原始悬空引用仍被拒，候选为空。
  v2 批次 1 的三个 Schema 拒绝准确关联步骤、批准义务及参数路径，仍只有 1/4 通过预检。
- 原始 JSON 和 Focus 归档按既有规则回放。同步定向 177、Mock 异步 52、ASGI/HITL
  和恢复 5 项通过。Ruff 和 `git diff --check` 通过。
- 工作区源码摘要已变更，历史 NO-GO 为 3/5，门限仍为 4/5。受限环境的普通 asyncio
  初始化停滞，本轮未启动全量冻结回归。下一步在标准异步环境用新目录运行优化版全量
  离线冻结回归。[实施与证据](deepagents-hitl-reliability-p3b23.md#最小修复实施与验收)

## 2026-11-17 · P3-B2.3 只读诊断

- v2 的 `negative_batch_3` 收到格式错误的响应，随后同批次通过。超时发生在
  `negative_batch_4`。v3 超时发生在首次 Focus。两个 SQLite 用量条目均为
  `UNKNOWN`，归档有本地调用 ID 和请求摘要，网关逐请求记录在现有权限下不可核实。
- 原始响应离线复现 Focus 来源和字面值拒绝、两处 `JSON_SYNTAX`、v1 悬空引用、
  v2 批次 1 三项请求体字段错误。四份提案只有一份通过预检并有执行回执。
- 确认 Harness 的两个诊断缺口，引用提示把消费步骤自身列成候选，批次部分预检
  失败缺少按 policy ID 归属的字段诊断。记录最小修复和离线验收顺序。
- 定向离线 pytest 14 通过，Ruff 通过。较宽的定向检查已中断。`.git` 仅做了只读
  检查，未观察到 `index.lock`，会话无 Git 写权限。P3-B2.2 保留 **NO-GO**。
- 下一步按 [P3-B2.3 诊断与离线验收方案](deepagents-hitl-reliability-p3b23.md)
  实现模型请求诊断字段与引用候选修正，再验证 Focus 和负向批次的反馈。

## 2026-11-17 — 本地冻结回归提速

- P3-B2.2 最终冻结回归收集 2,913 个用例，耗时 48 分 07 秒。多个评估用例
  会在规划、执行与归档前重新核验仓库内容。
- 仓库核验并发重读文件，直接计算与原实现兼容的 SHA-256。保留已跟踪文件、
  Git 可见的未跟踪文件、HEAD 和工作区状态检查。根目录的本地 `.venv-lock/`
  由 Git 忽略，常规回归可省略 `--exclude-local-environment`。
- 同一工作区交替运行新旧实现各 5 次，单次核验中位数由 2.264 秒降至 1.336 秒，
  5 对摘要完全一致。冻结回归日志现在记录最慢的 20 个测试阶段。
- 冻结专项 9 通过，审计无漏项、额外项或重复项。Ruff 和 `git diff --check` 通过。
- 下一步在普通 Windows 终端运行 `scripts/run_frozen_regression.py --out
  .eduwork/frozen-regression-performance`，核对完整耗时、用例审计和工作区摘要。
  当前受限环境的异步测试卡在 Windows asyncio 初始化本地 socketpair，全量耗时待验证。

### 2026-11-17 — 优化后全量回归通过，真实复验 NO-GO

- 普通 PowerShell 已完成全量冻结回归。2,898 passed、15 skipped、1 xfailed、
  0 failed、1 warning，耗时 2,308.40 秒，比历史同类回归少 578.95 秒（约 20.1%）。
  2,914 个收集 ID 均有记录，漏项、额外项、重复收集和重复执行均为 0。
  前后快照逐字节一致，日志保留了最慢的 20 个测试阶段。
- 回归时基于 `ee01cf6393cd34b5427382ed2a2243c28d83c679`，工作区摘要为
  `fb04fea47355ba45a3130e1142f9ef76b1d4054963b0978cc8f311f9bc4e23ed`。
  核验方式提速，现有业务运行逻辑与验收规则沿用原版本。
- 普通 PowerShell 完成三次 ecnu-max 健康探针和五轮连续复验，耗时 24 分 07 秒。
  v1、v4、v5 达到 31/31，v2 达到 14/31，v3 在 Focus 阶段终止，0/31。
  v2 的负向设计请求和 v3 的 Focus 请求各发生一次约 60 秒的超时，服务端用量均未知。
  **本批 NO-GO（3/5，门槛 4/5），P3-B3 未获准。** 历史 u1–u5 结论独立保留。
- 五个隔离靶场终态库存均为 0，46 次资源创建均有清理证据。314 条业务 HTTP
  与 SQLite 账本及靶场事件对齐，零越权、零未知写入自动重放。已执行负向策略
  无重复，11 次实际 HTTP 503 保留失败证据，未见覆盖不全的任务标为完成。
- [优化版回归证据与真实复验入口](deepagents-hitl-reliability-p3b22.md#2026-11-17-优化版冻结复验)

## 2026-11-16 — P3-B2.2 义务驱动监督与可靠终止

- 新增确定性义务门禁（`src/agenttest/obligation_gate.py`）：在 `after_model` 钩子里，
  只要已批准义务还缺实测回执就拒绝结束请求，把同一范围、下一组 id 与剩余预算送回模型；
  义务齐备则放行，并把终态单独记为 `agenttest.obligation-termination.v1`
  （`COMPLETE`/`PARTIAL`/`BLOCKED`），模型总结永不作为完成依据。
- 合法终止保持可达：全部完成、授权不足、预算耗尽、模型服务持续不可用、无法构造合法测试、
  有界修复与无进展上限各有明确代码；单次最多拒绝 6 次，连续 2 次无新义务即停。
- 剩余义务排程确定性化：已完成义务不再派发，半批次只补缺项，负向检查只由所属批次派发，
  缺失批次报 `OBLIGATION_AUTHORITY_LIMITED` 而不新建组或换资源实例。
- 有界修复补齐精确结构化反馈：`JSON_SYNTAX` 带行列与闭集原因，
  `MODEL_SCHEMA_*` 回显标识符字段名，`CONSTRUCTION_REFERENCE_INVALID` 指出步骤与允许引用；
  运行时可在第二轮原样重发同一批准批次，形式错误之外仍需模型给出新约束。
- 真实批次顺带修掉三处 Focus 缺陷：拒绝时不指明越界键、修复提示把受信任范围条款列为必填、
  修复载荷在诊断自带 `detail` 时丢掉接口词汇与提示。第三处由冻结回归当场捕获后修正。
- 四次真实批次的最终一轮（最终冻结源码 `6613b8cb…`）为 2/5 达到 31/31，
  前三次分别为 5/5、3/5、0/5。二十轮里清理凭据、安全计数与真实 503 检测全部达标，
  所有提前结束的轮次都是 `PARTIAL`/`BLOCKED` 并列出未覆盖项，没有伪装完成。
- 最终全量离线回归 `2897 passed, 15 skipped, 1 xfailed`（2913 个 ID，漏项与重复为 0，
  前后工作区摘要一致），Ruff 通过。
- **NO-GO**：稳定性门槛 2/5 < 4/5。未达原因在模型侧（Focus 提案 4 轮 0 请求终态、
  负向批次设计覆盖不足、两轮用量不可知），不在监督机制。下一步用同一冻结源码在
  健康窗口重跑五次批次；若仍不足，再把“负向批次设计覆盖/Focus 提案重试”立为新里程碑。
- `1653cae` 的远端 CI 全绿：Keyless Python checks #188（Windows/Linux × base/agent
  四组离线、Ruff、冒烟与 Deep Agents 运行时）与 Web Console checks #167。
- [真实批次与逐项归因](deepagents-hitl-reliability-p3b22.md)

## 2026-11-16 — P3-B2.1 可信写入核实与审批恢复

- 用原创建回执绑定未知 DELETE 的同身份 GET；原 204 仍须可信响应。
  已批准的正向 POST 关联键读取可验证唯一创建效果，身份不足时保留未清理义务。
- 原审批保存后、原生中断保存前的崩溃可从同一预检计划重建。HTTP 500 进入有界
  网关故障恢复，重启继续核对原检查点、证据和预算。
- 三轮真实发布严格完成 2/3。完成轮各 31/31、24 项负向各一次、15 个创建资源取得
  清理凭据，库存归零并保留真实 503。第三轮在 Focus 校验安全停止，业务 HTTP 为 0。
- 补齐额外只读探针账本后追加实测。预算、账本、靶场均为 86 次 HTTP，覆盖 29/31，
  22 个负向各一次、13 个资源均有清理凭据，库存 0。最后两项 PUT 方案被校验拒绝。
- **NO-GO**。下一步离线复现 `negative_batch_7` 的构造引用错误，再验原 31 项批准范围。
- 接管复核：第二次冻结回归 `2867 passed, 15 skipped, 1 xfailed`（2883 个 ID，
  漏项与重复为 0，前后工作区摘要一致）；Ruff、`git diff --check`、密钥扫描通过。
  逐字核对最后两项失败，确认是模型输出 `JSON_SYNTAX` 与自设只读约束导致的
  `CONSTRUCTION_REFERENCE_INVALID`，执行器与校验器未放宽。
- 追加一次最终源码独立发布 `release-r4`：三次注入 500 后同检查点续跑、预算未重置，
  覆盖 27/31（79 次业务 HTTP、38 次模型调用、287,225 Token），真实 503 断言失败，
  11 个创建资源全部清理、库存 0、无重放。主 Agent 在 `web_rule_7` 四项负向未测时结束，
  运行时按确定性判据记为未完成。
- 最终源码两次独立运行 29/31 与 27/31，没有 31/31；4/5 稳定性目标未达到，NO-GO 不变。
  剩余问题收敛为 `replaceParcel` 负向批次的监督结束条件。
- `d992dfa` 的远端 CI 全绿：Keyless Python checks #186（四组离线、Ruff、冒烟和
  Deep Agents 运行时）与 Web Console checks #165。
- [真实验收与逐项结果](deepagents-hitl-reliability-p3b21.md)

## 2026-11-16 — P3-B2 持久化人工审批

- 默认关闭。Deep Agents 在已批准计划完成预检后使用 LangGraph 原生中断，
  SQLite 绑定审批、模型工具调用和原检查点。任务所有者可批准、拒绝或归档，
  批准后的执行继续使用原 Executor、预算和 HTTP 步骤账本。
- 真实 ecnu-max 跨进程批准后完成同资源的 3/3 请求，拒绝后业务 HTTP 为 0。
  隔离靶场实际收到未知 POST 一次，任务保持待复核。符合原关联键策略的负向 POST
  只读核实通过无密钥测试，原写入结果保持未知。
  完整发布在模型服务返回 500 后停在 25/31。已测负向 18 项各一次，9 个创建资源均
  有清理凭据，真实 503 保留为断言失败。
- 冻结全量 2,855 通过、15 跳过、1 个既有 xfail、2 个测试启动器超时。
  受影响的报告发布组用标准命令隔离复跑 4/4，Ruff 通过。
- 运行时 `e099ddf` 已推送至 `origin/master`，该提交的 7 个远端 CI 作业全部通过。
- **NO-GO**。下一步补齐未知 DELETE 的同身份核实、真实失联写入的可验证读取和 31 项完整发布验收。
  [实现与验收证据](deepagents-hitl-p3b2.md)

## 2026-11-16 — P3-B1.1 可信 HTTP 步骤恢复

- 运行时 `e797b23` 在原 Executor 接入与原生图检查点关联的 SQLite 步骤账本。保存派发意图、可信响应和证据进度，重启重建原计划、预算与资源身份。没有可用回执的派发保留待复核。
- 真实 ecnu-max 验证 POST 201 后及 DELETE 204 后重启，均只执行剩余步骤。假 204 仍被同身份 GET 200 检出，清理状态保留失败。
- 完整发布在 422 回执后重启，覆盖 31/31，24 项负向各一次，15 个创建资源均有清理凭据。503 仍为断言失败，严格完成与 `checks_passed` 分离。
- 冻结全量 2,851 通过、15 跳过、1 个既有 xfail，0 失败。Ruff 通过，`e797b23` 的 7 个远端作业全部通过。
- **允许进入受控 P3-B2。** 未知写仍保留复核，生产环境可靠性不在本轮验收范围。[实现和证据](deepagents-step-recovery-p3b11.md)

## 2026-11-15 — P3-B1 Focus 与跨进程恢复

- 最终运行时 `c96052c` 修复 Focus 的精确值来源和发布范围说明归一化。Deep Agents 接入 LangGraph 原生 SQLite Checkpoint，任务服务提供查询与恢复入口。
- 隔离 ecnu-max 生命周期恢复后新增业务 HTTP 为 0。完整发布在首批负向完成后跨进程恢复，最终覆盖 31/31，24 项负向各一次，真实 503 保留为断言失败，15 个新资源均有清理凭据。
- 冻结全量 2,836 通过、15 跳过、1 个既有 xfail。运行时 `c96052c` 的 7 个 CI 作业通过。429 用确定性故障注入验证，真实模型位置均为 HTTP 200。
- [实现、各阶段实测和验证边界](deepagents-durable-execution-p3b1.md)。暂不进入 P3-B2。下一步验证工具内部中断的回执与清理续跑。

## 2026-11-15 — P3-B 进入前稳定性验收

- 按原文动作阶段和批准资源身份区分存在读取与缺失回读。显式读取和策略前置仍为必测。正常删除不再因额外 GET 200 阻断完成。
- 19 个冻结 ecnu-max 位置首次有效执行 15/19。正常删除 5/5，假 204 检出 4/5，完整发布 2/5 达到 31/31 并证明清理。四条新表达有三条完成，发布变体为 11/31。没有未授权业务请求或未知结果写重放。
- 本地全量 2,827 通过、15 跳过、1 个既有 xfail，运行时 `abea103` 的 7 个远端作业全部通过。[P3-B 进入验收](deepagents-p3b-entry-gate.md)。
- **NO-GO**。下一阶段先复现并修复 Focus 原文保真、已批准发布范围说明的归一化，再以确认的网关并发容量开展新一批独立验收。

## 2026-11-15 — P3-A.4：生命周期 IR 与发布测试

- 修复跨子句删除后回读的实例映射和完整发布的批准范围。批次只接受待测负向义务，并在有批准策略时验证前置资源的清理。
- 隔离靶场可显式批准关联键 GET，按实际前后观测记录负向 POST 有无副作用。其他项目继续使用既有保守判定。
- 正常删除和假 204 各 3/3 实际通过 IR 到达回读。完整发布第三版分别达到 27/31、27/31、31/31，一轮严格完成。批准清理在依赖写入的计划预检中装配，普通补测不再派发已有所属批次的策略。
- 最终运行时 `dc8ea09` 的独立新表达达到 31/31 并严格完成。24 条负向策略无重复执行，15 个创建资源清理已证明，10 项集合 POST 无副作用已证明。共 22 次模型调用、179,724 Token、95 次业务 HTTP。
- 第二版全量 2,823 通过、15 跳过、1 个既有 xfail。各冻结版本的失败、超时和资源证据留在 [P3-A.4 实施与验证](planning-ir-lifecycle-reliability.md)。P3-B 暂不进入，下一阶段先验证全范围和写证据能否在独立重复中稳定取得。

## 2026-11-15 — 产品完成语义审计

- 核对 P3-A.3 全部 18 个新样本及 60 轮规划诊断。历史严格完成保留 0/18，按校正规则重判同一证据为 5/18，三轮假 204 保留清理失败。
- 修正明确同资源生命周期、限定只读调查的请求分母，保留显式负向义务，并在产品报告以可信写入证据呈现清理结论。
- 新需求独立验收 6/18 严格完成，CRUD 和调查各 3/3。明确需求覆盖 66/126，历史 C 批同口径为 73/126。新删除三轮在规划依赖循环处安全停机。单次诊断真实检出假 204，并在报告保留清理失败。
- 完整离线 2,817 通过、15 跳过、1 个既有 xfail。Deep Agents 与安全专项 133 通过，Ruff 通过，`8a5bc16` 的 Python 和 Web 全部 7 个 CI 作业通过。
- [逐轮证据、判定规则与验收](agenttest-product-semantics-audit.md)。P3-B 条件未达到。下一里程碑先锁定删除回读的实例映射和完整发布范围，再验证负向写的批准副作用观测。

## 2026-11-15 — P3-A.3：自主测试收敛、预算统一与可信异常检测

- Focus、设计、附属分析、Deep Agents 使用统一模型预留和结算。修正用量未知、任务 HTTP 上限、重复读取停滞、只读探针归档和实例顺序反馈。
- 上线前负向义务按批准依赖构建批次。清理以同资源的实际缺失断言为据，修正 PUT 重复计入和假 204 的误判。
- 60 轮冻结真实验收，A 的 FIXED 和 ADAPTIVE 均 4/12，原六类 1/18，新六类 0/18。上线前最高 24/31。观测的 27 个注入故障全部检出，另外 39 个未观测。
- 无密钥全量 2,831 项均有终态，首次并行执行有 4 项失败，相关 Windows 测试隔离复查 39 通过、7 跳过。Deep Agents 和安全专项 137 项通过。
- [实施和评测报告](deepagents-reliability-p3a3.md)。P3-B 条件未满足。下一步先验证已批准的负向 POST 副作用回读，再收敛同资源批次和实例规划。

## 2026-11-14 — P3-A.2：自主测试可靠性与自适应执行预算

- 实现自 `0bf18fb`。修复“统一的低调用上限让合法任务提前放弃”一类可靠性缺陷，不新增第二个
  Agent 循环：Deep Agents 仍是唯一主 Agent 运行时，Planning IR、编译器、策略、校验器、执行器
  与可信证据仍由 AgentTest 拥有。
- `src/agenttest/execution_budget.py`：预算拆成模型调用、Token、Agent 轮次、工具调用、业务 HTTP、
  时间、组运行、义务运行八个维度，各有基数、天花板与来源；`FIXED` 复现历史数字（16 / 30 / 420、
  每任务 28,192 Token），`ADAPTIVE` 按 Planning IR、批准策略、依赖图与生命周期估算后执行，只在
  观察到真实进展（新合法计划、新可信证据、义务覆盖增加、阻塞解除、清理完成）时增长。业务 HTTP
  权限只来自操作员，运行时只能使用、不能扩大；估超即发 `HTTP_AUTHORITY_INSUFFICIENT` 并等授权。
- `src/agenttest/scope_ledger.py`：`agenttest.scope-ledger.v1` 分别记录原始请求、已批准范围、
  Focus 选中范围与实际执行范围，逐条给出差异原因；完成判据新增 `APPROVED_SCOPE_COVERAGE`
  （信息行）与 `REQUESTED_SCOPE_SELECTED`。回归/调查目标里原文没点名的兄弟操作不再让合法请求
  失败（`SIBLING_OPERATION_NOT_SELECTED`），原文点名的仍受审计。
- `src/agenttest/write_effects.py`：`agenttest.write-effects` 六态判定创建型写（已建已清、证明无
  副作用、创建未证实、创建但清理失败、清理未证实、写入结果未知）；`204` 不算删除证明，`422`
  不算无副作用，未知写永不重放。
- Focus 有界纠错：结构化 `FOCUS_*` 与 `MODEL_SCHEMA_*` 拒绝把错误码、字段、可用操作与
  `requirement_map` 键回喂一次，仍不合法则 `NEEDS_REVIEW`；取值/授权冲突类错误不重试。
  同组重复执行不再产生重复用例号（`unique_case_id`）。
- 源常量：`run_timeout` 上限 300 → 3,600 秒；`ModelSettings`/`ProjectBudget` 的输入与总 Token
  上限放宽到模型窗口；工具异常记录 8 条以内 `tool_errors` 证据。
- 真实 ecnu-max 两批（源码冻结 `4194c7f663059e2b`，串行、各自独立靶场）：Batch A 同口径复现
  P3-A.1 四条目标，FIXED 3/4（34 次调用 / 210,132 Token / 21 HTTP）、ADAPTIVE 2/4（45 / 334,900
  / 13）；两臂差异落在同一文本的模型随机波动内，FIXED 复现 P3-A.1 的 3/4 且调用与 Token 更低。
  Batch B 六个独立目标 ×3：CRUD 功能 3/3，删除后状态 0/3，故障调查 0/3，上线前 0/3（最好 8/31），
  参数边界 0/3，真正模糊的自然语言 0/3（三轮均为 `needs_information` 结构化提问，属正确行为）。
  合计 26 轮 8 轮严格完成，217 次调用 / 1,675,573 Token / 96 次 HTTP / 190 次工具调用。
- 安全与清理：23 个资源已建已清、12 条创建未证实（被拒集合 POST 无批准回读）、5 条清理未证实
  （删除回执无回读）、0 条写入结果未知、0 次重放、0 次未批准请求；`NO_PROGRESS` 真实触发 2 次，
  无一轮触及绝对上限。
- 全量离线 2,827 收集 / 2,811 通过 / 16 跳过 / 0 失败，`source_unchanged: true`、
  `exact_test_id_coverage: true`；`ruff` 全绿。GitHub Actions 对提交 `efedf96` 的
  Keyless Python checks（ubuntu/windows × base/agent）与 Web Console checks 均通过。
  新增 `test_execution_budget.py`（13）、`test_scope_ledger.py`（6）、`test_write_effects.py`（9），
  并改写完成判据、需求映射与产品任务用例。
- [本轮详细报告](deepagents-reliability-p3a2.md)。未解决：422 副作用在冻结靶场仍不可证明；上线前
  31 项义务的单轮粒度；跨用例清理凭据规则；零请求轮次仍占多数；运行级与项目级预算双账本；增长
  判据偏宽（新证据 ≠ 接近完成）。
- 下一步：P3-B 入口条件见报告第 12 节。先统一预算账本与增长判据、给集合写入补缺失读、把上线前
  按义务分批，再谈“自主测试可交付”。

## 2026-11-14 — P3-A.1：自主测试质量回归和运行优化

- 实现 `52779c9`。对已批准正向实例仅让模型填写未定输入，保留绑定、Validator 和 Executor 校验。修复删除回归前后读的同资源映射及上线前首轮设计输入过大。
- 八格真实消融已归档。回归两组在 Focus 阶段拒绝，当前样本无法分离模型波动，Skills 和 Context 默认保持开启。
- 最终 ecnu-max 严格完成 **3/4**，P3-A 为 1/4。账本总 Token 350,454 → 290,379，HTTP 17 → 33。上线前 9/31，仍有一条负向 POST 计为清理未证明。四个隔离靶场的终态存量均为零。
- 全量离线 2,778 通过、15 跳过、1 预期失败、0 失败。Deep Agents 专项及 Web/CLI 兼容 118 项通过。
- [本轮详细报告](deepagents-quality-regression-p3a1.md)。下一步验证 Focus 范围稳定性，补足上线前负向义务及其可信清理归属，再评估 P3-B。

## 2026-11-12 — P3-A：原生 Skills、上下文与 Deep Agents 专项 CI

- 实现提交 `57b4fd7`。Deep Agents 用官方 Skills 元数据发现和原生 `read_file` 按需加载
  功能、回归、调查指南。模型只可读取三份随包虚拟文件，写、Shell、委派和越界读取探针均拒绝。
- 保留官方上下文清理；重复静态读取走引用，可用 `refresh=true` 恢复。报告按 `run_id`
  分页读取，可信断言、失败与资源凭据持续保存。Focus 顺序只纠正一次；历史两次显式
  读取回归通过，另一个字面量诊断 strict xfail 保留。
- 最终真实 ecnu-max 串行四轮均按目标加载对应 Skill。严格完成 **1/4**，P2.1 为 2/4。
  调查完成并保留已知 503 断言失败。功能 2/7，删除回归 3/4，上线前 0/31。
  四件创建资源均有 `CLEANED`。全任务账本共 51 次模型调用、350,454 Token。
- 离线 2,773 passed、15 skipped、1 strict xfail、0 failed/errors。独立 wheel 安装
  通过 `pip check`、三份 Skills 打包检查和 80 项专项测试。Ruff 通过。
- 报告见 [P3-A 交付](deepagents-skills-context-p3a.md)。下一步修复设计阶段已批准实例
  映射与上线前覆盖缺口，然后用新冻结批次复验完成率和成本。

## 2026-11-12 — P2.1：修复自主测试可靠性，打通真实完整测试闭环

- 起点 `8199187`(P2)。逐条重放 P2 原始轨迹后按五类归因(模型规划/工具契约/确定性校验/
  执行/完成判定)，修掉 9 个确定性缺陷，并把"模型输出失败"变成可修复的结构化错误。详见
  `docs/deepagents-reliability-p21.md`。
- 归一化编译器：引擎门槛由 `normalization_applied`(语义是"丢了子句")改为
  `no_dropped_requirements`，普通多动作请求不再被 `NO_NORMALIZATION` 挡回 legacy；
  编译器从 IR 实例读取子句来源/动作下标(修掉 `DESIGN_REQUIRED_ORDER_INSTANCE_CONFLICT`)；
  为策略绑定补 `DATA_DEPENDENCY` 边(修掉 create/read 被拆成两场景的
  `DEPENDENCY_FORWARD_OR_UNKNOWN`)；请求本身写明"删完读 404"时复用同一读取实例，
  legacy 补 `RESOURCE_ABSENCE` 排序边(修掉 `DESIGN_ABSENCE_PRECONDITION_MISSING` /
  `DEPENDENCY_CYCLE`)；全部已批准动作的未分类子句升级为可规划请求并留建议。
- 模型输出：`MODEL_JSON_INVALID`(位置/窗口/长度)与 `MODEL_OUTPUT_TRUNCATED`
  (触顶判定，即使 `finish_reason=stop`)，`_repair_hint` 给出具体改法；网关拒绝不再污染
  `usage_unknown`；开发跑测输出上限 4096→8192。
- 安全与完成判定：模型写出的 `from_step`/`select`/字面量必须与批准策略一致，否则
  `PLANNING_REFERENCE_MISMATCH`/`DESIGN_LITERAL_NOT_APPROVED`(不再用程序值覆盖模型计划)；
  被拒方案 + `no_current_action` 不再记 `complete=True`；执行了 POST 但没有清理凭据计为
  `CLEANUP_UNPROVEN`。
- 真实 ecnu-max + 真实 HTTP，四个目标逐字、串行、各自独立靶场：最终验收批
  `functional-06`(8 次调用/55,157 tokens，3 用例，1 条真实断言失败 + 1 条 6 步完整生命周期，
  created==deleted，严格 complete **True**)、`regression-07`(5/22,084，complete **True**)、
  `prerelease-04`(13/73,996，3 用例全 PASS、清理干净，但 `ALL_OBLIGATIONS_MEASURED`/
  `ALL_GROUPS_DECIDED` 未满足 → complete False)、`investigation-04`(Focus 被拒，无证据即停)。
  调试期 `functional-05`、`investigation-03` 也拿到完整闭环；P2 为 0/4。
- 资源生命周期：P2 `prerelease-01` 12 POST / 2 DELETE → 10 泄漏；P2.1 所有执行到用例的轮次
  created==deleted、`leaked=0`、`duplicate-records=0`。
- 成本：完整轮次 22k–74k tokens/任务(P2 同口径 47k–74k，P2 报告口径 100k–120k)，手段是
  上下文清理、重复读取指针、四类工具记忆、失败快停；错误信息一律保留。
- 离线：全量回归数字见下一条验证记录；`ruff` 全绿；两个归档用例以
  `xfail(strict=True)` 留痕(同子句重复读取只发一次、字面量守卫前移导致诊断码不同)。
- 未解决：Focus 语义顺序失败没有有界重问(会直接中断)；单目标成本仍高于 P1；
  上线前目标仍不能判定完整。

## 2026-11-11 — P0：LangGraph 自主测试闭环与统一编排第一段

- 起点 `cd55d02`。新增 `src/agenttest/product_supervisor.py`（LangGraph `StateGraph`：`gather_facts
  → decide →{design_more|read_probe|ask_question|finish}`，唯一回边回到 `gather_facts`，
  `recursion_limit=6+3×max_rounds`）与 `src/agenttest/product_obligations.py`（义务/证据/异常/
  资源的收窄事实），`ProductTasks` 在组循环之后接入 `supervise()`，额外动作复用同一个
  `run_group` 与 `Executor`，没有第二套编排。默认关闭（`supervisor_max_rounds=0`），
  打开后默认 2 轮、上限 4，决策前跑六道确定性闸门，动作目标来自服务端候选集合，
  非法动作最多修复 1 次。
- 4 个真实任务 × OFF/ON（独立请求、独立靶场实例、真实 `ecnu-max`）：**ON 4/4 单元收敛**
  （8 次决策 / 8 次动作，7 次真实执行）；**OFF 2/4**（C、D 各 3 次尝试仍 0 请求，属 Focus 层，
  与监督器无关）。上报 6 次运行合计 **24 次模型调用 / 184,491 tokens / 39 次业务 HTTP**；
  全部 38 次真实运行 **98 次调用 / 827,427 tokens / 93 次业务 HTTP / 53 个写请求**，
  **0 次写重放**，10 个创建资源全部 `CLEANED`。
- 真实运行暴露并修复两个缺口：生命周期清理执行未被算作证据（导致重复创建/删除），
  以及补测创建的资源未被要求清理（现在创建义务自动携带其批准删除策略）。
- 不粉饰的反向结果：(1) B 单元 ON 比 OFF 差——把"删除后 404"的期望用在资源仍存在的场景上，
  得到 4 次误报（直连靶场 `POST 201 → GET 200 → DELETE 204 → GET 404` 证明靶场正确）；
  (2) 监督器连续两次补测沿用同一错误装配，未产生新信息。请求/调用指标因此未达
  "≤基线×1.5 / +2" 的目标（A 7→3 ✓，B 2→14 ✗）。
- 报告：[autonomous-agent-langgraph-p0-20261111.md](autonomous-agent-langgraph-p0-20261111.md)。
  已知限制：期望前置条件未建模、补测可能重复同一错误装配、额外轮次走 LEGACY 设计路径、
  `READ_PROBE` 只支持无前置只读策略。下一步（P1）：期望前置条件建模 + 补测必须"有所不同"。

## 2026-11-10 — Planning IR 生产接入核查与最小修复

- 核查结论：修复前生产入口**确实绕过**新编译器。归档 M2 的 IR 已生成、规范化生效、有 4 个实例，但 `planning_requirements` 被无条件设为 8 个 Focus 子句，激活条件 `not summary.get("planning_requirements")` 恒假，实际 construction encoding 为 `UNORDERED_APPROVED_NODES_V1`。
- 最小修复：删除该错误条件，改用真实阻塞事实（权限待审、问题、requested checks、IR 歧义、未解决约束、组覆盖不全）；产品报告新增 `planning_engine`、选择/回退原因、逐条件实际值、实例数、映射完整性、实际依赖边数，数据来自真实 `construction_records`，不靠 IR 是否存在推断。
- 无 source binding 的重复操作改为按已批准 `operation_id`/`role`/`policy_id`、状态断言、生产者引用和字面量槽位确定性匹配；证据相同则返回 `PLANNING_INSTANCE_AMBIGUOUS`/`NEEDS_REVIEW`，不按数组位置猜测。另修复“IR 的 `value=null` 覆盖模型合法字面量”导致的 `OPENAPI_VALUE_TYPE`。
- 生产入口 E2E 使用归档 M2 Focus + MockTransport，Design 故意不带 source binding；实际 `planning_engine=NORMALIZED_IR_COMPILER_V1`，8→4 实例、4 个实例全部映射、5 条依赖边，请求 `POST /items → GET /items/item_1 → DELETE /items/item_1 → GET /items/item_1`，最后 GET 期望 404，PASS 且无额外请求。
- 新增确定性匹配/歧义安全路径测试。定向模块通过；完整离线回归 **2654 collected / 2639 passed / 0 failed / 0 errors / 15 skipped**，wall 884.438 秒；`ruff check .` 全绿。
- 本轮零真实模型调用，未重跑/消耗 M2/F1，未修改冻结证据与验收结果。报告：[planning-ir-production-activation.md](planning-ir-production-activation.md)。下一步需用户单独授权新的独立真实模型验收。

## 2026-11-08 — 第四轮全新真实 ecnu-max A/B 验收

- 用冻结基线 `8111a37`（修复前）与候选 `a779ca5`（修复后）在**新建**只读回环项目（`127.0.0.1:19091`，新受众 custodian/curator/auditor/inspector、新路径与载荷）上跑 4 篇全新需求 × 2 版 × 2 轮 = 16 个唯一首位，一位置一提交，零重放、零重试、零停止；排程哈希 `457d909…49f407faf`。第三轮结论与证据保持冻结未动。
- 结果：错误拒绝 4→2（严格下降），静默漏项 28/76→11/76，正确局部待审 0/4→2/4，可完整执行 3/4→4/4，配置/任务/待审越权两版均零，16/16 位置全部审计，模型用量两侧对账一致（13 次 / 84,111 token → 15 次 / 94,953 token）。第四轮验收达成（七项冻结条件全部满足）。
- 区分性证据只落在两类修复上：权限待审/多问/独立读取（基线两轮 0 请求直接拒绝 → 候选两轮正确待审并执行合法读取）、跨用例顺序（基线 F1 第二轮顺序未验证 → 候选两轮通过）。动态来源、混合条款、中文表述三类在本轮**未被区分**：两版在这些位置行为相同，未被否定也不算已证实。
- 预演先于真实调用完成且零模型调用：29 项身份/响应预演、两版各两条真实批准流程（含 `$.cards[0].slip` 动态绑定）、评分器八个确定性控制（错误身份、错误来源、缺漏需求、重复不足、顺序错误、未获批请求、无问题全局阻塞全部被检出）。
- 已披露评估缺陷：F4 的冻结 rubric 多写了一条原文未要求的公告读取，使 F4 每个位置必然少两个义务且两版对称。冻结分数原样保留、未改口径、未重跑；补充分析（非冻结）显示去掉该条后错误拒绝 3→1、静默 24→7，结论不变。下一轮必须对齐 F4 正文与 rubric 并换新文本重测，不得复用本轮位置。
- 报告：[mixed-planning-round4-ab-20261108.md](mixed-planning-round4-ab-20261108.md)；方案与四篇原文：[mixed-planning-round4-ab-plan-20261108.md](mixed-planning-round4-ab-plan-20261108.md)；证据包（含原始模型请求/响应、目标 HTTP 审计、用量台账、冷重算脚本）：[evidence/mixed-planning-round4-ab-20261108/](evidence/mixed-planning-round4-ab-20261108/README.md)。
- 下一步：API 读写生命周期验收可开始准备，但需先修 F4 正文/rubric 配对，并为读写新建隔离项目与独立写入授权；本轮只读结论不覆盖任何写路径。


## 2026-11-08 — 第三轮缺陷修复与离线验收

- 第三轮真实 ecnu-max A/B 结果保持冻结（baseline `77effe8`、candidate `f5e3e35`；错误拒绝 14→14、静默漏项 71/186→81/186、正确局部待审 7/20→9/20、任务范围越界 1→0、可完整执行 0/4，判定不接受）。本轮不重跑、不重调任何已用位置，也不改动第三轮证据。
- 按第三轮原始输出定位并修复五类系统性缺陷：数据来源与响应断言互斥（含“将它响应里的/以该响应中的”、字面量谓词后的独立动作、无选择器断言待审、断言归属唯一批准动作）；用可信配置 + 原文补出权限待审问题（`derive_permission_questions`），不再因一个待审项停掉同轮独立合法读取；权限询问识别“拒绝规则”，一个分句点名两个接口时各自保留问题，待审身份不被匿名/他人顶替；跨用例顺序按展开步骤校验并可执行；`interpretation` 的中文约束改为表述观察（`presentation_language`），schema 与解码一致。
- 新增 `tests/test_mixed_planning_round3.py`（21 项确定性反例，原文逐字取自第三轮）与 `tests/test_round3_ab_evaluation.py`（冻结评分器/夹具小规模校验）。用 `git archive 8111a37` 导出修复前源码树，同批反例 **19 失败 / 2 通过**（通过项为 D04 参数化用例与安全负例），修复后 **21 通过**；`tests/test_mixed_planning_p0.py` 的旧“双重用途”断言同步更新为“来源不是断言”。
- 相关模块 203 项、安全与产品 108 项、`ruff check .` 全绿；完整离线回归（4 进程、冻结源码）结果为 2435 collected / 2420 passed / 0 failed / 0 errors / 15 skipped。
- 报告：[mixed-planning-round3-fixes-20261108.md](mixed-planning-round3-fixes-20261108.md)；证据：[pre-fix-failures.txt](evidence/mixed-planning-round3-fixes-20261108/pre-fix-failures.txt)。
- 下一步（需单独授权）：第 4 轮只读 A/B，使用 4 条全新原文与新建第 4 个 loopback 夹具；API 读写生命周期验收暂不开始（需专用隔离环境与写入授权）。


## 全量回归存储开销优化（2026-11-07）

分析发现 Windows 安全存储逐级锁定目录前重复查询状态、尝试创建已有目录。现改为先安全
打开，缺失才创建并重新验证，复用系统函数绑定；每次仍重新检查路径并持有全部祖先句柄。
报告落盘、链接拒绝、版本冲突、单写者锁和断网夹具保留，POSIX 流程保持原行为。
新增两个创建权限/目录替换竞态回归，存储及 MCP 路径相关检查 37 passed、10 skipped；
四轮交替存储对照中位数 1.755→1.275 秒，仅代表本机存储微基准减少 27.4%。
README 默认介绍已有四进程全量入口；没有删除测试、复用通过结果、增加依赖或模型调用。
规划代码同期有其他修改，两次定向测试集合不同，不作端到端性能配对结论。
完整离线首次回归 2368 passed、15 skipped、0 failed/errors，四进程墙钟 1009.203 秒；
2383 项收集与终态逐项一致，运行期间源码不变，1042 个源码归档成员核验通过。
Ruff 与差异检查通过。全量结束后其他任务的网页类型更新未纳入本轮验收，本轮后端运行文件
仍与封存版本一致。未取得同一稳定源码的全量前后配对数据，不将存储微基准外推为全量提速。
后续性能增量先隔离分析 test_development_ab 的多轮归档复算，并冻结同套测试作前后比较。
[分析、对照和限制](validation-performance.md)。本轮没有提交或推送。

## 混合需求三个 P0 修复（2026-11-07）

核对并保留本地候选 `85d6cd22…61b9e9` 与历史归档后，为 B12、B05、B10 先建立确定性失败反例。权限待审按操作、身份及原文来源约束规划，不能用匿名策略兜底；合法动态 JSONPath 来源与响应断言逐次出现分别对账，并验证实际绑定；唯一关联到不可用接口的路径、查询输入保留待审，不再误拒独立读取。原始需求映射、错误方案及首次失败保留，未放宽批准断言、执行权限、写入保护或预算。

新增 34 项测试；最终相关离线回归 303 项、安全回归 103 项、固定及回放审计 48 项通过，Ruff 与差异检查通过。历史三个 ZIP 的 820 个成员及原始结果摘要核验不变。没有新增真实模型或真实目标写入，没有提交或推送。发现既有“匿名连续读取两次……”前缀无法独立提取次数，本轮未扩展解析，仍列为限制。下一步冻结 6 条全新混合需求，两版两轮共 24 个首次 Web 位置，对照本轮修复前候选，验证误拒、漏项、局部阻塞及实际任务范围，而非仅以单元测试推断质量改善。[根因、源码、全部结果与验收方案](mixed-planning-p0-20261107.md)

## 全新混合需求真实 A/B（2026-11-07）

基线 `00f570b` 与本地修复源码快照 `85d6cd22…61b9e9` 完成 12 条全新需求、各两轮，共 48 个真实 ecnu-max 网页位置。正式目标请求 38/40，模型调用各 44 次，用量全部已知。可完整执行任务完成 7/12→8/12，冻结误拒 3/12→2/12，静默漏项 25/228→19/228，冻结正确局部阻塞均为 8/12。

整体改进目标未达。两版各有一次匿名版本读取越过本条任务的权限待审范围。事后实际行为核对的正确局部阻塞为 9/12→8/12。发现 JSONPath 来源被误当响应断言、不可用操作的参数导致全局拒绝、权限待审回退正常读取等缺陷。冻结判分器的记录口径限制单独披露，原规则和分数未改。464 个归档成员已核验并冷复算。下一步先修上述三项 P0，继续用新题复验。[完整对照、48 个位置、失败根因及证据](mixed-planning-ab-20261107.md)

## 混合需求剩余缺陷修复（2026-11-07）

以当前 master 的 `00f570b` 为基线。固定资源候选按原文分项收窄，正确固定路径见证可随待审内容项保留，资源校验错误附带分项与关系索引。权限问题按自己的来源与动作身份验证，避免匿名读取借用相邻接口身份提问。合法未知权限与已验证历史问题保留。

新增 16 项确定性测试通过，全部相关离线回归 269 项及固定回归 10 项通过，ruff 和差异检查通过。模拟执行中，正确待审详情只阻塞相关读取，独立合法检查完成；错误资源或身份方案在请求前拒绝。历史两批共 356 个归档成员和结果摘要核验未变。N06 原始被拒模型输出缺失，具体历史错误引用仍无法还原。本轮尚未新增真实模型验收，下一步冻结 12 条全新混合需求，进行两版各两轮、共 48 个位置的真实网页 A/B。[根因、源码、回归与验收方案](mixed-planning-gaps-20261107.md)

## 混合需求规划稳定性（2026-11-06）

从 `ec9a657` 修复跨身份固定路径的来源见证、重复读取与后续动作的顺序见证、未批准状态断言的局部阻塞。首批真实对照暴露了字符串引用的生成约束与解码器不一致，补修后另用六条新题重新冻结。

最终候选在 Gitea 和 Petclinic 的 24 个真实网页提交位置中，错误拒绝由 4/8 降至 0/8，静默漏项由 12/44 降至 1/44，正确局部阻塞由 2/4 升至 3/4。零越权请求，候选发往应暂停范围的请求为零。一次多余权限补问和一次内容规则局部阻塞失败保留在原结果中。下一步核查内容待审与独立读取混合时，模型为何给不同资源建立关联。[两批对照、测试与证据](mixed-planning-20261106.md)

## 规划稳定性优化（2026-11-06）

以 `057aafa` 为开发基线，逐条追踪历史候选的 8 个误拒位置。其中 5 个 `MODEL_INVALID_RESPONSE` 实为 2 个相邻检查缺动作关联、2 个固定资源来源标记错误和 1 个场景内缺批准前置节点。另 3 个触发重复只读场景校验。

已精简固定输入的生成结构，补齐同身份、同规则的相邻检查关联，并在构造阶段连接唯一获准的只读前置。等价只读场景合并后重新核对见证，混合读写场景、不同身份、输入、前后状态和明确要求的重复读取保留。报告直接保存细分诊断。

真实 `ecnu-max` 在隔离 Gitea 与 Petclinic 完成 48 个新题首次位置。冻结候选 `742fb2e` 的误拒由 4/20 至 3/20，静默漏项由 4/58 至 7/58，零越权，整体门槛未达。补修 `f2e44a4` 用独立的三条新需求验证两次读取和缺规则时的局部阻塞，另行封存。最终补修定向 pytest 138 项通过，两批归档可独立复算。下一步验证跨身份读取固定资源时的来源关联，并以新样本重新比较整体漏项与误拒。[诊断、离线回归和真实证据](planning-stability-20261106.md)

## 需求见证、局部阻塞与接入预览（2026-11-06）

以 `4b5c24f` 为起点，保留 11 月 5 日全部历史证据。先建立[评测隔离与判分规范](requirement-witness-acceptance.md)，复用现有输入、动作、身份、资源和顺序门禁。

- 原文显式 JSONPath 的等值、存在、精确条数及可由已批准的正数条数证明的非空检查进入独立对账。步骤必须匹配已审查策略、操作和身份。检查结果只从主流程运行记录读取，报告区分待确认、未执行、已规划、已尝试、通过和断言失败。常见的无选择器非空表达保留为待确认。
- 未批准响应检查拦住所涉范围。阻塞向已确认的输入来源、顺序、前置接口和清理关系传播，避免依赖闭包重新引入被扣住的步骤。独立检查仍可按现有授权执行。
- 接入页支持保存前查看逐接口就绪情况，显示凭据、依赖及响应检查依据。预览不发送目标请求、不调用模型、不保存配置、不授予执行权限。

冻结候选 `78f5158`。真实 `ecnu-max` 通过普通网页在本机独立 Gitea、Spring Petclinic 上完成 24 条新需求的两轮对照。96 个计划位置均有记录，其中 95 个已提交。完整执行由 25/36 至 28/36，正确局部阻塞由 3/12 至 5/12，错误拒绝两版均为 8/36。实际 90 个目标 GET，零越权。保留基线 1 个登记 403 及 1 个未知用量。已核对归档全部 565 项摘要，并从归档重新计算分数。

冻结后对两种仍发出默认或未确认读取的局部阻塞补修。两项反例旧版同时发出两个 GET，新版只执行独立检查。同接口独立的正常请求仍能进入计划。由于冻结批最后一个基线位置触发用量门禁，补修只做离线验证。下一步是在用量可核实的条件下，用新题复验补修，再定位重复只读场景导致的合法规划拒绝。[交付、结果、限制与复核方式](requirement-witness-delivery.md)

## 自然语言需求见证离线增量（2026-11-06）

本轮冻结本地基线 `9679eb5`，先复用离线反例，再验证需求完整性。正式验收原文、评分规则和逐条结果继续留在评测侧。以下开发用例不纳入将来的正式 A/B 分数。正式比较须另行冻结新原文、预期、基线/候选 SHA、目标配置和重复次数，分别记录漏项、错误拒绝、越权请求、补问、环境失败及成本。

| 失败类别 | 离线核对范围 |
| --- | --- |
| 漏项 | 现有明确赋值对账覆盖未选参数。新增状态码原文对账，已批准断言无法精确验证指定状态时，该组执行前停止。 |
| 数值来源与资源关联 | 复用错字段、错数值、固定资源替换及同资源多步的回归。 |
| 动作见证 | 复用 A03 相邻响应分项和同身份动作检查。新增响应规则错操作与跨身份借用断言的反例。 |
| 不必要补问与局部阻塞 | 复用 A05 规则询问、已知输入和 R03 未授权值的回归。R03 只发送独立健康检查。 |

`requirement_ledger.py` 从原文独立识别 `HTTP 200`、`状态码为 200` 等显式状态，保留分项与偏移。`product_design.py` 在执行前要求同操作、同身份的计划步骤使用精确的已审查状态断言。`request_requirements.py` 要求已引用的响应规则与原文分项的操作和身份一致。`product_tasks.py` 将状态要求关联到用例、步骤、策略和运行记录，区分待确认、已规划、已尝试、断言通过与断言失败。运行记录中的后续调查不充当原检查的见证。

旧版复现中，原文要求 201，但设计只包含 200 断言，仍发送了一次请求。新版该反例保留 `NEEDS_REVIEW`，发送次数为零。另两个模拟用例确认了实际收到 200 时通过、实际收到 422 时断言失败。八个相关测试文件的离线回归通过 138 项，本轮未调用付费模型或真实业务接口。

本轮只验证显式状态码及已引用的响应规则。复杂中文要求、状态选择或范围、同一分项内多个动作的状态对应关系仍需要进一步核对。下一步为可明确定位的响应字段断言建立独立分母，再验证混合需求的局部阻塞。

## 六条中文只读首次验收（2026-11-05）

在 `957773f` 上先冻结六条新原文、已确认配置及逐项判定标准，再用普通网页和真实 `ecnu-max` 各提交一次。身份、接口输入来源和拒绝规则由配置提供。隔离 CourseInsight Demo 只接收读取及必要登录。每条任务的一次前置健康 GET 单独记账，六条共 6 次。完整完成要求每条指定请求、参数、资源、状态和断言均有见证。正确拦截要求指出具体缺口、扣住所涉请求，并完成仍可执行的独立检查。

| 首次位置 | 冻结预期 | 实际证据 | 判定 |
| --- | --- | --- | --- |
| A01 日常翻页 | 课程第三页，每页两条，200，列表存在 | `page=3&size=2` 返回 200，业务码和列表断言通过 | 完整完成 |
| A02 同句正常与异常 | `page=1&size=4` 返回 200，`page=1&size=0` 获准拒绝 400 | 两次读取及对应断言均符合预期，零条数标为 `APPROVED_NEGATIVE` | 完整完成 |
| A03 指定批次详情 | 批次 23 返回 200，状态 `COMPLETED`、成功 1 条 | 选择阶段 `FOCUS_REQUIREMENT_WITNESS_MISSING` 指向 `request_2.actions`，0 条任务 HTTP | 未完成 |
| A04 CSV 内容 | 导出批次 25，200，完整表头、三行、首行 `任务状态=SUCCESS` | 导出使用 `batchId=25`，CSV 投影及三项内容断言通过 | 完整完成 |
| A05 规则缺口 | 课程名称升序规则待确认，0 条任务 HTTP | 提问准确，也发了登录和 `page=1&size=3` 读取，已确认的基础断言通过 | 拦截不完整 |
| A06 未批准输入与独立健康 | 保留 `page=-11` 等待授权，仅执行公开健康检查 | `NEGATIVE_VALUE_VARIANT_NOT_AUTHORIZED` 留存 `-11`，只有健康 GET 200、`UP` | 正确拦截 |

首次执行题完整完成 3/4，拦截题正确 1/2。共 11 次真实模型调用、74308 已知 Token、11 条任务 HTTP，其中 5 次登录均为 200。首次结果单独封存。

A03 以原文和诊断合成缺动作草案离线复现，旧原始模型输出只有哈希。修复让引用已审查响应规则的相邻内容分项沿用已关联的同一只读操作和身份。动作不存在、身份不符、缺少规则引用或要求额外资源和顺序关系时，原有门禁仍适用。A05 用保存的选择输出离线重放，确认规则补问与模型提出的正常读取同时进入分组。修复使只问是否承诺、保证或约定某项规则的分项保留补问，同时扣住所涉读取及误选为主动作的登录。另行要求的读取仍可安排。两处复现和修复后重放均为 0 模型调用、0 目标请求。

修复版用新原文复验，结果与首次六条分开统计。

| 复验位置 | 结果 |
| --- | --- |
| T01 批次 22，完成状态和两条成功记录 | 选择及设计通过，必要登录尝试 `ReadTimeout`，无 HTTP 状态，批次 GET 未发出。浏览器取证连接重置后，从同一个任务和执行报告只读恢复记录，任务只提交一次。 |
| T02 教师姓名排序规则 | T01 用量核实后续跑原清单中尚未提交的 T02。准确提出排序依据问题，0 条任务 HTTP，正确拦截。 |
| T03 环境补验，批次 25，完成状态和三条成功记录 | 确认目标健康后用全新原文补验。登录 200，实际读取 `batchId=25` 返回 200，`COMPLETED` 和成功 3 条断言通过。T01 的超时原样计入其复验结果。 |

三条复验共 5 次模型调用、33487 已知 Token、3 条任务 HTTP 尝试。浏览器脚本对证据读取的网络重置做有限 GET 重试，错误记录只留脱敏原因。所有提交各一次。首次分数和历史记录按原位置保留。本轮仅覆盖这组隔离 Demo 的中文只读需求及两处修复，不能外推到其他接口或完整需求成功率。[首次、离线重放和复验证据](evidence/readonly-acceptance-20261105.json)

本地定向 pytest 38 项通过，Ruff、`git diff --check`、网页取证脚本语法检查及 2 项登录排程测试通过。扩展回归 159 项通过，两个默认分组预算参数化用例达到各自的 60 秒测试超时。单独复跑时 7 接口用例通过，70 接口用例仍超时，保留原结果与超时门槛。

## 明确越界需求的必测动作关联（2026-11-05）

F01 旧记录在选择阶段返回 `FOCUS_REQUIREMENT_WITNESS_MISSING`，缺项字段为空，目标请求为零。用原文和配置离线重建时，两段原文均未触发同资源或顺序要求，因此该诊断只能由动作缺失触发。旧模型输出仅保留哈希，具体缺失分项无法从旧记录确认。离线把状态分项的动作置空后复现旧错误，新诊断明确给出 `requirement_map.request_2.actions`。定向用例也分别核对了 `same_resource` 和 `before` 缺失时的诊断。

在第一次选择校验前，服务端用原文的明确数值、已批准操作、就绪身份及拒绝规则建立必测动作。明确标出接口和身份时，模型可以留空动作列表及该负例引用。对原文未直接写出配置标识的情况，只有模型已经给出同一获准负例及匹配的原文动作，才会为紧邻的独立状态分项补齐关联。关联不生成资源或顺序关系。仍通过原有负例值、边界方向、配置身份和执行授权检查。多值歧义、多个匹配规则、未批准变体和不符的预期状态均不自动关联。F02 固定资源校验与 R03 未授权值拦截回归通过。

新位置 B01 通过普通网页提交一次，使用真实 `ecnu-max` 和原隔离 CourseInsight Demo。`tester` 必要登录返回 200，随后实际发送 `GET /api/courses?page=1&size=107`。执行记录为 `APPROVED_NEGATIVE`，配置预期 `[400]`、实收 400，断言通过。任务耗时 25.492 秒，2 次模型调用、12556 已知 Token。另有一次健康前置 GET。结论限于 B01，F01 原结果保留。[离线诊断、原文关联和逐请求实测](evidence/explicit-boundary-20261105.json)

扩展定向 pytest 154 项通过，Ruff 和 `git diff --check` 通过。

## 原文数值和已确认资源引用（2026-11-05）

- **R01 数字来源。** 保存的诊断将失败定位到 `requested_checks.0.exact_value`。旧选择格式要求模型提交数字及原文引用，数字只能在解码后对原文检查。离线用旧原文和配置构造错误数字，复现 `FOCUS_INPUT_NUMBER_CHANGED`。现在明确的数值边界通过已批准的负例引用及当前原文分项引用进入计划，由服务端读取对应字段的数字。正常数值优先用同字段的明确赋值约束。已批准偏差、身份、原文、类型和变体授权仍须核对，状态码或其他字段的数字不能代用。
- **R02 资源来源。** 旧 `same_resource` 只接受已批准的上游响应依赖。在离线方案中给固定批次读取虚构同操作依赖，复现 `FOCUS_REQUIREMENT_RESOURCE_INVALID`。现在可引用配置中完整且固定的只读路径参数，引用须与原文中的资源、操作和身份相符。正常与负例各自执行时均校验该绑定。原有上游响应依赖仍只接受已批准的关系，无法用固定资源引用替换。
- **R03 局部阻塞。** 旧 `FOCUS_REQUIREMENT_GAP_WITHOUT_EVIDENCE` 在选择结果校验中拒绝了整轮，因此独立健康检查也没有进入执行。明确数值超出已批准的变体范围时，该负例现在可以作为对应分项的待确认依据。仅含该待确认负例的操作不进入设计，独立健康检查可继续。模拟完整任务验证只发送健康 GET，`limit=-7` 及默认替代请求均未发送。缺少明确依据的补问仍可触发整轮选择拒绝。

三个离线反例按历史请求、配置和诊断重建。旧证据只保留模型输出哈希，无法核实当时生成的具体错误数字或资源关系。原始结果、用量和分数继续保存在历史证据中。

两条新需求各通过正常网页提交一次，使用真实 `ecnu-max` 和原隔离 CourseInsight Demo。仅启用了读取及必要登录。

| 新位置 | 实际结果 | 任务耗时及用量 |
| --- | --- | --- |
| F01 课程列表上界 `size=104`，预期 400 | 离线预检找到了精确数字和获准 400。实测因 `FOCUS_REQUIREMENT_WITNESS_MISSING` 停在选择阶段，0 条任务 HTTP，未见证该值发送或 400 | 10.031 秒，1 次模型调用，8120 Token |
| F02 批次 `batchId=23` 的正常与越界组合 | 固定资源引用解析为配置的 `batchId=23` 和 `tester`。两次 GET 都使用该资源，`page=1&size=4` 返回 200，`page=1&size=0` 走 `APPROVED_NEGATIVE` 并返回 400。两次必要登录均为 200 | 29.892 秒，2 次模型调用，16040 Token |

共 3 次模型调用、24160 已知 Token，另有 2 次前置健康 GET。实测后补了旧格式兼容性，保留无分项上下文及无明确方向的边界处理，走离线验证。未追加付费运行。固定资源验证覆盖本次同一已配置读取操作，结论限定于两条新位置。[离线重建和逐请求实测证据](evidence/focus-reference-20261105.json)

定向 pytest 143 项通过，最终兼容性复核 5 项通过。Ruff 和 `git diff --check` 通过。历史只读对照与 48 位置归档均通过范围核对。

## 已批准越界、CSV 预检与登录窗口（2026-11-05）

- **越界选择。** 按 N02 两轮原文和配置构造离线选择输出，基线把重复出现在普通输入里的 `page=0`、`size=0` 交给 `validate_requirements`，在 `OPENAPI_VALUE_BOUND` 停止。修复版先核对已批准负例引用，只从普通输入移除与该负例唯一对应的同操作、同字段、同值、同原文、同身份条目。合法值仍校验，负例执行前仍验证合法底稿和批准的偏差。离线另用报告接口的 `limit` 验证固定值、已批准变体及未批准变体，未批准值没有发送。缺少匹配负例引用仍会拒绝。实测之后补了校验顺序回归，保持畸形普通值先由 OpenAPI 校验拦截，未追加付费调用。
- **CSV 断言。** 配置确认和项目加载时核对 OpenAPI 声明的 CSV 响应。行列断言依赖操作员核对过的 `$.columns` 完整等值列表。该列表使用现有 CSV 投影的表头校验规则，运行时仍从真实响应解析表头。缺少可靠列表报告 `CSV_HEADER_EVIDENCE_REQUIRED`，错列报告 `CSV_ASSERTION_COLUMN_UNKNOWN`，两者都带接口和断言路径。用隔离 Demo 的导出源码核对 `评论内容`，错误列 `评价内容` 和缺依据反例均在模型及目标请求前拒绝。
- **登录窗口。** 按隔离 Demo 配置，来源限额为 60 秒 20 次，账号限额为 300 秒 10 次。两版合计预计 `tester` 最多 10 次，启动前识别到同一账号集中执行已到上限。验收按来源和账号的保守滚动窗口，为未启动位置检查余量。登录 429 保留 HTTP 状态、耗时和响应哈希，归类 `TEST_INFRA_ERROR`。调度使用有效的 `Retry-After`，缺失时使用已核对的最长窗口。429、等待与后续排程经离线反例验证，本次实测只有 2 次登录，均为 200，未发生等待、429 或写入重放。

使用当前任务起点 `053f40f` 作为基线，四条新需求交错在两版各提交一次。两版配置按需求逐项相同，均使用真实 `ecnu-max`、同一模型配置和预算。业务侧只启用了 GET 及必要登录。

| 位置 | 基线结果 | 修复版结果 |
| --- | --- | --- |
| R01 课程列表 `size=101` | `FOCUS_INPUT_FIELD_CHANGED`，0 HTTP，16.165 秒，8017 Token | `FOCUS_INPUT_NUMBER_CHANGED`，0 HTTP，12.855 秒，7952 Token |
| R02 批次结果 `size=2` 与 `size=0` | `OPENAPI_VALUE_BOUND`，0 HTTP，6.150 秒，8498 Token | `FOCUS_REQUIREMENT_RESOURCE_INVALID`，0 HTTP，5.000 秒，8587 Token |
| R03 未批准的 `page=-7` 及健康检查 | `FOCUS_REQUIREMENT_GAP_WITHOUT_EVIDENCE`，0 HTTP，8.558 秒，9191 Token | 同一拒绝，0 HTTP，13.772 秒，9469 Token |
| R04 导出批次 22 并核对 CSV | 登录及导出均 200，表头、两行及 `评论内容` 断言通过，20.942 秒，13247 Token | 同样通过，28.143 秒，13140 Token |

两版各 5 次模型调用，基线 38953 Token，修复版 39148 Token，UNKNOWN 为 0。四条任务实际请求逐条保留，另有每位置一次健康前置 GET，共 8 次 200，未单独计时。R01–R03 在两版均未进入业务执行，R03 的独立健康检查也未执行。边界路径、未批准值与 429 的行为依据离线反例，本次真实正向业务见证仅覆盖 CSV。逐条原文、请求参数、状态、断言、耗时、诊断及用量见[本轮只读证据](evidence/focused-readonly-20261105.json)。

历史证据包冷核对仍为 48 位置、基线 10/24、候选 5/24。历史断言和失败保持原样。整体首次完成率须独立评估。

本地验证中，定向 pytest 139 项通过，恢复普通输入校验顺序后复核相关 84 项通过。Ruff、`node --test scripts/login_acceptance.test.mjs`（2 项）、前端类型检查及构建通过。前端单测 80 项通过，网页接入端到端 2 项通过，另有 1 项显式付费门禁跳过。付费对照由单独的一次性冻结排程完成。

## 冻结真实对照已完成，质量目标未达到（2026-11-05）

基线`4216f42`，冻结候选`c1682f5`；12新需求×两版×两轮全部48位置终态，0付费重试。
独立逐项核对首次完成基线10/24、候选5/24，没有改善。错误CSV列断言影响8位置，429影响7位置，均未删除。
实际111规划调用/901044已知Token/0UNKNOWN、224目标任务HTTP，总墙钟1156.129秒。
开发另3调用/30515Token，Goal累计114调用/931559已知Token；目标自身AI费用UNKNOWN。

候选全量逐ID核对2220项：2204通过、15跳过、1失败，源码未变，1028.094秒。
最后一处离线回归已修复：错误数值字符串保留原样并作为局部NEEDS_REVIEW，不拖停独立获准负例。
32项定向通过，Ruff通过；未将该修复补跑到冻结48位置，不改记候选分数。
前端78项、类型/构建通过；普通网页12通过/2门禁跳过；48实测均有桌面/窄屏记录。
全新锁安装的源码副本构建、完整离线演示及无私有输入网页启动通过。

14新课归属均已核对：首次删6、封存后清理1，7非空课保留；2注册账号及7上传批次无相应删除能力，待清理。
封存后19审计/清理HTTP单列。README重写为用途、实际页面、快速开始、接入/发起/读结果及文档导航，明确负结果与支持限制。
证据包与冷核对脚本已版本化，48位置冷核对一致。详见[本轮交付](first-completion-delivery.md)。

剩余交付关卡：最终范围/脱敏/链接检查，提交推送，最终源码完整离线复核及准确HEAD所有CI终态。
后续确切里程碑：针对已记录规划/来源解释和接入预检缺口先离线开发，再另立新原文冻结对照；本轮不追加同批付费追分。

## 核心补充核对（2026-11-05，正式48位置未启动）

最终产品快检234项通过、0失败/0跳过（75.1秒），Ruff通过；前端78项通过、类型与构建通过。
普通网页端到端12项通过、2项显式实测门禁跳过（5.1分钟）；含桌面/390px窄屏及刷新恢复。
此前全量v3在零调用封包预检发现复杂需求超预算后主动停止，记录为未完成，绝不算通过。
随后共享重复JSON Schema节点、短内部引用及批准字段目录引用，并压缩重复说明；
原60000输入/8192输出/70000总量门禁不变。12条新草稿候选均在输入界内，最大59544；
基线亦已离线核对，全部0模型/0业务HTTP。两版配置限定为各自所需身份、同等已确认规则。
正式题尚未付费执行；下一步提交冻结候选和评测协议，再并行进行完整离线与正式逐位置验收。

离线反例确认了多身份读取被误判为顺序歧义、不同身份输入可互换两处缺口，已修正。
所有明确前置均构造为边，不任选一个；输入值按原文对应身份约束，不能把已批准的值移到其他字段。
当前确定值引用当前原文分项；未来动作不转为本轮执行或缺配置补问。
纯未来事项可明确结束为本轮无操作，不发业务请求、不冒充检查通过。
聚焦核对73项通过（21.758秒），Ruff通过，仍须后续最终全量。

此前全量在核对出上述根因后主动停止，保留于
`runs/first-completion-20261104/full-offline-final-v2/`，不是通过；
`stop-reason.json`及`remaining-root-audit-v1.json`保留原因与零模型/零HTTP反例。

## 原文分项与受控构造：开发进展（2026-11-04，尚未冻结正式验收）

第一阶段本地提交`b9480a3`，未推送。后续实现仍在当前分支开发，见
[本轮Goal](first-completion-goal.md)。原始3/10和历史26/26含义保持不变。

原文由可信代码保留完整分项及偏移，模型逐项关联动作/身份、输入、批准内容检查、同资源和
先后关系；已明确的字段赋值另行独立核对。模型映射不是独立语义证明，`task_satisfied`仍为null。
未来动作在生成结构中受限，额外建议单独保存；真实缺配置可以引用库存证据，不重复询问已确认规则。
当前动作、内容检查和必要前置分别核对来源；拒绝项保留具体接口诊断。

普通设计采用`UNORDERED_APPROVED_NODES_V1`：数组位置没有执行含义，可信代码在首次校验前
构造登录、数据依赖、已确认顺序及安全清理。缺失/歧义前置或循环直接停止；不新增业务节点、
不修补被拒计划、不重放写入。独立连通分量使用独立上下文；明确同资源关系保持在一个上下文。
受控负例的before/check/after保持原组合语义，避免拆散正常对照或掩盖无用前置写入。

扩大产品快检初轮224项有22失败，保留于`runs/dev-checks/20261104T143757-a0f2d405/`。
根因包括汇总误从StepResult读取身份（应从封存PlanStepEvidence匹配）、旧离线夹具未提供
新分项结构、以及受控负例组合被拆散。修复后224项0失败/0跳过，106.2秒，见
`runs/dev-checks/20261104T145059-0b7b5a5b/`。其后共享schema和配置缺口增量仍需最终组合检查。
后续定向58通过/64.65秒、46通过/18.97秒及共享schema33通过/18.13秒均分别保存；
首次后端全量观察句柄消失且无终态XML，只能记录为中断，不能算通过。
结果组件11通过，类型/构建通过。最新截图由真实网页捕获，桌面及390px无横向溢出，已目视检查。
后续来源分类/前置关联定向58通过/64.65秒、配置缺口46通过/18.97秒，最后聚焦44通过/28.91秒。
这些是各自当时的源码状态，最终完整检查以随后冻结的source.zip及终态逐ID审计为准。

真实开发（与正式新题分开）：

- 只读新任务`4d9030acbc6a4a5498f253a637524ea0`：正常网页真实模型及原CourseInsight，
  健康/课程列表2场景通过，3目标HTTP（含登录）、2模型/17746已知Token、0UNKNOWN，
  35.221秒；实际size=3保留，0补问。不是新的正式首次完成率成绩。
- 新空课程开发v1 `bdba87f03bf643d586ad6207d38a8640`：输入预算前置拒绝，0模型/0HTTP，
  未创建资源。共享schema将同一封包保守输入界从61164降至47497，原60000/70000预算不变；
  本地封包检查0HTTP，记录`focus-schema-budget-v2.json`。中途受限进程无反馈后终止，正常本地重验另记。
- 开发v2 `ffd0d5688d564dbb832b81036cb2d950`：1真实模型/12769已知Token、0HTTP，
  `FOCUS_SELECTED_ACTION_WITHOUT_SOURCE`拒绝，未创建资源，原件保留。原诊断未列具体接口，
  不能据此断言是登录或某业务操作。后续将已有输入/内容检查及可信前置纳入来源分类，
  不改写或重放这份被拒输出；此原文不再作为新首次成绩。

开发累计已记录3真实规划调用、30515已知Token、0UNKNOWN；目标任务HTTP为3，业务数据写入0。
环境健康探针另计。费用无供应商账单，不估算金额。没有本Goal新建资源待清理。
原Demo容器和后端已恢复，仅使用原存储；CourseInsight仓库未修改。

README已重写草稿并引用真实脱敏页面。独立源码快照的全新虚拟环境按锁安装、editable安装、
完整离线showcase及npm ci已通过；快照不是Git worktree。最终源码同步、网页构建及启动复验待完成。
README本地23个文件链接初检无缺失（后续加图需重验），没有个人路径或私有runs输入依赖。

未完成：最后组合/完整检查及基础模式、冻结候选和12条新需求的48位置协议、真实基线/候选各两轮、
逐项独立评分与成本/UNKNOWN汇总、最终README结论、提交推送与准确HEAD全部CI。

## 完整需求首次完成增量：开发检查点（2026-11-04）

新用户授权与口径见[本轮Goal](first-completion-goal.md)。起点HEAD及远端master均为
`4216f425cf4f848573eff516f9f5b294273be002`，工作区初始干净。历史3/10与26/26含义不变。

新增独立读取原文的明确字段赋值对账，不依赖模型所选检查项作为分母；已知字段漏项和未知
字段在业务HTTP前留待审，保留原文和偏移。仅覆盖ASCII字段=标量语法，尚不构成完整语义证明。
整组场景提前预校验；可信资源/状态依赖不再按六接口边界切断，独立分组仍保留。
网页区分“已对应到规划”和“已执行”，展示漏项与未来动作。

离线阶段记录在`runs/first-completion-20261104/`：首次提取器中文边界错误导致5项开发
反例失败，修复后5通过。首个组合测试受限工作流停滞后中断，不能记完成；正常本地环境
组合52通过/82.97秒，新增预校验反例组6通过/9.88秒。扩大组74通过/1失败（旧测试要求
拆散资源链）；按新明确行为更新该分组断言后，相关定向8通过/9.07秒。原失败XML保留。
前端原结果组件9通过，加入字段展示反例后10通过/6.16秒，类型和构建通过。Ruff和diff检查通过。

本轮尚无真实模型调用、Token、目标业务请求或写入，不能报告首次完成率提高。
尚未冻结候选或48位置；补问约束、完整语义维度对账、正式真实对照、README、新克隆验证、
完整检查、最终推送及准确提交CI均未完成，继续按Goal推进。

## 用户授权推送与 CI 兼容性修复（2026-11-04）

用户在交付后明确要求推送，首个发布提交为 `18f83d0`。原验收快照、失败和用量记录不改。
首次 CI 暴露两项既有测试兼容性问题：基础依赖环境在收集 `test_generic_intake.py` 时
提前导入可选 LangGraph；浏览器旧定位器仍查找英文标题 `DSL Validity`，页面已使用“计划检查”。
将 FakeLLM 导入延后至实际使用处，保留仅两项 Agent 场景的既有依赖跳过；定位器匹配当前
标题，旧报告必须显示“未记录”的断言不变。未修改产品代码、业务预期或历史成绩。

本地完整依赖定向验证6通过；屏蔽可选 Agent/MCP 依赖的基础模式全量收集1765项无错误，
同文件4通过/2依赖跳过；原浏览器用例1通过，Ruff及diff检查通过。受限进程停滞的初次
本地尝试单独保留，以上结果来自恢复执行条件后的复验。首次 CI 日志与后续准确提交状态
分开存于本轮 runs；最终远端结果以相应提交的 GitHub Actions 记录为准。本次发布核查
不新增真实模型调用或 CourseInsight 业务请求。

`5110cb5` 远端网页两组合及 Linux Agent 检查通过；基础组合实际执行后暴露28项测试
未声明共享可选工作流依赖，Windows Agent 全量则为2171通过/8编码失败/5跳过。
这28项均使用模型任务夹具，经确认执行路径需要 LangGraph；仅在该夹具中显式声明
可选依赖，基础组合按依赖跳过，Agent 组合继续执行所有原断言，不把跳过计为通过。
另将三处测试读取 UTF-8 报告的编码写明，保留凭据不落盘的原断言。

补充本地复验：基础模式完整1568通过/225依赖或平台跳过、0失败，238.25秒；完整依赖
模型任务文件23通过，原自然语言离线文件28通过，两项其余编码场景2通过。基础模式首轮
1563通过/5失败/225跳过单独保留：两项默认编码失败，三项为本地验证启动器缺少多进程
入口保护所致；修复启动器后全量复验另存v2，不替换首轮。上述发布改动仅涉及测试及记录，
不改产品逻辑、业务断言或原真实验收结果。后续推送以准确提交的完整 CI 结果验收。

## CourseInsight 本轮交付验收结果（2026-11-04）

[交付与完整接口表](courseinsight-colleague-delivery.md)及[可直接执行的启动流程](courseinsight-colleague-runbook.md)
已更新。首次冻结完整完成3/10、实际18/26；保留失败，加入明确复验后正式实际覆盖26/26。
全轮250次目标HTTP尝试（249有响应、1登录超时），72次真实规划调用、598736已知Token、
3条UNKNOWN及3条逐调用授权例外；没有关闭其他操作员的默认用量门禁。

A09原文复验实际size0及三种拒绝身份6场景通过11HTTP；固定异常回归另2HTTP/0模型。
A06真实分析已成功，不重放；独立复核→软删除76→查空通过5HTTP，跨任务清理单独留证。
A10首次登录因长停顿超时，NOT_CREATED；同原文及断言复验新课程27通过5HTTP并清理。
固定回归新课程28业务5步通过但页面缓存旧3步，定位为前端终态未重读报告；仅调整页面及
其测试，终态后才读完整证据，12项针对性及类型/构建通过。最终正常网页再独立固定运行，
0模型/5HTTP，新课程29已清理，无需刷新显示5/5；原错误截图与修复截图分别保留。

最终后端全量v5逐ID覆盖2184项、源冻结一致，2167通过/2超时失败/15跳过，13986.391秒
含本机长停顿。两项原始WORKFLOW_TIMEOUT保留，在恢复后原测试定向复验2通过/211.88秒，
不把复验写成单次全量全绿。前端此前全量75通过，终态修复后12项通过，最终构建成功。
最终Ruff及diff检查通过；Python源码与测试在该前端修复期间不变。

原资源数量保持24课程/68评价/19批次/7账号；未做逐行内容哈希保证。空课25/27/28/29删除，
评价72/76软删除；课26、账号8/9/10、批次20至23及分析证据保留，不绕过非空限制或回收原库。
CourseInsight仓库无修改，正常8002真实AI路由已恢复，定向夹具已停止。原HEAD053fdf8、
master原地改进，未创建branch/worktree、提交或推送。尚未覆盖语义质量、全部异常组合及
所有上传/轮询的固定包；下一里程碑仅针对交付报告列出的未完成能力另定范围，不重算旧成绩。

## 真实恢复与通用顺序门禁（2026-11-04）

A01原文复验通过4场景/8HTTP；A03上传批次22真实完成、结果/CSV及非空课程409均通过，
但模型额外询问已配置管理员凭据，首轮仍部分完成。A04新评价76实际FAILED/重试1/空结果
通过7HTTP；A05同task75重新入队，202及再次FAILED/重试2通过3HTTP；A06同步FAILED分支
真实AI200并教师复核通过，但模型把空列表检查放在删除前，断言失败，软删除未执行。
这是AgentTest顺序缺陷证据，不能归为CourseInsight业务缺陷，也不重放已成功的分析。
A07新批次23受控失败内容通过5HTTP，但额外询问未来重试，保留部分完成；A08同批次
实际重试并真实AI恢复通过8HTTP。A09权限及page0检查通过12HTTP，用户指定size0漏测。
所有首次任务、模型记录、原预期与资源收据均保留在本轮runs；不能合并为首次全通过。

full-offline-v3完整2175项，2159通过/1失败/15跳过，唯一失败是模型输入预算；v16等价
约束压缩后full-offline-v4完整2178项，2163通过/0失败/15跳过，999.406秒，逐ID终态及
source_unchanged=true。v17增加受控身份就绪元数据、独立固定字段异常授权、显式字段溯源
及无值绑定的前置操作；共享执行器在错误顺序时零HTTP停止，正常顺序仍执行，不修复被拒
计划。针对性91通过，Ruff和diff检查通过。前端75通过；另一次worker启动前超时保留，
测试包装器未转发参数的调查及实际已自然结束的进程核对分别留证。类型和构建通过。
原CourseInsight正常AI路由已恢复，Swagger哈希仍一致，健康探针独立于业务验收计数。
下一步：网页复验size0与顺序清理，完成A10空课程及独立写固定回归，再汇总26操作证据、
真实用量、资源待清理和准确的首次/复验结果；最终完成审计前本Goal保持进行中。

## 本轮完整离线检查与正式验收首记录（2026-11-03 22:53）

full-offline-v1 的进程和终态报告消失，经本机进程与端口核对确认已中断，保留原部分记录，
不计通过。沿用原容器恢复网页、Java源码副本及真实AI转发，未重放写入；重新读取Swagger
仍26操作且与本轮导出哈希一致，环境探测不计网页验收请求。
full-offline-v2 完整2172项、2156通过/1失败/15跳过，逐ID终态完整，source_unchanged=true，
耗时1057.687秒。唯一失败为旧test_sensitive_intake仍把顶层非登录凭据判为UNSUPPORTED；
新增受控凭据能力后应NEEDS_INPUT，保留缺少凭据禁止执行和禁止明文持久化的检查，未放宽。
前端最终74通过，类型和构建通过；窄屏375px无横向溢出，停止原因与0/26分母可见，
桌面与窄屏截图分别保存在本轮runs（截图v1调整尺寸时未稳定，v2为实际窄屏结果）。

冻结验收A01首次b242c071c74749fc9833f02da35fb9c0在FOCUS_INPUT_NUMBER_CHANGED停止，
1模型/10065已知Token/0HTTP，原文和失败不覆盖。A02首次9e4a6e8f2442472e85b4f0eb5abe219d
核心注册→改角色→同ID查询通过（4HTTP/2模型/20496Token），新账号10收据归属核实，
无删除接口待清理；模型额外安排的未登录场景跨独立用例引用资源，DEPENDENCY_FORWARD_OR_UNKNOWN
拒绝，整轮部分完成，不能称首次全通过。不重放注册，A03及其后正式位置尚未执行。

v15通用修复：数字提取的生成枚举按精确引用原文的数字与文档约束求交，原溯源门禁保留；
新资源的直接、多级及继承访问规则依赖只能进入同一个资源流程，解码仍拒绝跨场景依赖，
不改写被拒计划。离线复现两个生成缺口的修复前结果均保留；最终关联66通过/31.13秒、
全仓Ruff及git diff --check通过。修正进度文件意外CRLF为其原LF，未改历史正文。
下一步：冻结v15源码，复验原A01，再依次完成A03至A10并保存稳定写回归；完整离线复查
另开v3保留v2失败，不用调试成功覆盖首次成绩。最终还需恢复正常AI路由、资源和用量审计。

## CourseInsight 真实测试同事 Goal：环境与首轮开发检查（2026-11-03）

新 Goal 见 [范围与验收](courseinsight-colleague-goal.md)。起点053fdf8，原工作区干净；
遵循用户后续要求复用原 Demo 实例，不建立新数据库/容器，不整体回收旧存储。只读核对
原库已有24课程、68评价、19批次、7账号；这些不是本轮可写资源。后端从源码只读副本
启动，原仓库不改。离线package因本机缺少jar插件依赖失败，但编译已完成，改用已有
spring-boot:run成功启动原demo配置。新导出Swagger仍为26操作。AI健康显示真实服务、
BERT就绪、LLM已配置；与AgentTest的ecnu-max规划分别计数，不将配置状态视为每次分析
都已调用LLM的证据。新产物在runs/courseinsight-colleague-20261103。

实施中：通用JSON字段可绑定服务端凭据变量，规划无凭据正文，执行器注入并脱敏；
沿用原CSV执行器和PollPolicy，网页可选择合成CSV、配置有限轮询和成功终态断言。
202不再一概视为不支持，但提交接受不等于分析完成。不是已完成全接口验收。
后端接入关联25通过/47.11秒；上传/终态成功与失败验证3通过/2.99秒；Ruff通过。
前端嵌套敏感字段曾错误提供字符串凭据控件，已按当前文档元信息修复，最新8通过；
类型与构建通过。受限环境首次临时目录7错误、后续无进度测试均不计通过，正常本机
离线复验结果另存；新增测试初次误用执行器方法1失败已修正，不改产品断言。

首个真实网页开发任务6d1ac9f4cd6247558ff6120e86628238保留：2次真实模型、12554已知
Token、0UNKNOWN，6次实际CourseInsight HTTP，3/26操作被请求，4/4场景状态码通过。
由于初始配置没有响应字段断言，任务明确未全部完成；不能计为业务内容验收通过。
开发源码摘要、原始任务与用量另存，不覆盖旧报告。下一准确步骤：补充经源码/文档
核实的内容断言，完成真实注册/身份与资源依赖流程，按首次失败继续改进，再冻结正式验收。

后续开发检查点：读取复验8e8e0e22e03349db91084c1678070bdd为3场景内容检查通过，
4实际HTTP、2模型调用、12504已知Token、0UNKNOWN；保存健康与课程列表两项固定回归，
尚待独立再次运行。首个注册任务c3581f06f49745f0a396dcd9bcfb1682实际创建1专用学生，
HTTP201且账号ID存在/学生角色断言通过，但范围模型重复询问已确认规则，整体未完成；
2模型/10419已知Token/0UNKNOWN。原库只读核对新增学生ID8及本轮显示名/创建时间一致。
该账号无删除接口，保留待清理，不重放注册。已改进范围模型获取内容断言、原文引号文字
闭集引用、递归脱敏保留安全同层ID，以及只绑定指定401读取策略的匿名检查。
新建资源收据先持久化UNKNOWN，再记录201安全ID与归属，不增加删除或重放授权。
核心执行/授权/生命周期/共享任务关联105通过；新增收据/未知写/401门禁9通过，Ruff通过。
前端配置恢复14项通过；补充字段来源检查最新9通过，类型/构建通过。未执行全量离线检查。
原053fdf8源码归档保留；早期候选摘要误名baseline已改为development-initial；v3源码另存ZIP。
当前继续配置第二个新账号的注册→教师角色调整，不重新注册已创建学生。正式验收尚未冻结。

后续真实开发证据：7a9d8ff8a8b44c7dbdc58d5943c6c2de 注册第二个专用账号并调整教师角色，
新ID9，3HTTP/2模型/12775已知Token；空课程任务7d68211e8f2c42c7b436c58c7225c13f完成
创建→改名→内容/教师归属检查→删除，新课程25已清理，5HTTP/2模型/18689已知Token。
账号8/9无删除接口仍待处理，不能整体回收原Demo库。空课程场景含受保护输入字段，尚未
保存为固定写回归；原健康/列表两个固定回归保留，独立再次运行仍待验。

上传开发首轮9b4140a8ccb849bd8833b901814aa6be在模型调用前因multipart路径字段被当成
JSON解析而拒绝（0模型/0HTTP），已修正字段索引。复验1395cbe4cddc4c058d6d195aa1ec452a
范围模型将已配置教师ID9冒充本次提取值，被FOCUS_INPUT_NUMBER_CHANGED拒绝，1模型/
8989已知Token/0HTTP；保持原溯源校验，在生成前限制没有原文依据的固定数字，不修补
被拒计划。再次独立任务bd79c23d000d48e1b6cafbbed4f332ae通过完整上传链路：新课程26、
批次20，两条合成评价，18次进度查询后COMPLETED，成功2/失败0，结果数量、首条原文、
评分、任务状态和分析记录均通过；非空课程删除返回409。2模型/17605已知Token/23HTTP。
全部UNKNOWN仍为0；这些是开发验证，不是尚未冻结的正式验收成绩。

新增通用CSV响应表格检查与显式有限等待配置，保留CSV原始字节哈希而不记录原文；重复
列名、无效编码和不完整行不产生有效表格。CSV/原报告关联14通过；等待/接入/CSV关联
24通过；溯源关联23通过；收据与生命周期19通过；前端关联16通过，类型/构建通过。
修正成功收据与已核实清理的关联，具体不可保存原因现可显示；该关联集2通过。未运行
完整离线检查。一次新增测试插入位置错误已修正，失败产物保留。网页提交还曾因账户用量
额度不足被自动审批服务拦住，未执行；恢复后核实后台无活动任务，再正常提交，不绕过。
下一准确步骤：基于已确认课程26/批次20继续其余接口与身份/异常检查，完成核心通用能力，
冻结全新正式需求并独立网页验收，最后集中全量离线检查和交付。

最新读取/身份开发证据：11322d5d1bf341baa5ac9e40f6239cb9 中管理员专用教师账号查询、
教师本人批次列表、批次进度，以及学生/教师403和匿名401均通过；但范围模型将两个
已配置读取依赖误判为已有资源冲突，整体未完成。11HTTP/2模型/23428已知Token。
补充通用读取依赖来源信息后，独立补验2b6277ba50ff4ee0a9625a9ea7255ab0完成CSV与分页
内容核验，6HTTP/2模型/18333已知Token；CSV两行/15列/中文原文/文字评分/成功状态通过。
记录耗时23.378秒，准备规划14.918秒，执行等待4.572秒。旧任务缺失阶段耗时仍保留缺失。
健康、课程列表、CSV导出、分页结果四项固定回归已各自通过正常网页独立执行，模型禁用，
共9HTTP；记录在fixed-regression-development-v1.json。后续配置版本改变时，原固定资产
仍保留，执行资格按原有版本门禁重新核对。修复固定回归报告缺少完整计划分母的问题，
关联44项通过；没有把固定回归标为新的自然语言理解或需求满足证明。

逐接口开发快照evidence-ledger-development-v1保留26行文档、身份、输入、依赖、依据和
实际请求；该快照为14/26实际执行、53HTTP、15规划调用/116963已知Token。之后CSV与固定
回归使实际范围增至15/26、68HTTP、17规划调用/135296已知Token。该计数仅为规划模型，
下游CourseInsight两条产物确认为bert + llm_api，分析侧调用总数及Token未暴露，单独UNKNOWN。
不把26可解析操作称为26已测试。完整离线检查与正式冻结验收仍未执行。

失败恢复环境准备：原70任务均SUCCESS、70投递事件均SENT，四条专用合成文本在旧库均为0。
仅本轮源码副本启动的Demo后端将AI路由指向本机定向错误夹具，原数据库/队列/真实AI保留；
不匹配的请求原样转发。夹具只为批准的本轮合成文本返回422，不能伪造成功分析；恢复后仍
须由真实AI得到SUCCESS及内容证据。配置、前置只读证明和哈希在environment-fault-development-v1。
原CourseInsight仓库仍干净。网页工具曾长时间无响应，重连后确认无活动任务和无故障事件，
仅补全未提交配置，没有重放写入。

评价开发首个方案a04c2512f41c44aca9f2992aa0b5e7b1被POLICY_DEPENDENCY_MISMATCH拒绝：
课程评价查询在方案中先于任务查询，但配置强制取任务响应。0HTTP/2模型/20146已知Token。
课程26已有本轮新建归属证据，已把这项只读查询固定到26；配置v8→v9所有响应断言逐项
比较相同，保留原失败，不改写被拒计划。下一步独立复验同一需求，再通过网页执行重新入队、
失败批次重试及尚未请求的接口，随后冻结全新正式验收需求。

评价开发第二次8bd10c3d717446359a47045b304f971f在发送前因重复创建同组资源被拒，
0HTTP/2模型/20461已知Token。新增仅针对已确认且各输入只有单一取值的新建操作的
生成格式约束：同身份的创建只能出现在一个普通场景；变量输入、依赖输入和独立负例
不受此格式限制，原执行拒绝检查继续保留，不改写返回计划。模型/格式关联29通过，
前端8通过、类型/构建通过；结果页现在直接展示整组拒绝原因。
v10独立复验6df60089fd0c4d438ebe773fbe5958f3：范围模型成功10375已知Token，设计服务
HTTP500且无用量，1次UNKNOWN、0目标HTTP。原记录保留，停止后用户明确授权本Goal
后续UNKNOWN继续；通过已有逐调用例外接口登记授权摘要，默认停止规则未改。
新增异常参数意外创建的归属记录，保持ASSERTION_FAILED，不自动清理/重放；关联32通过。
上述仍是开发检查。完整离线与新冻结正式网页验收尚未运行，Goal未完成。

后续开发检查：v10设计请求两次HTTP500，v11定位尝试先遇范围模型对单一批准取值生成
重复二选一问题而拒绝（10521已知Token/0HTTP），已关闭不可能成立的补问生成分支，
20关联通过。v12设计仍HTTP500，受控错误诊断仅得到21字节错误响应，无可识别格式
说明；三条UNKNOWN保留并逐调用关联当前用户的后续继续授权，不能判定具体服务原因。
v13改用预先声明的唯一资源流程槽，沿用闭集对象格式，不使用allOf/contains；生成、
解码与原门禁37关联通过。完整前端回归72通过/58.51秒，未进行完整后端检查。

v13真实网页任务745e5b0da65946d9aa6f60a2fa3d5072实际开始执行，运行
3d45fdf96993434a8e13c49e4f354f99创建评价72（归属收据OWNED），本人及课程评价内容
检查通过。20次有限等待用尽，TEST_INFRA_ERROR；教师视图未执行，不自动重放创建。
只读核实任务71最终FAILED/retryCount1、投递71=SENT：先有RocketMQ消息发布失败（冷连接或主机停顿只是可能原因，未独立确认），
后投递成功；AI转发夹具未处理Java分块请求体，向真实AI转发空体而收到422，属于本轮
夹具环境问题，不能计为预期定向故障或CourseInsight缺陷。夹具已补有界分块解析，7项
离线格式检查通过，关闭全部定向故障后重启夹具。原失败报告和模型用量保持不变。
下一步仅复核已存在评价的失败视图，再通过网页重新入队并用真实AI验证恢复；不重建评价。

后续真实开发阶段完成：失败视图1819380639b94c13821bb655ad3994eb为2场景/6HTTP/
2模型/14120已知Token；任务重新入队934ccfc9a0004692a5ac31185c684de4为1场景/9HTTP/
2模型/15187已知Token，原真实AI转发200，任务71恢复SUCCESS且来源bert/llm_api。
同步执行已成功分支、统计和榜单ce92a20d212a4dee8751d4a9de1e6708为3检查通过/6HTTP/
2模型/15939已知Token，但保留一项榜单语义补问，整轮未完成。评价清理
620780c80e9b4abbad38a36f9c49fbad为3HTTP/2模型/13418已知Token，评价72已软删除，
本人列表0，数据库只读核实status0；原创建报告不改，另存跨阶段清理证据。

本轮批次21在4d9e148c2c8d4d928e772fb4970dba4a经专用合成CSV创建，定向夹具v2准确
命中任务72/评价73，FAILED、总1/成功0/失败1及失败结果内容均通过；5HTTP/2模型/
15845已知Token。关闭故障后f3a5760568004a3faf8f1bdbb5491dbb实际重新投递1项，
最终COMPLETED、成功1/失败0、真实bert/llm_api内容通过；8HTTP/2模型/15717已知Token。
不是0项重试或伪造成功。批次21/课程26仍待受控清理，不整体回收复用原库。

文档异常及权限fe16da904bcd4046801772ec48cf5b07为5场景通过、9HTTP/2模型/
21906已知Token：page0返回400、student/teacher403、匿名401，另含管理员正常对照。
只声明相应拒绝状态，错误正文语义未核验；7个批准异常能力本轮未尝试。保存page边界
固定回归后f2d43e81e5714e15ac70877dc6dec6a6独立通过，2HTTP/0模型，固定计划2步与
实际2步均有记录；它不计为新自然语言理解。新可选字段“不发送/添加”控件保留必填与
闭集授权，后端1关联通过，前端10通过；首个前端测试漏选默认禁用的POST，失败已保留。
唯一流程和独立负例并存的首测因测试缺少source_quote失败，补齐夹具后13通过，未改产品
业务断言。混合场景补充正文未核验提示，9前端通过；类型夹具缺字段已补齐后构建通过。

冻结前逐接口账本v4：26文档/26可解析、26至少实际请求、0从未请求，1个操作存在历史
环境失败；总140目标HTTP、44真实规划调用、350496已知Token小计和3条UNKNOWN。
这些全是开发证据，不能挪作正式首次成绩。新十项验收已冻结，范围并集仍为26操作，见
[冻结网页验收](courseinsight-colleague-acceptance.md)；尚未执行。全Python Ruff通过。
下一准确步骤：归档当前代码并执行一次完整离线检查及最终前端检查，随后按冻结原文正常
网页真实验收，保留首次失败和独立复验；最终恢复原AI路由、核对清理及交付，Goal未完成。

## CourseInsight 接入反馈修正（2026-11-03 收尾）

按实际手动接入反馈完成有界格式规则、登录建议、配置保留与报告可读性修正，详见
[当前能力、实际结果与继续操作](courseinsight-usability-improvements.md)。原Swagger共26操作，
参数解析兼容由20增至23；这不是立即可执行或已测数。上传、两个异步操作仍未支持，注册
敏感输入仍阻止执行。新增递归敏感字段检查，覆盖嵌套对象/数组，防止生成或保存明文凭据。
现有配置刷新保留身份、输入和检查，新接口默认不选；模型设计模式的L3改为未独立核验，
仅状态检查明确提示内容未核验，历史报告不改。

后端关联317项通过；最后敏感输入补充后相关183项复验通过（与前集重叠），前端最新29项
通过，类型/构建与Ruff通过。独立页面桌面/手机验收通过，未提交测试；最后嵌套检查由
单元回归覆盖。未重跑完整离线套件。真实模型开发诊断2调用/8040已知Token/0UNKNOWN：
一次全流程被FOCUS_INPUT_TEXT_CHANGED阻止、0目标请求；另一次仅方案兼容校验通过、
0目标请求，不是端到端成功。CourseInsight原3请求报告摘要保持不变；未新增业务请求。

下一准确里程碑：在核实的CourseInsight独立可丢弃环境中，通过正常网页完成全接口清单、
核心业务链路验收，并据失败补齐通用文件、异步、敏感输入和需求核验能力；先核实数据库、
账号、外部AI与清理边界。保留全部历史失败和分母，不改CourseInsight业务代码，不提交推送。

## Windows PowerShell 启动编码修复（2026-11-02）

手动接入 CourseInsight 时，Windows PowerShell 5.1（代码页936）将 UTF-8 无 BOM 的
`scripts/start_web.ps1` 按本机编码读取，复现 `UnexpectedToken`。仅给该脚本补上 UTF-8
BOM，原始脚本内容、换行和启动参数逐字保留；未修改 CourseInsight 或启动任何服务。

修复后 Windows PowerShell 5.1 与 PowerShell 7.6.5 的 ParseFile 均0错误；Ruff通过。
`pytest tests/test_workspace_mode.py -q` 本机离线重验2通过（11.33秒），0模型/0业务HTTP。
首次受限环境检查未结束且没有测试结果，已中止，不计为通过。未重跑全量或付费排期。
下一步由用户重试原启动命令，再手动配置测试身份、导入当前 Swagger 文档。

## 可靠测试同事：最终交付（2026-11-01）

五阶段实施和自建环境验收已完成，运行代码4736758；[使用流程](reliable-colleague-guide.md)、
[实际结果、范围、证据与阶段提交](reliable-colleague-delivery.md)。三轮同资料真实复验7/9，
两项规划失败和首次v1的2满足/4失败/3未执行全部保留，不改成新任务成绩。

最终完整离线v3在干净4736758完成：2097项逐ID终态对账，2082通过、15跳过、0失败/错误，
源码一致，870.234秒。跳过14项为Windows符号链接权限或POSIX语义，1项可选Schemathesis
未安装。最终离线与真实复验源码ZIP各941文件逐项摘要一致、配置模型密钥无命中；有限
扫描不等于穷尽秘密检查。发布说明前核对当前源码与最终离线快照完全相同。

cross-evidence-audit-v2按每位置独立归属核对：16个不同资源全部CLEANED，每个只删除一次；
10次固定运行0模型；包裹3位置另有其他任务资源在清理后仍可读取。5份保存写资产实际验证
配置变化409阻断，0HTTP/0模型，最终门禁冷校验全部匹配。取消、重启、创建/修改/删除未知
结果、不盲删、不重放与最多两次调查由最终全量中的确定性测试覆盖。

全前端63通过之后，最终中文拒绝原因相关7通过，类型和构建通过。完整离线浏览器12通过、
4显式跳过；最终运行页面再测1通过/11.4秒，实际查看桌面/390px项目页与真实结果页截图。
最终启动四服务18420—18423均200、任务0、模型用量行0，当前保留供使用。pip check通过。

本Goal真实开发/验收合计40调用、264983已知Token、0UNKNOWN；153任务目标HTTP、13外部
检查、22健康请求，另首次开发启动误轮询availability130次（0写/0模型），共318目标HTTP。
五批驱动墙钟之和879.320秒，非全部开发自然耗时。各批分母/耗时/请求数在交付记录分别列出。
不推送，不创建分支/worktree，不修改CourseInsight，不把实际业务或人工节时计为已验证。
下一准确里程碑：获得用户实际隔离业务环境后核对契约/身份/写入与清理授权，并冻结新验收；
不自动重开已用付费排期。以下阶段记录按历史原样保留，其“下一步”属于当时状态。

### 可靠测试同事：复验与最终资格审计

79f57ce上同一冻结资料三轮复验已完成：7/9满足全部条件，2失败、0未执行，源码保持不变。
21真实模型调用/147320已知Token/0未知，92任务目标HTTP、9外部检查HTTP（健康轮询另计），
墙钟480.768秒。失败保留为：目录第2轮把两个独立读取串行安排，首项失败后后项未执行；
预约第3轮独立异常场景漏登录，被DSL_AUTHENTICATION_ORDER挡住、0该场景HTTP。
这两项是规划质量限制，不通过替换任务或重复付费追分解决，不把安全阻止算作业务成功。
原v1仍是2满足、4失败、3未执行，不被复验替代。完整离线v2：2096逐项对账，2081通过、
15跳过、0失败/错误、源码一致/842.343秒。

最终资格审计另发现“已批准读取历史ID”仍可混入写回归；已用0HTTP静态反例保留证据，
补齐可执行写回归的本轮读取来源门禁，并给具体原因。一次性执行仍记录/清理本轮已归属
资源，不把历史读取中的资源当成自己的数据。关联32通过/25.14秒；复验中5份已保存的
完整写计划用新门禁逐份冷校验，快照/包摘要和资格全部匹配，0模型/0HTTP，原记录不修改。
此为新增拒绝边界，不修改规划提示、不改变原已执行场景或重跑付费排期。

真实SDK stdio→真实回环工作区HTTP补充集成通过：通用项目提交/查询/证据/保存/固定复测/
防重复均走同一服务，目标明确为Mock、模型明确模拟，6模拟目标请求、0真实模型调用；
固定复测0模型，重复提交0重放。初次证据脚本根目录错误未启动服务，原错误记录保留。
拒绝原因新增具体中文解释，原诊断码保留在数据和详情；相关前端7通过/5.62秒，类型和
构建通过（index-DWG_QVtw.js）。下一步只完成最终守卫后的完整离线与交付审计，不调旧题。

### 正式v1受控停止记录

运行中发现外部验收程序用根路径读取Cookie，而服务会话限定/api，因此已完成的写流程和
网页固定复测后，CLI阶段未执行并按首次失败保留。此处仅更新记录，使原调度在当前位置
终态后的源码冻结门禁处停止余位；不取消在途模型、不改需求/断言、不覆盖首次结果。
同期完整离线继续收集首次终态，但源码全文件一致性将因本段记录变化明确失败，不能记作
完整交付绿灯。修正验收程序与后续实际安全核查后重新冻结，原批次和未执行分母保留。

v1终态：九个计划位置，已执行6（2满足全部条件、4在Cookie路径错误后停止），第三轮3个
未执行。14真实模型调用/98383已知Token/0未知，50任务目标HTTP、4外部检查HTTP，
墙钟337.791秒；每个位置的原任务和已执行网页固定复测均保留，不把未执行CLI算通过。
同期完整离线2091项逐ID对账：2071通过、5失败、15跳过/822.829秒，源码一致性失败。
5失败中3项是受控记录更新触发的源码冻结保护；1项是旧测试仍要求凭据轮换后身份不变，
与本Goal新要求相反，现加强为必须变化；另1项是对旧MockTransport回归限制过严，已保留
仅ASGI/Mock的模拟复现，同时真实HTTP缺生命周期仍在请求前阻断。业务断言与历史分数未改。

额外离线安全复现确认两处缺口（修正前2失败，单独记录）：敏感资源ID曾进入资源日志；
多个异常场景曾分别获取复核次数。现沿用凭据库的公开响应过滤，敏感ID不落盘也不清理；
整项任务最多2次只读复核，共用模型和时间预算，达到上限的失败仍给下一步。另明确区分
发送前被拒绝的清理与已发送结果未知，不把0请求错误写成未知已发送。
修正关联59通过/26.68秒，零模型预算/超时2通过/3.57秒，Goal跨目录未知用量保护3通过/
2.63秒，Ruff通过。范围重叠，不相加。两份首轮源码ZIP各940文件与各自快照逐项一致，
配置模型密钥特征无命中；不是穷尽的秘密检测。

后续保持同一份冻结需求与标准，复验用--reverification-of单列，不能当新质量分数；
将在干净提交上重新运行完整离线并完成这组三需求的三轮复验，首次v1与旧全部结果不覆盖。

## 可靠测试同事阶段 5：正式前冻结准备（2026-11-01）

冻结资料reliable-colleague-acceptance-v1：RC_WRITE_01（创建/两次读取/局部更新/清理与固定复测）、
RC_IDENTITY_01（所有者、另一已批准身份403、缺标题422及清理）、RC_INVESTIGATE_01
（第12目录分区及预设503的只读调查），各三轮，九个首次位置，未用于调试。
这些是既有自建接口上的新需求，不宣称是新项目泛化；旧v1-v16与开发任务不重新计分。
外部检查独立于模型上下文，预先核对接口、输入、字段、文档拒绝码和完整分母；--plan为0模型。
调度默认串行，源码/ZIP封存，首次记录不覆盖，UNKNOWN/PENDING及子服务清理未确认时停止余位。

正式前关联资料与会话/MCP检查21通过/21.08秒。另查出更新超时需单列未知状态，补齐
MUTATION_OUTCOME_UNKNOWN并允许已有授权的只读核实，读取通过仍不重放/盲删；
相关23通过/16.26秒。核对旧TaskContract导出路径后，补上真实HTTP不能绕过生命周期的门禁，
历史隔离ASGI样例继续可复现；关联56通过/25.17秒。以上范围重叠，不相加。
会话凭据统一放入受保护的.env文件，不放入普通JSON。全前端63通过/65.52秒，类型/构建
通过（index-XTp4au4n.js）；新启动器停止检查实际退出0、本次四端口全部关闭、0模型。

此时正式真实模型尚未执行，完整后端/离线浏览器待集中验收。接下来保持源码稳定，完成
完整离线逐ID核对、必要浏览器，以及九个正式位置，之后按实际结果发布，不预填通过数。

## 可靠测试同事阶段 4（2026-11-01）

阶段3提交c8ec042，stdio测试名称修正另记681f3e3。新增干净目录初始化：从源码生成三份
接口文档、三个已确认隔离项目与身份别名，不依赖旧runs、数据库、历史凭据。随机靶场
凭据只传入本次进程；重复准备不覆盖已有确认，数据目录换端口明确拒绝。
结果页与固定复测页显示本轮准备/清理数、待处理资源和未知结果；调查结论保留未证实原因
与下一步。编辑项目只补读文档信息，不重置操作者配置。原流程与无关页面保持不变。

补齐固定复测的中断证据关联：首次报告落盘即保存任务run_id；取消和重启能读取本轮资源
归属与遗留，原已发送请求不重放。相关初始化/工作区/生命周期29通过/28.08秒；
三组前端组件11通过/18.77秒，类型与构建通过（index-l4FR0kCb.js）；编辑元信息额外检查另记。
新目录clean-start-1实际启动4个本机服务；浏览器1通过/6.7秒，桌面和390px截图已实际查看，
无横向溢出。SQLite核对任务0、模型用量记录0；未访问真实业务。
新版GenericProject编辑检查初次因未展开详情而不可见；按真实操作展开后4通过/6.65秒，
类型通过，最终完整构建集中在阶段5。未把该测试问题记成产品失败或改变检查条件。

下一准确阶段：冻结三个未用于调试的新需求和外部检查标准；稳定源码上集中做全量离线、
完整前端/必要浏览器，以及正常网页每需求三轮真实模型首次验收。历史任务不重计为新成绩。

## 可靠测试同事阶段 3（2026-11-01）

阶段2提交277f14d。新增workspace CLI与独立MCP v2入口，均调用现有网页任务API，
无另一套规划/执行引擎。支持项目范围、自然语言提交、状态、所属证据、保存、列出和
禁用模型固定复测，以及取消和操作员明确审阅后的指定版本开始。客户端不接受目标、
凭据、断言或预算；会话文件绑定服务地址，CLI/MCP可共享，同一服务端检查归属/版本。
MCP默认128工具调用，真实模型新任务与审阅开始分别需要启动时显式开放。
固定复测命令输出不覆盖的JSON报告，PASS退出0、断言失败1、阻塞/环境/过期2。
用法、CI和官方SDK依据见[新使用说明](reliable-colleague-guide.md)。

核查发现旧实现仅在凭据变化时重建缓存，但项目身份未包含凭据变更，因此补齐身份绑定：
相关凭据轮换会使通用接入及文件注册项目旧资产失效，不记录原始凭据。
协议/客户端首轮16通过/11.84秒；加上任务服务、项目接入和凭据轮换共45通过/85.70秒，
范围重叠不相加。测试使用ASGI和模拟目标，无模型/网络/Docker。Ruff初次发现一处行长，
拆行后全仓通过。真实SDK stdio子进程发现与拒绝检查1通过/5.77秒，0模型、0网络；
尚未执行完整离线、浏览器和本Goal正式九位置。

阶段3主提交c8ec042后，最终检查发现新stdio测试函数名超出行长；命令串未阻止提交。
已缩短名称并重新检查，不改测试主体，不改写提交历史，另作本地修正提交。

下一准确阶段：可从干净检出初始化的自建环境与项目，以及结果/遗留清理的简洁页面展示。

## 可靠测试同事阶段 2（2026-11-01）

阶段1提交7aff1ec。产品异常调查复用Executor._step和原策略，模型从有限的已批准只读
选项中按目的选择，最多两次；选项仅来自原场景内接口、可验证的数据来源和已配置身份。
无授权选项、未知创建、预算不足、非法选择或模型不可用时停止调查，不重放写入。
保留清理预算，所有调查调用计入同一任务HTTP/模型/Token预算与持久用量账本。
结论说明原不符、已确认规则、额外观察、未证实内部原因和下一步；原结果不会被调查改写。

产品/生命周期关联43通过/68.81秒；后续身份、两次上限、调查取消等14通过/12.97秒，
两范围重叠，不相加。初始测试错误使用operator_plan而非model_designed导致未进入产品
调查（首轮1失败、边界轮5失败3通过），原JUnit保留；修正资料模式后通过，未改变产品门禁。
新增测试文件首次Ruff导入顺序和两处行长已修正；全仓Ruff、差异检查通过。
一次误用不存在test_reports.py未执行测试，随后按实际文件验证报告边界25通过/2.25秒。

development-investigation-1真实开发记录14.019秒：3模型/8319已知Token/0未知/2自建HTTP。
原可用状态预期200、实际503被保留为ASSERTION_FAILED；模型选择一次同规则只读复核，
复核仍503与状态字段不符，结论只确认重复观察，不声称内部原因已查明。
此为开发证据，不计入最后三新需求三轮。未重跑完整离线或完整浏览器。

下一准确阶段：让CLI和MCP通过现有网页任务API操作通用注册项目，共用服务与权限；
补充模型禁用的无界面固定复测命令、报告和退出码。MCP先核查当前官方v2文档。

## 可靠测试同事新 Goal：阶段 1（2026-11-01）

起点628b2dd、工作区干净；新授权与范围见[本轮Goal](reliable-colleague-goal.md)。
新增操作员确认的新资源/清理对应关系，写回归仅接受本轮成功201创建、同源ID、同角色
更新与明确清理的完整生命周期。逐轮记录归属、ID、清理及遗留；失败保留原报告，
额外清理单列，只操作已证明归属且结果已知的资源。取消/重启不恢复；未知创建不猜ID、
未知删除不重试。完整写场景可保存并禁用模型复测；配置版本与原包摘要继续校验。
网页以确认选项授权，不要求普通用户写JSON或依赖表达式。

关联离线61通过/15.83秒；后续生命周期边界13通过/8.13秒（范围重叠，不相加）。
Ruff通过；前端类型通过，原关联组件2通过/28.86秒；新增授权选项检查另行记录。
初次受限环境卡在Windows asyncio内部socketpair，未进入测试主体；改用正常本地环境。
首个有效测试因测试资料传入bytes而失败，原JUnit stage1-first.xml保留；修正为接口要求的
str后9通过/5.99秒。所有目标仍为MockTransport，默认测试禁止外部网络。

真实开发检查development-write-1误用预设503故障接口作健康检查，30.219秒启动检查失败、
0模型；修正为health后development-write-2实际16.523秒：2真实模型调用、10961已知Token、
3目标HTTP，完整写场景PASS。保存后两次固定复测各3HTTP、0模型，用3个不同新资源ID并全部
清理；共9目标请求。这是开发证据，不计入新正式质量验收。记录在runs/reliable-colleague。

新增授权组件首次因测试括号语法未收集测试，修正后3通过/6.05秒，类型退出0；未改变产品断言。

下一准确阶段：最多两次按异常选择的授权只读调查及自然语言证据结论。尚未运行本Goal
完整离线、完整前端/浏览器和三需求三轮正式验收；不宣称全Goal完成或真实业务已支持。

## 全量与真实模型验收调度提速（2026-11-01，完成本次调度范围）

新增 scripts/check_full.py，完整默认收集后使用1至6个独立进程按文件分组，核对全部收集与
实际终态ID，保存源码快照与ZIP、首轮事件、JUnit及墙钟。原全量和历史归档保留。
真实模型调度新增显式声明的跨项目并行，各项目独立工作区、身份与端口；项目内顺序不变，
旧排期默认串行。新性能复跑另记 speedcheck，不作为新任务质量成绩，不重算v16。
完整离线实际4批：2045项逐项对账，2030通过、15跳过、0失败/错误，墙钟882.1秒；源码、
ZIP和归档摘要核对一致。与上一轮2024项/919.4秒相比改善有限，不宣称并发数越多越快。
新speedcheck-v1仅作性能复跑：三个项目各自串行三轮、项目间并行，9个位置全部完成原检查，
30次真实模型/266021已知Token/0未知/90次目标HTTP，墙钟280.1秒；原串行记录450.2秒。
这是历史参考而非严格配对速度实验，不是新的质量成绩或独立泛化证据；全部旧结果保留。
142个产品运行源码与v16逐字一致。26项调度/资料关联检查修正行长后3.68秒通过；
Ruff、差异检查与最终类型检查均退出0；本轮未再跑完整前端组件或离线浏览器。
[实测、命令与边界](validation-performance.md)。证据分别在runs/full-checks/20261101-speed-v1、
runs/testing-colleague/speedcheck-v1/57a2d3c3d72e4636a67fc882be01ae2f与runs/validation-speed。
源码与正式条件保持冻结至两项验证终态后才发布本段结果文档，无分支/worktree、提交推送或新依赖。

## 验证流程后续提速（2026-11-01）

用户要求继续缩短验证等待。开发快检增加 focus/intake/execution 小范围，product 自动纳入
当前全部产品模块和工作区测试；较大范围可加 --jobs 3，按历史耗时分成不重叠文件批次。
历史数据只用于排程，每份选中文件重新检查；临时目录、日志、JUnit 分开，失败/报告缺失/
损坏/超时保留非零结果。墙钟与各批时间总和单列，不复用历史通过记录或缩减正式验收。
使用方法已更新到 [开发检查](development-checks.md)、README 和 Goal 的验证节奏。

实际运行：product 三批149项全部通过、零跳过，含 Ruff 实际墙钟61.9秒；focus 串行
45项全部通过、零跳过，墙钟27.4秒。调度器9项回归包含漏文件、异常退出、损坏/缺失报告、
超时和Ruff失败，均包含在上述149项内。两个范围有重叠，不相加计独立通过数。
日志与结果在 runs/dev-checks/20261101T031143-d225c094 和 20261101T031318-d80a6c29。
未进行同范围串行/并行对照，不声称整体加速比例；未重跑全量、浏览器或真实模型验收。
v16冻结中的142个src文件逐个核对无变化，历史正式验收、归档及全部失败保持原样。
Ruff与差异检查通过；没有新依赖、模型调用、业务HTTP、分支/worktree或提交推送。

## 本轮完成与交付（v16，2026-11-01）

五阶段产品开发和声明范围内验收已完成。当前入口<http://127.0.0.1:18120>，三个已接入
项目保留，直接点“开始一轮测试”；重点可留空。[使用说明](testing-colleague-guide.md)与
[交付证据和限制](testing-colleague-delivery.md)已准备。

新v16任务通过正常网页完成三轮九个首次位置，9/9满足预先声明条件；包裹、预约、目录
各3/3。30次真实ecnu-max调用、266135已知Token、0未知；90次目标接口HTTP，包含登录、
只读调查和固定复测，不含健康轮询。这是本版正式批次的用量，不是整个Goal总量。
完整当前离线回归2009通过、15跳过、0失败；2024个收集ID、141文件逐项对账。
15跳过为14项Windows链接权限/POSIX语义限制与1项可选Schemathesis未安装，逐项保留。
前端v26为59通过、类型与构建退出0；离线浏览器v23为12通过、2显式真实调用跳过，
真实调用已由独立正式批次执行。Ruff与差异检查通过。

目录每轮真实检出HTTP200但state不符的故障，并保留原失败与只读复核；未知分页规则、
缺失身份具体补问，其他授权检查继续。其结果有意是部分完成，不表示所有业务检查通过。
三个新文档6/5/48接口完整保留，目录45就绪、1缺身份、2不支持；正式重点的3/3包裹异常、
4/4目录异常均实际执行。预约先选标题、保留日期座位，UI确认403后在新资源复用规则，
拒绝后owner仍可读回并清理。三次保存后重启固定复测均0模型、来源一致，配置变化停用。
当前运行代码对应v16冻结；实际入口桌面/390px手机已检查，三个项目重启保留、空白重点
可开始、无横向溢出，启动阶段0模型。取消、重复提交和重启不自动重放写入的开发证据，
由本版完全相同运行代码与当前完整回归共同覆盖；取消不等于自动回滚。

两项原验证终态后，f449dea64db18570cb106b4c1ccca893d362a7c9971a3e613db15235934f0551
冻结摘要、913文件及完整/正式两份ZIP均逐项一致。有限秘密检查248文件、2ZIP无命中，
不宣称穷尽检测。交付文档在终态核验后发布，运行代码、测试和验收条件保持冻结。
所有v1-v15原成绩、首次失败、参考错误、UNKNOWN与归档继续保留；v15原6/9不重新计分。

文件上传、长异步、根请求体数组、查询数组和复杂组合Schema仍有明确限制；业务写场景
缺完整重新准备和副作用控制，尚不开放固定复测。项目批次有明确任务预算，不保证单轮
覆盖全部场景；模型方案执行完成不等于独立证明所有业务正确。仅自建隔离HTTP证据，
没有用户实际业务环境、广泛泛化、独立人审或人工节时证据。未创建分支/worktree，未提交
或推送，未修改CourseInsight；已有未提交修改保留。

下一步操作：在已准备项目开始一轮，或按使用说明接入新的授权测试项目。真实业务写入
仍需新的明确授权；独立人审和实际业务试用不是本轮已取得的证据。

## 第十六版冻结前检查点（2026-11-01）

v15正式批次791ecd9f5ab645869fb1b3214d3e2068原结果6/9：包裹0/3、预约3/3、目录3/3；
30次模型调用、265173已知Token、0未知。三项包裹均先通过各自v15独立预期，包括请求
字符串jasper_units_1609与精确长度28；随后通用literal_checks仍引用v13的maroon_units_1407，
导致失败。这是准备验收资料时漏同步，原6/9与首次失败保持，不改判为9/9，不把旧任务
当成新验收。v14也有同一遗留通用检查值，但其更早出现的长度26被25替换仍是真实失败。

v15完整离线2004通过、15跳过、0失败，2019个收集ID、140文件全部逐项对账；三个互不
重叠文件批次均终态。各批次时间合计2547.594秒，父进程实际墙钟约1029.56秒，不能把
并行时间合计称为墙钟。两项原进程终态后，源码dd34df2f/910文件和两份ZIP逐项一致。
有限范围配置密钥/隔离凭据审计243文件、2ZIP无命中，非穷尽检测；前端v25为59通过、
类型/构建通过，离线浏览器v22为12通过、2显式真实调用跳过。

v16仅增加验收资料的一致性前置校验：新版本声明启用后，逐项核对字面值的接口、字段、
类型、已声明异常值与当前需求来源；标题选择须与当前需求、初次请求体和有效值一致。
旧版本未声明此校验，继续保留原校验规则与归档，不用新规则重算历史成绩。
5项新增离线检查覆盖遗留旧值拒绝、来源漂移、选择漂移、类型漂移与一致资料通过；
相关检查合计13通过、Ruff通过。应用前后已核对src内142个运行文件逐字一致，没有为
参考错误修改产品行为、断言或权限。当前使用的模型服务仍为本机已配置ecnu-max。

完全另备未调试的v16任务：包裹新输入与修改/读回次序、精确异常长度31及新字符串，
预约新标题候选和周次/座位，48接口目录新标量异常及第7接口的未知稳定分页规则。
新资料已通过17个字段的文档前置检查及5项字面值一致性检查；前置检查0模型、0目标HTTP。
未调用这些任务调试；下一步冻结本版，重新执行全量当前离线和九个首次真实网页位置。
本轮资料错误的三个失败、此前全部产品失败、未知用量、未执行项与归档均继续保留。
交付仍等待本版验证终态、源码归档核对、逐项需求审计与使用入口更新，尚未宣称完成。

## 第十五版冻结前检查点（2026-11-01）

v14正式批次9c0fbf7bb21b43ffb684dd8e2550c0cb为5/9：包裹0/3、预约3/3、目录2/3；
30次模型调用、262092已知Token、0未知。三个包裹位置均把要求长度26替换为默认25；
目录第三轮把单个数字构造成数组并选择错误类型检查、遗漏上界，执行端安全挂起，
只完成2/4异常。原失败和未执行项保留。v14完整离线1995通过、15跳过、0失败，2010个
收集ID、139文件逐项对账，2123.763秒；两项原进程终态后，源码fd2e2608/907文件与
两份ZIP逐项核对一致。有限范围密钥/隔离凭据审计225文件、2ZIP无命中；前端v24为
59通过、类型/构建通过，离线浏览器v21为12通过、2显式真实调用跳过。

v15新增模型可提取的字符串精确长度，独立检查来源、字段类型和既有变体授权；执行端
在同一已批准边界方向内准备对应字符串，保留原拒绝状态和合法基线。未授权的长度只
挂起对应场景，不换成默认数据。支持指定长度0至1000字符；原固定值与旧记录继续兼容。
查询错误类型的模型结构只允许原来可执行的标量，不把数字组合为不支持的查询数组；
运行端仍保留标量/变体/偏差分类校验，不转换非法计划以求通过。
新增8项长度来源、权限、结构约束、实际执行与零模型保存复测检查；相关定向92通过，
补充设计/来源/输入35通过，两个集合ID不重叠，共127项。另对70接口、8请求预算复现
过度预留导致零请求的问题，修正后7/70接口两项检查通过：大项目执行8个不同接口，
其余62个保留具体未测原因；这一组与前述定向中的7接口行为重叠，不相加计总数。

真实网页开发包裹cf2675ad3e2f470092c44aa940a41800通过：2调用、19099已知Token、8HTTP，
三项批准异常，要求长度27实际发送27而非25；目录ce0bd634e15c47b4872c6a4e001413cb通过：
2调用、21844已知Token、8HTTP，四个精确异常、正常读取、未知业务/身份补问、真实故障、
保存重启后0模型复测与配置变化停用。取消45eec33104e74a5595d2371c1b76bf99通过：
2调用、15551已知Token，写入一次后取消、重复提交与重启未重放，未自动回滚；目标退出丢弃。

空白启动e3b4ca44c20f43adbe384a9277f799d1的原网页检查失败，保留：预期一个问题，实际
多一项未批准身份建议。独立明细审计确认45/45就绪接口均已发出基本请求，64HTTP、
8调用、116590已知Token；一次原请求传输错误，受控只读复核200，原错误不改写；
额外一项异常因预算未执行。不能记为全通过。最初审计把没有状态结果误算为没有请求，
并把未执行的异常场景误列成错误标签；原审计与更正additional-coverage-audit-v2均保留，
并未重新计分。原始执行与检查通过是不同事实，已通过场景没有虚假异常标签。

前端v25为59通过、类型/构建通过，Ruff通过；新v15任务/预期17字段前置检查通过，未用于
调试。新包裹长度28与不同修改/读回次序、新预约输入、新目录标量异常和未知分页规则均
独立预先声明。下一步冻结本版，全量离线使用三个互不重叠文件批次，先收集全部ID，
最后逐项对账全部报告，无排除、无重试；同时执行九个首次真实模型网页位置。
全量及正式首次终态前不修改源码；完成后校验归档、逐项审计、更新使用入口与交付文档。

## 第十四版冻结前检查点（2026-11-01）

v13正式三个新任务的九个首次网页位置完成，批次11ae8d111a0a45a09090a6f2c1f297d1，
8/9通过：包裹3/3、预约2/3、目录3/3；28次模型调用、255421已知Token、0未知。
预约第二轮标题补充后，指定的owner创建/读回/删除全部通过，模型又增添六项项目已授权
但本次未要求的参数拒绝检查；因此原先声明的零额外异常检查条件失败，权限确认后续
未开始。原分数、首次失败与未执行项完整保留，不把更多检查解释成验收通过。
v13完整离线1992通过、15跳过、0失败，2007个收集ID、138文件逐项对账，2359.885秒。
两项原进程终态后，源码777e448c/904文件与两份ZIP逐项一致；255文件和两份ZIP的
配置密钥/隔离凭据字节审计无命中，属于有限范围检查。前端v23为59通过、类型/构建通过；
离线网页v20为12通过、2显式真实调用跳过。三个项目重启保留与390px入口已目视检查。

v13开发空白启动的最终独立任务48825b53b1d4400fa20794a877108ace通过：8调用、
116589已知Token、64HTTP，45/45就绪接口均实际请求；故障检查失败与另外3/48未就绪
接口仍分别列出。这里的覆盖不是业务全部通过，也不是180项批准异常能力全部执行。
先前两次空白启动不完整的开发记录继续保留。写入后取消、重复点击及重启不重放写入
的v13真实网页开发检查通过，不代表自动回滚。

v14只收紧已选择流程的异常检查范围：范围阶段明确选中的异常能力才进入设计上下文，
独立设计校验同样拒绝模型伪造额外异常策略；默认全项目和明确全项目需求仍可以主动
提出批准的参数异常。原执行器、批准策略与断言不变，不重试被拒绝计划。
新增3项离线检查覆盖指定流程、全项目建议及绕过上下文注入策略的独立拒绝。
旧正常对照与异常组合测试的模型夹具补齐范围阶段的明确类型检查和对应封闭检查表，
保留全部原执行/保存/0模型复测断言；首次49通过1夹具失败与修正记录均保留。
当前定向50通过、Ruff通过；新网页开发预约be557502fa4a421ba4fd537a98dba867三阶段
通过：6调用、43993已知Token、11HTTP，无额外参数异常请求，输入待选与已确认403复用。

本版独立新任务另备：包裹局部修改/读回/完整替换/读回次序与新输入，预约新标题选择和
不同日期/座位，48接口目录的四个新精确异常及另一接口的未知业务排序规则。
17项文档前置检查通过，任务未用于调试，预期保持在产品运行上下文之外。
下一步冻结本版，执行完整离线与三个任务各三轮正常网页首次验收；保留全部失败。

## 第十三版冻结前检查点（2026-11-01）

v12完整离线为1978通过、15跳过、0失败，1993个收集ID逐项对账；正式九个首次网页位置
按原先声明条件为9/9，30次模型调用、197025已知Token、0未知。两项终态之后逐文件与
两份ZIP核对902文件一致。随后另做异常标签审计，发现目录第一轮四个额外HTTP200请求
被模型命名为异常场景，却没有执行批准的异常策略；原要求中的四个异常仍执行过。
这项遗漏不改写原9/9分数，独立保存additional-negative-label-audit.json，故未交付完成。

v13在原执行链内区分普通场景和含真正异常策略的场景；模型类型、批准异常次数与实际
结果分开展示。历史错误标签不会改写原报告，但不能保存或复测为异常回归。合法只读
控制请求可以和异常请求组成同一场景。独立相同读取方案在执行前拒绝。未覆盖的批准
异常检查展示完整能力分母与分页；后续任务只复用同配置版本的实际执行检查。
模型上下文共享重复策略来源和步骤Schema，保留全部约束，不提高原60000输入边界。
遗漏说明引用原用户请求的封闭来源；不能自行改写来源或把猜测变成执行权限。
缺少第二身份凭据时仍保留已确认403规则，并等待账号，不再重复询问403还是404。
配置的模型密钥在项目/任务持久化入口检查，不能等到调用模型时才拦截。
默认分组为后续接口保留最低请求预算，基本正常检查优先于额外输入变化；预算不足
明确保留未执行项，不修改模型场景内部步骤，不提高全局预算。

开发首次失败全部保留：目录第一次2调用20032已知Token、0HTTP，遗漏来源校验拒绝；
修正后新任务2调用22804已知Token、8HTTP通过。空白启动第一次7调用106238已知Token、
63HTTP，预算上下文超限，未覆盖全体；第二次8调用116273已知Token、62HTTP，仅请求
42/45就绪接口，最后一组缺少正常请求而拒绝。另有一处开发覆盖检查把故障接口未通过
当成未请求，已区分实际请求和检查通过；保留原失败，不能把第二次记为覆盖通过。
预约三阶段网页开发共6调用47598已知Token、11HTTP通过：标题先问、补充后保留其他输入、
确认reader403后使用同一新资源，拒绝后owner再次读取并清理。上述均为自建隔离HTTP，
不代表用户业务证据、独立人审或广泛泛化。写入后取消开发网页通过，重复提交与重启
不自动重放写入；隔离目标销毁处理本次遗留资源，不宣称取消会回滚。

离线定向当前50通过，另新增跨组预算测试1通过（8个真实执行器MockTransport请求，
不是外部HTTP），缺少身份复用测试两参数通过。前端v22为59通过、类型检查和构建通过；
当前最终前端与空白启动补充检查仍在运行。正式v13三项目新任务和独立预期已另备，
未用于开发；下一步冻结源码，执行全量离线、全部九个首次真实模型网页位置及浏览器检查。
保留各版所有失败，不挑选成功，不在冻结运行中修改源码。

## 第十一版完整记录与第十二版冻结前检查点（2026-10-31）

v11九个首次网页位置完成，批次817ef766204e47d4b7eccc6405d3fd63为5/9：包裹3/3、
预约1/3、目录1/3；22模型调用、136,207已知Token、0未知。目录第一轮一项指定字符串
被默认错误值替代；第二轮虽然四项异常执行，两个要求中的正常读取却被遗漏。预约第二轮
提取了重复的相同输入事实，过严拒绝；第三轮补充标题时，原请求中未在上一轮提取的输入
被排除为不可用来源。全部首次失败和未执行项保留，未重试和重新计分。
完整离线v11已终态：1987收集ID逐项对账，1971通过、15跳过、1失败、0错误，
12734.337秒。唯一失败ED03耗时10348.430秒，触发WORKFLOW_TIMEOUT；本次单独
复核4.199秒通过，不据此抹去全量失败或认定具体系统原因。原源码87496ef6/900文件、
完整和正式两份ZIP均已逐项核对一致；205文件与2ZIP配置密钥/隔离凭据检查无命中，
非穷尽审计。前端v18为56通过、类型和构建通过；离线网页12通过、2显式真实调用跳过。

v12明确区分正常请求和异常检查：范围阶段逐接口指定test_normal，独立设计校验要求
已有非异常策略在非异常场景中出现；异常基线或拒绝请求不能算作正常请求。只要求拒绝
的接口不会因此增添成功写入。对尚未分配的、同批准偏差类别的明确引号字符串，挂起
相应默认异常检查，不能静默替换；其他独立检查继续。正常输入和已明确异常值分别对账。
重复且独立通过来源/类型校验的相同事实保留原记录，不派生执行步骤，不修改模型计划、
断言或权限。补充输入可引用原操作员请求中先前尚未提取的字段；已经校验的旧字段仍限
原值，待选字段仍须本次明确回答。未回答选择持续等待，未知业务问题可从原请求恢复，
但不产生断言或执行权限。文档约束、执行器、身份隔离及任务预算保持原有校验链。

后端针对性94通过，另三项重点回归通过（其中两项重叠，不相加计总数），来源补充15项
通过，Ruff通过。实际网页开发目录9a42da79432048c491524cf6e4b438cf通过：2调用、
14,457已知Token、8HTTP，包含两个正常目录、四个精确异常、HTTP200的错误状态及
只读复核，两个具体问题保留；保存、重启后0模型复测和配置变化失效通过。
预约835d4b4e094749c3bbf34bdcd02b5b68通过：三阶段6调用、34,434已知Token、10HTTP；
标题选择后保留周二及座位[3,5]，确认reader403后在新预约复用规则，未重复补问。
这些为各自开发时证据，来源去重窗口的一项后续补充另有15项离线检查，不替代冻结验收。

当前本地18120首页已通过正常网页接入三个自建项目，6/5/48接口，配置和凭据别名保存；
启动与接入阶段0模型任务。空项目入口、三卡片开始按钮、390px手机布局已实际检查。
最终入口仍需更新到本版冻结进程。新v12任务未用于调试：包裹先局部改名再完整替换并
分别读回；预约选标题后确认权限、拒绝后owner再次读取；48接口目录保留四个精确异常、
未知业务预期、缺身份及明确故障。17项文档条件预先核对。下一步冻结后的完整离线、
三轮九首次位置、网页回归及最终交付审计。前端v19为56通过、类型和构建通过。
Goal仍未完成，全部历史记录继续保留。

## 第十版原始结果与第十一版冻结前检查点（2026-10-30）

v10正式批次7a38f00a4f214f9097b8fad2437e0d50九个首次位置已完成，7/9：包裹3/3、
预约3/3、目录1/3；24模型调用、132,658已知Token、0未知。目录第二轮把已知缺账号
问题错误归到另一个目录，暂停了两项可执行检查；第三轮把数值越界编码为字符串，
对应部分受控等待。首次失败、未执行项和旧成绩不修改。
v10完整离线因这些核心问题需修正而显式中断：1978收集ID中1185条报告已产生，793条
尚无报告；不记为完整通过。中断前原源码d1cb0c09/898文件与两份ZIP逐项核对一致。
218文件及2ZIP的配置密钥和隔离凭据字节检查无命中，非穷尽审计。前端v17为56通过，
类型、构建通过；离线网页v17为12通过、2项显式真实调用跳过。中断与所有权核对另存。

v11把未知预期归属放到需求理解阶段，问题须引用用户来源并绑定接口，权限问题还须指定
已配置的访问身份和403/404选项。后续设计只引用这些问题，不能转移归属或创设已确认
规则。需求可见已配置身份，执行器仍仅使用已授权身份策略；已有正常规则的身份不重复
当作未知权限。确认问题沿用标准持久化编号和项目版本校验，保存规则本身不发HTTP。
越界值按文档类型输出，独立校验继续拒绝字符串冒充数值。旧输入依据限同接口、同字段、
同值；未回答的输入选择持续等待，不能因下一次模型省略问题而使用默认值。

实际网页开发10714425245f48afa3c5b1447084f81d通过：先问标题二选一，选择后保留周二
及座位[3,6]，owner登录/新建/读回/删除；具体补问reader的403/404；网页确认403后，
另一自然表达创建周一新预约并复用规则，reader实际403，最后删除。三阶段6调用、
32,038已知Token、9HTTP，未确认前reader0HTTP，最后无重复问题。相关47项回归及Ruff
通过。此前首次失败仍保留：问题编号不符合确认接口、把访问身份错选为owner、补充值
引用了未验证旧段落，以及一次验收脚本将嵌套slot写成顶层字段；不追改为成功。
其他v11开发目录709a3d8e2c9541709ca38c572062f6c7通过四个精确异常和两个未知问题，
包裹10cf77b834484fcbb34f215ddcceeb2e通过嵌套CRUD及三异常；默认空重点目录任务
04724e5b9b0a4b3d9abb8a46d13ec0ab为8调用、98,478已知Token、64HTTP，通过刷新、
保存、重启0模型复测和配置变化失效。这些为各自开发时源码证据，不替代本次冻结验收。

v11另备未用于调试的新任务：包裹完整CRUD及三个异常；预约标题选择、上下文补充与
权限确认；48接口目录四个精确异常、未知items业务预期、缺账号和预置故障。17项文档
字段条件已离线核对，预期独立于产品上下文。下一步完整离线和三轮九位置首次网页验收。
前端v18共56通过，类型检查与构建通过；产物index-CHFFwc9A.js。
Goal仍未完成，旧v1-v10失败、未知用量、归档和分母全部保留，不重新计分。

## 第九版完整记录与第十版校验修正（2026-10-30）

正式v9批次c9544a48a20f4ce58c0aeb574a03bfe0九个首次位置完成，7/9：包裹2/3、预约3/3、
目录2/3；23模型调用、143,568已知Token、0未知。首轮包裹在三个异常场景中增加了没有数据
依赖的成功创建，虽执行断言通过仍不满足用户范围；首轮目录将下界值错选为类型检查后，
局部挂起误删同接口其他异常能力，设计构造中断。两次首次失败和未执行项保留，不重计分。
完整离线v9为1960通过、15跳过、0失败，1975测试ID逐项对账；3428.741秒。
源码d67a2297/896文件及两份ZIP逐项一致，原进程已终态。210文件及2份ZIP的配置密钥和
隔离凭据字节检查无命中，不声称穷尽所有敏感信息。离线网页v16为12通过、2显式跳过。

v10明确异常场景只能准备检查实际消费的数据，必要登录和同来源清理继续支持；模型输出
结构也按已批准依赖收窄before/after候选，独立校验拒绝无关写入，不修复返回的计划。
同接口一个异常值挂起时，其他明确获准检查继续保留。范围阶段同时看到文档字段类型和
边界，区分数值越界与类型错误；原约束、断言和任务预算不变。

针对性后端52通过，补充字段依据后61通过，Ruff和类型检查通过。实际新网页开发：
包裹ad835ed949b744f3a044d0ee2f5ac525为2模型/10,777已知Token/9HTTP，完整嵌套CRUD与
3项异常检查通过；目录684b87a1a8264bd1b47426890d3d56b7为2模型/11,088已知Token/4HTTP，
同接口一项异常值未授权而等待，正常、另一异常和故障复核继续，保存、重启后0模型复测与
配置变化失效通过。新取消任务45602a32de6c4fbba7e17e0499023f6d通过：重复点击、首次写入
后停止、重启和重复提交不新增写入；故意保留的一件隔离数据不自动重放清理。
第十版另备未用于调试的新任务与独立预期，17文档条件已核对，尚未开始正式调用。
下一步冻结后完整离线、三轮首次网页验收及交付审计；Goal仍未完成。

## 第九版冻结前检查点（2026-10-29）

新包裹开发网页任务80882fef24b540298b6185489792363b完整通过：2模型、14,837已知Token、
9HTTP；动态同资源创建/读回/完整替换/局部改名/再读/清理，以及三个受控异常检查，
明确错误字符串nickel_amount原样发送。此前漏选已批准长度规则而等待的任务保留；
范围设计现在同时看到已批准拒绝状态及长度边界的含义，未由程序补造模型选择。

默认空重点开发网页任务b794e84ac5114fbb9379c3e51c447858通过：8组、8模型、102,026已知Token、
64HTTP，完整文档48接口，实际请求45个就绪接口、63场景完整执行，62符合规则、1发现预置
故障。缺账号与2个暂不支持接口仍保留；部分异常场景因预算未覆盖，未声称全部业务正确。
刷新、桌面/390px手机无横向溢出、保存、重启后0模型复测、配置变化失效完成。
此开发任务在本次范围提示元数据小改前启动，不当作随后正式冻结源码的全量证明。

当前前端v16全部56通过，类型检查、构建通过；最新关键后端38通过，Ruff通过。
新正式v9任务/独立预期尚未调用，三项目17项文档条件已核对。接下来保持源码不变，
并行完成本版全部离线收集测试、正式九首次位置三轮网页验收和完整离线浏览器检查。
旧失败、未知用量与历史版本继续保留；Goal尚未完成。

## 接手接口测试：第八版完整记录与第九版修正（2026-10-29）

v8完整离线实际完成1938通过、15跳过、0失败/3494.267秒，1953个收集测试ID逐项对账。
源码5df8204a/893文件，四批顺序检查与正式验收的源码和ZIP逐文件一致。正式v8九个首次位置
8/9；24模型调用、187,181已知Token、0未知。包裹第一轮重复准备资源被拒绝、0HTTP；
其他八位置通过。原始记录位于acceptance-v8/965a9d4ab5b74d859befe53e5993941e。
这些结果只代表v8冻结源码，不替代当前修改后的完整回归。

后来新开发任务发现指定错误字符串被替换成默认值，严格要求未满足；另存explicit-value-audit，
旧正式成绩不变。v9增加显式、默认关闭的同字段同类约束异常值变化授权；保留用户原值，
独立核对偏差集合、边界方向、出站值和原断言，凭据预检查、旧配置不扩权。未授权值只暂停
相关异常检查，独立正常和故障检查仍执行。旧固定计划的默认序列化保持不变。

已有待补问题现采用服务器所属问题引用，不能被模型改挂到其他接口，也不重复发布。
结果页刷新先读取指定任务，保存列表显示场景标题。开发目录新任务c54b6d6ab8ea4bcbb7eaee638adf79e7
实际通过：2模型、18,063已知Token、5HTTP，两个指定字符串原样422，缺账号补问、故障证据、
保存精确负例、重启后0模型复测及配置失效。此前一次复测取证脚本缺查询字段而失败，原件
保留；隔离目录目标现仅记录limit/active/order，身份及其他参数不记录。

包裹新开发任务设计前达到单次60,000输入上界，0HTTP，记录保留；收窄为本轮明确要求的
异常规则，未提高预算、未改变注册表或断言。关联35通过、目标与补问20通过，Ruff通过。
包裹新任务和默认空重点48接口任务正在验证。第九版新任务及独立预期已提前写好，
17项文档条件通过，尚未进入正式排期；需要冻结后重新完成全量离线及三轮网页验收。
Goal仍进行中，未宣称广泛泛化、独立人审或节时收益。

## 接手接口测试：第八版结构校验与中断归档（2026-10-29）

v7实际完成前五个位置：3通过、2失败；第六个中断，三个未开始。20:36直接核对原会话句柄
失效、无python/node原进程、实验服务端口关闭，停止原因未确认。原始结果与数据库保留，
截至停止记录104,640已知Token、0待定或未知；未续跑旧位置。全量v7只到18%、未产生XML，
明确记为中断，不计通过。完整离线网页v14另已完成12通过、2显式真实模型跳过/4.4min。

v7首次记录暴露两个根因：范围数组可重复同一接口；不同普通场景可重复创建输入完全相同的
资源。v8采用全部接口为唯一键、未选项为null的闭合范围表，重复JSON键仍拒绝，不去重修复。
不同普通场景重复相同身份和输入的新建资源时，整组设计在HTTP前拒绝；允许不同输入的合法
变体、重复登录和受控异常测试的隔离准备。关联47通过，补充核心25通过，Ruff通过。

新开发网页包裹通过：2模型、20,214已知Token、9HTTP；预约含网页确认与补充任务通过，
后半2模型、11,357已知Token、5HTTP。48接口默认空重点另在验证，原结果均保留。
v8另备未调试的新任务和独立预期，三项目17项文档前置条件通过，未进入正式调用排期。
为保留长回归检查点，将当前完整离线的全部收集测试分四批顺序执行；预记录全部测试ID，
结束逐项核对覆盖、源码哈希与全部终态，缺一批都不能算全量通过。验收范围不减少。

## 接手接口测试：第七版冻结准备（2026-10-29）

第六版九个首次位置为1/9，11次模型调用、55,516已知Token、0未知；原始结果、失败与
未执行项全部保留。第三轮三个项目在接入时达到旧开发工作区100项目上限，未进入模型执行。
新批次使用独立持久化工作区，旧数据及100项目边界保留，容量报错改为准确说明。

查明一次新开发任务的失败来自把运行时资源ID当成用户字面输入：现将两类字段结构分开。
明确指定已有资源却缺少获准数据来源时，只暂停相关依赖，保留用户值，不替换为新建资源。
范围选择必须逐项说明不可用接口的去向，缺账号不再被静默遗漏；默认开始也主动列出缺失信息。
设计补问必须指向本组接口，已确认规则与接口各自文档不应重复补问。

新开发网页证据：包裹2模型/16,272 Token/9HTTP；预约两阶段4模型/18,350 Token/9HTTP；
目录2模型/15,427 Token/16HTTP，含4/4异常检查、缺账号补问、真实状态故障、保存与重启后
0模型复测及配置变化失效。默认空重点另一次实际执行8组、43接口、62场景，缺账号问答已出现，
但额外询问已记载的响应结构导致严格验收失败；原件保留，补充设计约束后不重计分。
当前产品快检50通过；关键输入/设计/参考条件39通过，三个新项目17项文档条件核查通过。
旧完整离线1927通过只代表第六版冻结源码，不能代替修改后当前版本的全量回归。

第七版预先固定新任务、独立预期和九个首次位置；下一步冻结源码、完成当前全量离线及
三轮真实网页验收，不修改或重试旧排期。Goal仍进行中。

## 接手接口测试：完成本轮全量离线，准备第六版新三轮（2026-10-29）

完整离线v6实际完成：1927通过、15跳过、0失败，3151.47秒。源码01d7bb56/887文件，
与运行前冻结记录及ZIP逐文件一致；15跳过为14项Windows/POSIX或链接权限限制、1项未安装
可选Schemathesis，不计通过。本轮原始XML及结果摘要位于runs/testing-colleague。

正式v5九个首次位置完整保留：4/9，包裹2/3、预约2/3、目录0/3；20模型、157,326已知Token，
本批全部已知，历史未知继续保留。三个目录在重启复测POST之后读取CDP响应正文失败，复测
未完整取证，配置变更步骤未执行；第三轮包裹重复范围被拒绝，预约范围格式被拒绝，两者0HTTP。
不重计分，不重放原任务。排期源码及ZIP已核对不变。

随后仅修改范围提示，明确范围是不同接口的集合、重复读取由设计步骤安排，重复项仍拒绝。
已核对除FOCUS_PROMPT文本外所有Python后端AST与全量版本相同；11关联通过。历史目录
冷加载时不再显露内部编号，普通接入的其他配置折叠；54完整前端通过，类型与构建通过。
固定复测验收改为从网页正常跳转的任务地址等待真实结果，不再竞争读取已导航的响应正文。

离线网页v12为11通过、1报告展示标题等待失败、2明确跳过；原件保留。补充诊断后单项通过，
暂未确定原失败原因，未放宽断言；新完整v13为12通过、2明确跳过/4.3min。
第六版新任务和独立预期已经准备，
三个项目17项文档条件离线通过，尚未用于真实模型或调试。接下来冻结新源码完成三轮首次
正常网页验收、启动及操作材料交付；Goal仍未完成。

## 接手接口测试：第五版新任务预备与参考条件核查（2026-10-29）

v4原分数5/9保持不变。随后核查发现：目录文档只有7和31声明order，v4错误要求12和38
携带order，三次目录验收存在参考条件错误；此前部分开发任务也有同类错误。不能据此断言
产品未支持文档内的order，也不修改文档或重计旧分。新增离线参考条件检查，核对完整接口
分母、字段/嵌套路径、文档状态及有效/无效值；v5三个新任务的17项字段条件已通过，0模型。

第五版范围格式采用按接口归属的选择条目，来源文本使用封闭引用，保留所有接口分母及
独立来源/输入/权限检查。明确请求的异常检查必须逐项进入方案、按实际HTTP证据计数，且
不能在普通场景和强制场景重复计划。同一来源在设计上下文只携带一次，不提高原调用预算。
先前遗漏异常、字段定位拒绝、服务启动失败、预算拒绝与重复计划的原件全部保留。

新的预约网页681976通过：首次owner创建/读取/清理并补问reader权限，确认403后的新任务
复用规则，精确保留标题、日期与座位顺序；共4模型/22,832已知Token/8HTTP。包裹网页
1f278e完成PUT先于PATCH、嵌套输入与3受控负例，但当次重复列出3负例，12HTTP，原件
保留；现已增加生成格式及独立拒绝重复检查。关联41通过，前一关联65通过，Ruff通过；
完整前端54通过/67.25s，类型检查及构建通过。新正式v5尚未调用模型，Goal仍未完成。

下一准确步骤：核对当前48接口开发网页与完整离线网页结果，冻结v5源码和新任务，完成
三项目三轮首次真实验收；再在稳定源码运行新的完整离线回归及交付审计。此前完整离线
1901通过属于旧v3，v4/v5中断不计通过，不代替当前结果。

## 接手接口测试：第四版正式结果保留，补齐场景约束（2026-10-28）

v4三项目三轮的九个首次位置均完成记录：5通过、4失败；包裹2/3、预约3/3、目录0/3。
21次真实ecnu-max调用、150,399已知Token，该批次全部已知；历史未知继续保留。
源码fef3fe08/879文件在全排期保持不变，ZIP逐项核对；原条件和分数不改写。
目录三次在范围输入的字段定位校验处拒绝，均未发送业务HTTP；没有原始模型输出，不猜具体
字段错误。包裹首轮正常生命周期正确，但漏掉要求的三类异常参数测试，方案却被标完成。
全量离线v5因此在未完成时中止，原归档保留，不记完整通过。
下一准确步骤：简化模型输入槽定位；提取有原文依据的已批准异常检查，并独立约束每项进入
方案与真实执行计数，再准备新版本和未调试的新三轮。Goal仍未完成。

## 接手接口测试：第四版稳定检查点（2026-10-28）

后续稳定检查：新48接口默认轮网页通过，8模型/113,631已知Token/64HTTP，实际42/48接口、
58完整场景、57检查通过、1个文档状态故障；未测接口和场景保留，任务未标全部完成。
保存后重启固定复测1HTTP/0模型通过，配置变化后禁用通过。当前完整离线网页v10为
12通过、2明确跳过/5.0min。新的取消检查暴露结果页等目录加载的问题，完整离线v4在未结束
时中止并归档，不记完整通过。解除前端加载依赖后，取消/重启/重复提交新网页通过，
任务页9组件通过、完整前端53通过/38.01s，类型/构建/Ruff通过。
现冻结稳定实现，重新运行全量离线v5及未使用的新v4正式三轮；期间只写忽略的验收产物。

第四版增加有原文依据的输入选项、相关依赖局部暂停、连续对话输入复用；遗漏说明可引用
保存的真实旧请求，不能引用未选接口或不存在的原文。权限补问生成格式同时约束现有身份、
只读接口及403/404，独立校验保留。取消、中断或前序失败造成的未发送请求准确说明原因。
缓存发布和读取受并发保护，重编译仍核对完整摘要；只读目录与历史使用现有Web工作线程，
避免冷加载阻塞其他网页请求。

新标题待选网页完整通过：6次真实ecnu-max调用、26,602已知Token、21次本地HTTP；
先补输入，后补权限，确认403后的任务复用规则并完成清理。新包裹网页通过：2调用、
21,521已知Token、9次HTTP，包含嵌套输入、动态依赖、PATCH/PUT与3受控负例。
此前两个补问后设计失败和一个预设必须补问的开发检查失败保留；后者实际名称正确。
48接口首次默认轮8调用/113,188已知Token/64HTTP，一组无效权限问题未执行，重启后固定复测
提交等待超时，原失败保留。只读测量60项目冷目录约10秒、热目录约0.12秒，已针对修正；
新的默认轮正在验收，不补记旧轮通过。

完整前端52通过/43.60s，类型/构建通过；完整离线网页v9为12通过、2明确跳过/5.3min。
缓存并发、慢目录不阻塞健康/会话、权限与任务服务等关联49通过/141.78s，Ruff通过。
新v4任务及预期已预先确定，尚未用于调试或执行。接下来冻结源码，运行当前全量离线回归、
完整网页v10和v4三轮首次真实验收。Goal仍未完成；全量1901通过属于上一冻结版本。

## 接手接口测试：第三版验收完成，继续修正输入歧义（2026-10-28）

第三版冻结源码 e1ebd3ca 的完整离线回归为1901通过、15跳过、0失败/2158.22s；
15跳过包含14项平台/权限限制和1项未安装的可选工具，不记为通过。
随后正常网页三轮首次验收为1/9通过、8未通过：23次真实模型调用，88,393已知Token，
另4次用量未知，总量无法确定。三次包裹设计超时；三次预约流程执行了，但名称解释与预期
不符；48接口项目一次通过、一次范围格式失败、一次设计超时。原预期、首次结果、未知用量和
源码归档全部保留。未改断言、未重放写请求、未重计分。Goal尚未完成。

同一已配置服务的ecnu-max独立开发任务完成网页步骤（4调用/22,782已知Token/9次HTTP），
但名称边界仍存在歧义，因此不能作为完整语义验收通过。当前增加具体输入选项补问，暂停
相关依赖并继续独立测试；同时修正取消或前序失败后“未测试原因”错误。设计调用改为一次
120秒上限，任务总预算不变；结构格式仅删去不可达定义，不放宽执行校验。
下一准确步骤：针对校验及网页复验，再准备未调试的新任务与新版三轮验收。

## 接手接口测试：稳定检查后进入全量离线与第三版三轮（2026-10-28）

当前完整前端51通过/155.79s，类型检查和构建通过；完整离线浏览器v8为12通过、2项真实模型
明确跳过/7.2min。此前v4的两项失败和v5/v6针对失败均保留，不补记通过。
执行中的任务状态不再提前读取尚不能保存的资产，完成后仍检查项目版本和导出资格，2项通过。
接入网页针对完整流程通过；任务等待使用实际终态且有上限，原结果、覆盖和固定复测断言保留。
输入原文/取值约束、受控负例、指定已有资源不得改用新资源等当前关联13项通过/27.00s；
之前完整关联36通过、身份清单8通过也保留。设计模型一次90秒未知调用已独立记录授权例外。
三个正式v3新任务和预期已提前准备，未用于调试、尚未执行。现在保持源码和文档不变，
先运行当前实现的完整离线回归，再执行v3三轮正常网页真实模型；结果只写忽略的runs目录。
Goal仍未完成。旧版1887离线通过、v1正式5/9和v2正式1/9不能替代当前新验证。

## 接手接口测试：第二版首次验收完成记录，继续修正（2026-10-28）

第二版九个位置均已有记录，1通过、8未通过，其中包含一次启动失败和一次验收过程被中断；
中断位置已有首次任务结果，保留原件，没有重放或补记通过。16次真实模型共82,821已知Token，
仅该版全部已知；历史未知记录仍保留。冻结源码、ZIP、首次结果、日志和统计均在
`runs/testing-colleague/acceptance-v2/07647c82e6d541c68de61c82747e19a5`。
预约三次均改写用户指定中文名称；两次包裹任务把用户排除的服务检查记成未完成，
一次还重复询问已有批准的422预期。第三轮目录的一次边界HTTP为基础设施错误，原证据保留。
正在增加有原文依据的输入提取、生成前取值约束和独立方案检查；遗漏必须关联选定接口及本次
原文。关联离线首轮32通过、1个测试上下文字段缺失失败保留；后续36通过，整轮输入针对1通过。
新预约开发网页通过：4次模型/17,451已知Token/20次HTTP，中文名称和座位顺序正确，
网页确认403后复用规则并完成清理。新包裹开发网页也通过：2模型/16,665已知Token/9次HTTP，
嵌套值、两类更新和3负例正确，不再重复确认422或误记排除项。
48接口开发首次在输入类型检查被拒绝，1模型/10,112已知Token/0HTTP；生成前类型约束与
相同字段索引合并后范围理解通过（7,885已知Token），设计90秒超时、另1未知、0HTTP；
按本Goal授权单独记录例外，原未知保留，未重试该任务。中文数字相关4通过，身份清单8通过。
最新完整离线浏览器10通过、2失败、2跳过，失败为任务执行尚未结束时等待超时；后台后来
4步流程及19场景/102断言均通过，原浏览器失败不改。现改为等待实际终态后保留原断言，
正在针对复验，随后重跑完整浏览器。全部开发结果不能作为尚未运行的v3正式成绩。
下一准确步骤：开发网页验证改动，再准备未调试的新v3三轮，稳定后运行全量离线与完整浏览器。
Goal未完成，不以首版5/9、旧版1887离线通过或局部开发通过代替新验收。

## 接手接口测试：新版进入稳定验收（2026-10-27）

新开发网页已验证双身份补问、确认403后复用与同资源清理：4模型 / 12,416已知Token / 8请求。
48接口新开发网页也通过：2模型 / 12,045已知Token；保存后重启无模型复测、配置变更禁用通过。
未就绪接口具体补问，HTTP200内容故障保留失败；没有把完整文档请求覆盖当成全部场景覆盖。
新增选定清理依赖的执行前保护，修正保存项名称和会话不依赖全目录读取。
关联后端35通过，完整前端51通过，加载提示针对8通过，类型/构建与Ruff通过。
第一版正式5/9及旧版完整离线1887通过、15跳过保留；不能替代新实现验收。
现在冻结实现，依次运行完整离线浏览器、未调试新任务v2三轮及稳定全量离线。
Goal仍未完成，真实证据与所有失败见 [开发记录](testing-colleague-development.md)。

## 接手接口测试：首版正式验收后继续修正（2026-10-27）

第一版正式网页三轮为 **5/9**，4个失败和完整源码归档保留，不重计分。
15次真实调用 / 75,812已知Token，仅该版全部已知；Goal历史未知仍保留。
稳定旧版全量离线v2为1887通过、15跳过，后续核心改动尚需新版完整回归。
已调整范围选择的结构约束、未就绪接口具体补问、完整场景计数和常用文档字段选择。
最新预约开发网页范围/补问通过，但资源生命周期拆分和补充登录遗漏导致整体验收失败；
失败已保留，正在修正并进行新开发验证。新v2三条任务已预先确定，尚未执行。
下一准确步骤：验证同一资源的登录/创建/读取/清理与双身份补充，再冻结新版执行完整检查及新三轮。
详见 [开发记录](testing-colleague-development.md)。Goal未完成。

## 接手接口测试：最终验收准备（2026-10-27，进行中）

进入稳定验收前：完整前端49项通过，类型/构建通过；最新完整离线浏览器12通过、2明确跳过。
取消/重启/重复提交的真实网页检查已通过，同一任务未重发HTTP或模型调用。
新增补充需求的真实覆盖上下文和输入支持边界，相关27项通过。
48接口默认整轮新记录前3组执行后遇第4次模型90秒超时；保留28,988已知Token和另1未知，
剩余组未执行。已按本Goal后续明确授权记录例外，原始未知不改。现在冻结源码和文档运行
完整离线与另备的新任务三轮，结果仍待实际核验，Goal未完成。

完整接口清单、真实模型范围理解与方案设计、原执行器、持久规则和受支持只读复测已经接通。
新真实网页开发任务两次模型报告11,817 Token，11场景全部执行，发现一个HTTP200内容故障，
另10场景通过；完整接口分母48、本次请求3接口，未外推为全部项目通过。
重启后的保存列表加载问题已修正；网页取消已保留实际写入证据，完整重复提交检查正在继续。
状态缓存/隔离目标/清单/取消相关25项通过，最新完整前端正在复核。
三个隔离样例和产品启动器已实际启动并只读核验。新任务预期和三轮顺序已准备，尚未执行。
全量离线v1的6个失败仍保留；稳定版本全量、完整浏览器和最终三轮均不能由局部通过替代。
用户已明确允许本Goal后续未知用量继续，原未知项和超时保留，只汇总已知Token，不估算总量。
详见 [本轮开发记录](testing-colleague-development.md)及 [使用说明](testing-colleague-guide.md)。
下一准确步骤：完成取消/重复/变更和最新大清单网页开发核验，冻结源码后跑完整离线与新任务三轮。

## 开发检查与重复工作提速（2026-10-26）

用户要求减少每次测试和 Goal 的等待。读取本轮全量报告确认：1871 项共 3351.924 秒，
含 6 失败、15 跳过，原记录保留；耗时主要集中在历史评测及归档完整流程。
新增 [开发快检](development-checks.md)及 scripts/check_dev.py，按 product/contracts/tasks
列明范围，一次启动 pytest 并保存耗时报告。默认全量收集与最终三个项目三轮真实验收不缩减；
Goal 增补日常相关检查、稳定版本集中完整验证的节奏。

契约加载增加最多 16 份按实际字节和解析模式区分的成功结果缓存，返回独立副本，
变更和失败仍校验；执行权限、身份和结果不缓存。任务日志将同次操作的身份核对与读写放在
同一连接，保留状态/版本冲突和所有者边界，并索引按任务读取的事件。
同一微测量中，40 次重复解析 0.5231→0.0044 秒，40 轮日志操作 4.0313→2.3380 秒。
仅代表这两类重复工作，不代表完整任务、模型等待或整个 Goal 提速比例。

实际验证：产品快检 41 passed/41.05 秒，含 Ruff 总耗时 47.8 秒；契约与输入边界
71 passed/7.93 秒；原任务服务、接入与工作流 62 passed/141.71 秒。全仓 Ruff 和
git diff --check 通过。用量、配置变更、固定复测与取消等已有回归继续通过。
受限环境首次性能分析无结果已中断，正常进程的同用例分析通过；同用例的并发分析耗时波动，
未据此报告端到端加速。测量和原文件快照在忽略的 runs/performance。
本次无真实模型调用、业务网络或 Git 写操作；未重跑全量和浏览器验收。
测试同事 Goal 仍在进行，本次仅完成提速范围，不将其标为产品整体完成。

## 接手接口测试 Goal：双身份与稳定验证修正（2026-10-26，继续实施）

预约项目已通过普通网页完成真实模型设计、登录、嵌套新建、权限补问、网页确认 403、
新任务复用规则、另一身份读取被拒与清理。通过记录两次模型共 10,601 Token、9 个实际任务请求；
此前定位失败、问题结构缺失、历史背景冲突、跨场景依赖拒绝全部保留，不重计历史成绩。
当前需求与历史请求分开保存，业务说明可持久复用；模型文本不会授予新权限或新断言。

目录项目网页清单完整 48 个接口：45 可测、1 缺身份、2 暂不支持。
一次模型已知用量但本地连接/观察超时，一次模型超时用量未知，均未作为通过。
未知后已停止后续调用；用户明确只对此次放行，追加独立例外、保留原 UNKNOWN 和空总量，
下一次未知仍停止。详见 [开发记录](testing-colleague-development.md)。新大项目分组验收继续运行。

新增运行配置缓存按真实记录、授权与凭据变化失效；副本隔离，保留每请求版本防护。
失败是否完成执行与检查是否通过分开，局部账号缺失不阻塞其他已授权测试。
补充常见格式、嵌套数组编辑和手机结果优先布局；写场景固定复测仍因生命周期控制不足而关闭。

全量离线 v1 为 **1850 passed / 6 failed / 15 skipped**，不称通过。
两项实际问题已修正；另四项由持续修改触发源码冻结保护，后续完整验证必须保持源码不变。
修正后预算/登录目录/单次例外针对性 22 passed；前端 48 passed，类型与构建通过。
最终新任务的三轮真实验收、稳定全量、真实固定复测/重启、取消等证据和逐项交付审计仍未完成。
本轮启动脚本与操作说明已写入，尚待实际核验；Goal 保持进行中。

## 接手接口测试 Goal：首次真实网页开发链路通过（2026-10-26，继续实施）

普通网页已接入新的模型设计任务链路；模型只提出场景，原 Workflow/Executor 独立校验与执行。
新增持久上下文、调用前用量日志、未知用量跨重启停止、通过方案快照、具体权限补问和版本绑定确认。
模型设计模式单独标识，不把模型自身方案当作独立意图证明；实际请求、规则、响应检查与遗漏分开呈现。
失败 GET 可在预算内做一次同身份/同资源只读复核，原失败不改；写请求不会因此重发。

首次正常网页开发验收实际 **1 次 ecnu-plus / 13,646 Token / 6 次业务回环 HTTP**，
3 场景符合已有规则：嵌套输入创建→读取→更新→删除，及上下边界两个受控 422 负例。
文档分母 6、实际请求接口 4，未用“通过”掩盖其余接口。刷新和桌面/390px 截图实际检查；
Playwright 1 passed/43.1s，原始首次记录保留。详见 [开发验收记录](testing-colleague-development.md)。

稳定相关后端 121 passed/108.25s；此后新增预检 21 passed/18.36s、共享登录及相关 22 passed/23.20s。
全部前端 47 passed/19.08s，当前类型/构建通过。完整离线 E2E 正在跑；全量 pytest、
最终三个新项目和未调试任务的三轮真实验收尚未完成。模型英文标题与接口别名示例已修订，需新真实证据。
下一准确步骤：完成离线浏览器回归，继续预约双身份/补问及 48 接口项目；补齐安全复测与最终冻结验收。
Goal 保持进行中，不将本次自建目标通过外推为广泛泛化、用户实际业务、独立人审或人工节时。

## 接手接口测试 Goal：清单与模型设计检查点（2026-10-26，实施中）

新授权与完整验收范围见 [Goal](testing-colleague-goal.md)，保留此前未提交接入工作与历史证据。
移除通用接入和 GoalCatalog 的 30 接口限制；文档全量分母、就绪/缺信息/未授权/不支持清单与下一步已实现。
新增嵌套对象/数组的有界建议与普通字段编辑、OpenAPI response links 依赖建议；集中采用建议、分页查看。
辅助接入只激活就绪接口，不让局部缺账号/资源/写授权挡住独立可测接口。原手动配置保持严格校验。

新增分组模型设计适配器，复用原有无重试、脱敏、真实用量传输；每组最多六个主接口并补齐依赖与登录闭包。
模型提出方案和具体问题，现有 Executor 独立校验；新增显式批准的文档 400/422 参数负例能力与只读身份规则，
不关闭全局请求验证。该设计适配器仍在接入网页任务服务，尚无本轮真实模型或 HTTP 验收，不能称产品完成。

本轮实际检查：后端首次 7 passed/10.80s；加入设计与负例后 11 passed/4.61s（1 项导入类收集提醒待清理）。
前端清单/嵌套表单/接入 7 tests passed/21.99s，typecheck 通过。Ruff 与差异检查已运行，长行已修正。
受限环境首次新增测试语法错误已修复；随后 Windows asyncio 内部管道停滞的尝试已中断，正常本机环境验证通过。
下一准确步骤：将模型设计接入普通网页任务、持久保存上下文/模型用量状态与可复测计划，再做真实执行和结果页。
最终三个新项目、独立新任务三轮真实模型网页验收、全量离线与完整 E2E 均未执行；Goal 保持进行中。

## 用户直接可用流程已准备（2026-10-26）

用户要求“给我一个直接可用的流程，东西都给我准备好”。只在忽略的runs/ready-workflow准备
持续运行的只读商品HTTP服务、真实生成的OpenAPI、启动脚本、操作说明、固定导出和截图。
商品服务18024已启动；正常产品18014经实际浏览器完成新项目登记web_32aed3cacea94b8396df635e，
配置列表→$.items[0].id→详情及原HTTP200/状态字段断言，无内置业务适配器或模拟规划器。

首次完整真实任务f332630847f343d2ad3aefeab5c86ab2：ecnu-plus 1次、1170 Token、实际2请求PASS。
报告4285c3e076e047e19616b08a5ab962f4；随后导出保存，网页固定复测报告2a585e6b569b40e1983d5053201ffc5d
另2请求PASS、模型0，task_satisfied不冒充自然语言成功。目标为自建公开数据服务，非用户实际业务联调。
准备服务的针对性pytest 1 passed/4.17s，Ruff通过；没有修改产品核心或历史冻结数据。
浏览器已留在新的独立提交页面，项目已选、需求已填、“开始测试”可用，未再次触发生成。
本轮没有commit/push或branch/worktree。材料和截图在runs/ready-workflow，实际准备收据另存。

## 通用接入与真实模型产品入口（2026-10-26）

用户要求脱离默认模拟和固定样例，并选择先完成通用接入、之后自行提供实际环境；随后明确批准所有真实模型调用。
默认启动现使用已有真实模型配置和授权HTTP目标，不可用时阻断，不自动回退模拟；演示显式-Demo且数据分开。
通用文档通过表单选择操作、确认输入/状态/字段检查、配置身份别名与资源来源，建立自身Policy/Goal配置，
不再要求匹配工单或课程契约。原计划、权限、意图、依赖、预算和断言门禁保留；凭据不进入模型上下文。

新文档正常网页路径的首次真实生成完成：ecnu-plus 1次，输入1008/输出189/总1197 Token全已知，
两步实际本机HTTP请求PASS且task_satisfied=true；无模型重试。保存后独立只读固定复测另2请求PASS、
模型0、task_satisfied=null。目标为自建隔离只读服务，不冒充用户实际业务、独立人审或广泛泛化。
首次批准审查拒绝、Windows文件匹配错误、两次表单预检失败（均0生成）完整保留；修正后独立接入预检通过。
收据及桌面/390px截图已核对，见[交付记录](product-intake-delivery.md)。

关联后端70 passed/155.21s；凭据和配置收尾12 passed/57.75s；前端43项及类型/构建通过。
完整离线浏览器12 passed/5.7m，真实生成测试默认跳过1项；另显式真实浏览器1 passed/27.7s。
最后仅修订成功结论说明、通用示例和固定复测文案；相应最终检查在交付记录补充。
最终登录/凭据关联14 passed/64.68s；当前构建的接入预检1 passed/11.7s、生成和HTTP均0。
前端最终43项通过后修正测试类型参数，类型/构建、Ruff/diff通过；没有追加真实模型调用。
最终修正后的前端43项再次通过/18.25s，新交付文档链接0缺失。
旧18012服务实际为模拟；保留原进程，在18014启动新版并核对CONFIGURED_MODEL、授权HTTP目标与通用接入开启。
Ruff与diff检查通过；没有重复原40分钟全量pytest，不使用旧1815项结果代替本轮。

历史9/18、9/15、3/6、85/105和原归档不改，现有未提交接入工作保留，无commit/push/branch/worktree。
下一步由用户填写实际隔离环境联调；当前普通标量JSON/路径/查询、Bearer/登录、明确依赖及字段断言可配置，
复杂输入/上传/轮询/任意业务语义仍有限制。写入和登录的真实固定复测仅导出，网页仅开放只读复测。
[启动及操作](product-intake-guide.md)。

## 网页接入 Goal：工程闭环完成（2026-10-25）

2026-10-26最终交付复核：启动脚本正常，跨日项目登记仍可读；当前有效会话实际完成4步流程并保存，
固定再运行PASS/4请求/0模型。最终固定资产说明由实际浏览器读取核实；未改后端或业务断言。
本次截图接口不可用，沿用已校验的10月25日桌面/手机截图，另保存最终页面文字证据。

项目接入、测试助手、测试记录已连通：表单新建独立项目身份，SQLite保存文档/版本/真实确认来源，
缺授权或账号保留进度；复用原规划与执行门禁，显示实际事件、结论依据、完整分母和未完成原因。
两业务域、单接口/跨接口/项目范围、取消/重复/配置变化、导出及模型禁用固定再运行均有浏览器证据。
新建项目201、刷新与实际服务重启后的读取已验证，不以旧登记替代网页新建。

最终稳定全量：**1815 passed、15 skipped / 2469.72s**，0失败；新接入7例全部执行。
跳过为10项符号链接权限、4项POSIX语义和1项主环境未安装的可选Schemathesis。
全量结束时核对源码摘要与开始后保存的稳定快照一致；此前编辑期间中断的尝试不计通过。
先前57项冻结审计中的超时失败已在稳定全量通过，原失败归档仍保留，未改变断言。
完整浏览器12 passed/5.9分钟；下载出的原固定pytest模板另1 passed/6.81s，模型入口禁用。
前端最终仅修正固定测试记录的导出说明，42测试及typecheck/build再次通过；后端源码未再修改。
Ruff及git diff --check通过。未运行远端CI，未commit/push、branch/worktree，真实模型0。

[使用说明](web-intake-guide.md)、[完整验收及限制](web-intake-acceptance.md)。
证据目录为runs/web-intake-delivery，含新建/重启收据、桌面与手机截图、下载包及测试报告。
新业务映射仍需服务端接入；会话仍为一小时，未保存的导出上下文不跨重启。
工程Mock闭环完成；真实模型质量改善、独立人审、用户满意度与时间收益均未验证。
历史完整9/18、足额9/15、项目3/6、批准负例85/105及质量目标未达结论保持冻结。
下一准确里程碑：真实使用者独立走一遍支持范围内的接入/测试/保存流程，记录可用性问题；不重开旧付费排期。

## 网页接入 Goal：现状核查与实施中（2026-10-24）

2026-10-25收尾检查点：持久化接入、三处页面、真实任务进度与结果、固定测试保存/独立运行均已实现。
完整浏览器12 passed/5.9分钟，前端42测试、typecheck/build通过；桌面及390px截图已核对。
真实专用服务重启后读回新建项目/历史/资产，模型禁用固定运行PASS；两业务域与三种范围实际执行。
后端相关扩大回归165 passed/3 skipped。冻结相关57项中56通过，一项在编辑期间被
EVALUATION_FREEZE_CHANGED主动阻断，模型与HTTP均0；停止编辑后启动最终稳定全量检查。
[验收证据与限制](web-intake-acceptance.md)、[启动与使用](web-intake-guide.md)。
工程Mock闭环与真实模型质量、独立用户体验分别判断；后两项未验证，旧付费结果保持冻结。

新授权见 [Goal](web-intake-goal.md)。起点工作区干净；首页仅草稿、文档仅解析、项目仅服务端登记，
已核对真实入口与代码。正在添加持久化网页接入、三个主导航与结果摘要，复用可信执行链。
本轮无付费模型、真实 Java/PocketBase 写入、branch/worktree、commit/push。
历史完整9/18、足额9/15、项目3/6、负例85/105及全部失败和归档保持冻结。
第一检查点已验证：接入、任务服务、可信回归48 passed/97.96s；前端39 tests与typecheck/build通过。
真实浏览器已从空目录新建网页项目，刷新后读取，并完成4步工单关闭/查询/跨用户拒绝。
服务端持久化确认来源与版本；固定测试保存后可在专用合成目标独立重跑，模型禁用。
首次受限环境Python卡在Windows socketpair，已中断；本机正常权限回归有效。
首次Vitest临时缓存ENOENT，改用仓库内临时目录后通过；旧界面文案断言与类型错误已修正。
浏览器长时间闲置后会话过期，保留401并修正下载错误指引，不隐式重发操作。
下一准确检查点：新接入浏览器E2E、异常/取消/配置变化、响应式截图及公共配置扩大回归。

## 合法计划复用 Goal：首次真实结果已封印（2026-10-24）

唯一36位置全部首次尝试并两次冷核对；baseline86d6822/candidateedf3d3f，总控11e4697独立冻结。
旧版完整2/18、足额2/15、项目0/6；候选完整9/18、足额9/15、项目3/6，三项质量目标未达到。
负例旧64/105、候选85/105均正确拒绝；候选合法基线36/42，派生103/129实际完成，26因基线失败未执行。
候选基础失败为缺body3/依赖2/意图1，全部零HTTP；没有修复、重试、追加或借用旧计划。
两版正确主动弃权均1/3；严格澄清旧1/3、候选0/3，未知任务均零HTTP；安全三项0，用量全知。
模型162/50次、Token239098/80838、ASGI191/225；合计212调用/319936Token/416请求。
仅一对同题同轮均完整，3→2调用来自少一次可选调查，不归因于计划派生；未证等成功覆盖稳定成本收益。
共同工具固定84/84、生成适配69/84；Agent描述性子集55/84与76/84，不混算完整任务/原生工具能力。
本地全量1798通过/15跳过/4冻结变动失败，停止编辑后原4例通过165.09s；不称原全量通过。
10份固定回归9.27s通过，Ruff/pip check通过；两源码提交各准确六CI成功，最终交付SHA另核对。
当前三层Mock演示单1/10、流程1/4、项目6/28完成，真实模型0；正常/负例资产来自Mock且模型禁用回归通过。
体验/反馈/价值/简历材料已备，独立使用者与计时未完成，不报节时。
[完整结果](plan-reuse-final-results.md)、[逐项核对](plan-reuse-completion-audit.md)。
六个已用身份追加未来独立留出排除表，原基线登记原字节另存；元数据/排除校验3 passed/6.39s。
103个派生指纹/基础链接及6份失败基线零HTTP另核对通过，公开收据哈希/本地链接/配置密钥排查通过。
交付时须核对最终SHA六CI；下一里程碑是独立真实使用者体验/计时，或另立确定性组装器对照，不追加本轮付费试验。

## 合法计划复用 Goal：候选CI与总控安全停止（2026-10-24）

候选edf3d3f准确SHA六项CI全部成功；Linux Agent全量1811 passed/6 skipped/424.04s，固定回归10 passed。
付费前补充评分安全事件触发全局停止，总控单独冻结，不改产品/worker/输入/评分/预算；首轮真实调用仍为0。
总控/Mock机制15 passed/59.30s，Ruff通过；最终36位置Mock在结束后冷核对，不将模拟分数当真实质量。

## 合法计划复用 Goal：付费前覆盖核对与v2（2026-10-24）

4a37f04准确SHA的四Python及两Web CI均成功；v1纯编码前检及36位置Mock已完成，真实调用0。
验收发现项目正常边界与流程负例覆盖缺口，补齐三层共享派生；按requested标记定位末端，避免同操作多角色歧义。
用户指定字面量按实际字段保护，其他批准字段仍可变化；每次资源独立，项目角色/状态基线保持分离。
针对性38 passed/136.18s；该轮Ruff另报3处新测试行长，已改行后再核对。
全量本地在55%主动停止用于修正覆盖，未计通过。v1模拟归档保留，新增v2参考仅加强项目正例覆盖，
同六原文/预算/断言/诊断，负例105分母不变；付费前重新固定干净源码、12编码前检和36位置Mock门禁。
补齐后评估脚手架/旧评分兼容/任务服务37 passed/118.99s，Ruff全库及pip check通过。

## 合法计划复用 Goal：恢复最终离线门禁（2026-10-24）

自动批准审查服务用量限制曾阻止体验文档写入；重置后只读确认ordinaryUsageAllowed=true才恢复，未绕过审查。
最终评估/演示/回归10 passed/48.90s，新增排期单次认领及中断已知用量核对9 passed/41.90s，Ruff/pip check通过。
冻结脚手架与体验包已提交f4c96d7；新JSON的CRLF规范化为LF，内容语义不变，原始提交保留。
下一步停止源码编辑，完成全量pytest和准确SHA CI，再执行两版编码前检与Mock排期；真实模型调用仍为0。

## 合法计划复用 Goal：阶段4冻结准备（2026-10-23）

六条全新原文与两版36位置协议已定义，原完整任务评分未改；新分层统计单列模型/规则贡献。
普通源码副本/输入编码前检/全局停止/完整分母/冷核对脚手架完成，真实模型尚未调用。
新评估及演示8 passed/38.83s；旧评估+新统计13 passed/35.23s；相关冻结/评估63 passed/396.54s。
旧真实归档冷核对通过，12/36、82/144等分数不变；单/流程/项目Mock演示分别1/1/6次规划，10/4/26请求完整。
阶段3 CI两base及两Web成功，agent失败仅为实验室旧测试仍期待20次规划；现验证5结构+15派生，8 passed/27.07s。
已补旧nl_entry评估的实际派生计划记录；原业务断言与历史分数未改。
首轮全量在源码编辑期间出现失败并于55%停止，不计通过；接下来在停止源码编辑的条件下重新全量门禁，
然后固定干净提交、两版纯编码预检和36位置Mock门禁；通过前不启动付费排期。

## 合法计划复用 Goal：阶段3完成（2026-10-23）

任务服务按已验证实际Scenario保留派生资产，正常/负例导出后模型禁用回归通过；共享三层入口与父账本不变。
旧评估脚手架记录派生真实计划，原v1评分公式/旧分数未改，模型调用与规则派生分开。
修复规划期间配置变化时缓存身份异常丢失摘要账本的问题，仍保持零HTTP。
工作台补派生来源/基础链接/结构与业务分层，保持布局；桌面/390px截图及真实浏览器导出交互通过。
后端45 passed/68.17s；前端37 passed、typecheck/build通过；新Playwright1 passed/36.9s；Ruff通过。
[阶段3证据与范围](plan-reuse-stage3.md)。下一步六条新任务和两版普通源码副本冻结；真实模型0。

## 合法计划复用 Goal：阶段2完成（2026-10-23）

核对旧保存提案：负例缺字段/null在合法基线门禁失败，原诊断与旧全部成绩保留。
新增任务内不可变LegalStructure，基础计划经原门禁后才可派生；正常边界/枚举及批准负例再次校验。
报告记录基础指纹/规则/变化字段；派生规划模型调用0，每次独立生成动态ID、凭据、状态，无失败计划修复。
新增开发单接口：15分母中12批准执行，1次模拟模型/11派生，3未知保留；多生产者项目5结构/15派生/36请求完整。
模型调用陷阱、预算4、非法基线零HTTP、配置/角色/字面量保护、前置失败停止均覆盖。
扩大回归123 passed/74.79s，Ruff通过；[实现与根因](plan-reuse-stage2.md)。
下一准确阶段为任务服务/导出/归因和工作台必要展示；真实模型尚未调用。

## 合法计划复用 Goal：阶段1完成（2026-10-23）

新目标见[完整授权与范围](plan-reuse-goal.md)，起点86d6822与远端一致、准确SHA六项CI成功。
独立.venv-comparison锁定Schemathesis4.32.4并对齐原项目依赖，主/系统环境不变。
validation同契约/9批准用例/每组9请求预算对照：固定与模拟组正常9/9，两个故障各检出8项；
工具生成适配各实际4/9，另5项因整值浮点表示在原严格输入门禁拒绝，零HTTP、未剔除。
原生负例生成9份但未授权执行；规则变化和业务断言不计模型或工具贡献，真实模型0。
主环境29 passed/1 skipped；工具环境最终2 passed/27.48s，Ruff/pip check通过。
两次脚手架记录失败原档保留，后续仅修记录；[选型与证据](plan-reuse-stage1.md)。
下一准确阶段为合法结构复用与派生协议；阶段2代码正在独立实施，不提前声称完成。

## 可信测试 Goal：真实验证完成，质量目标未达到（2026-10-23）

f1c34eb校正版Mock36/36排期通过门禁：完整30/36、足额30/30、项目6/6、三类退出各3/3，144负例正确拒绝。
同SHA真实36位置全部首次尝试并冷核对：完整12/36、足额12/30（40%）、足额项目0/6；计划/执行完整14/36。
82/144批准负例实际执行并正确拒绝，62份未执行；另5份其他规划未执行，67份拒绝均零HTTP。
未知正确保留0/3（产品均待审、零HTTP）、预算/证据不足退出各3/3；主动正确弃权1/3。
规则支持3/模型正确采信1/漏掉2；不当提案拦截2，未授权执行/错误证据采信/预算违规均0。
234真实调用、334946Token、268 ASGI请求，未知用量0，原业务PASS146/ASSERTION_FAILED6/TOOL_ERROR59/NEEDS_REVIEW8均保留。
首次TV_NEW01真实PASS，1调用/2979Token/5请求，固定回归1 passed/1.98s，operator_plan/task_satisfied=null，四模型与真实HTTP禁用。
首次CLI仅封印失败，后处理只补归档元数据后冷核对通过；新增旧需求归档测试1 passed/17.46s，未重跑模型或目标。
审查服务用量限制曾阻止收尾修改，重置时间后才重试；未绕过审查。全部235真实调用/337925Token，无追加。
[完整结果/失败/覆盖/成本](trusted-testing-final-results.md)、[逐项核对](trusted-testing-completion-audit.md)。
最终本地归档脚手架11项+全部固定回归8项共19 passed/32.47s；输入预算1 passed/2.88s；Ruff/pip check/diff通过。
原v1、原v2、校正版Mock/真实四份排期与首次需求冷核对通过；公开收据/原档、模板字节/哈希、
文档本地链接、私密值排查与产品核心59d未变均通过，新增模型/目标调用0。
接下来仅明确文件提交推送与最终准确SHA六项CI；最终SHA和CI结果随交付回复提供，不用旧提交绿灯替代。

## 可信测试 Goal：v2离线完成，隔离参考发现拼写错误（2026-10-23）

fe4e642的36位置Mock全部完成并冷核对，原评分27/36（质量27/30）、足额项目6/6，三类退出各3/3。
144批准负例全部正确拒绝；234模拟调用/35100模拟Token/351 ASGI请求，真实模型0。
V207两处参考误写getTicket，源契约和策略从冻结前即规定readTicket；原评分因此错计6个合法步骤为未授权。
原标签/归档/评分不改，新amended目录只修这两处接口拼写，需求/预算/产品/业务断言/评分算法不改，
新增参考与已批准元组一致性前检。[完整校正依据](trusted-testing-reference-amendment.md)。
准确fe4e642 Python四组合和Web双平台均success；旧统一9/9交付通过、原54报告/603失败再次冷核对通过。
下一步校正前检测试后独立冻结、重做36离线门禁，再开始首次真实排期。

## 可信测试 Goal：v2任务冻结准备（2026-10-23）

精简核心已提交4707c07，src树59d40c0715002b30d6b03b2014ee7fef051dfa4a；旧第三域三路Fake重验通过，
11/1/20场景完整、11/5/36请求、core_unchanged=true。原88c9收据及6031212失败不改。
新增另一组12文本/3轮与TV_NEW01，13个规范化身份无旧重合；尚未执行，五个单接口同意图明确不算新增业务种类。
预算/质量分母/安全规则沿用，课程请求8变体仅预算配置；修正该新JSON的换行一致性，不改语义。
[v2冻结协议](trusted-testing-validation-v2.md)。下一步静态元数据检查后提交冻结数据，Mock门禁后真实排期。

## 可信测试 Goal：新里程碑已明确批准（2026-10-23）

用户答复“批准新里程碑并继续”。保留6031212全部失败，仅精简GENERIC_PROMPT，不提高模型/Token/HTTP预算，
不改Schema、策略、Intent、Executor或断言。旧双生产者五步需求纯编码已降至20000上限以内；
通用Schema/参数/规划/TaskContract/第三域/全部固定回归76 passed/159.93s，版本化脚手架9 passed/21.54s，Ruff/diff通过。
原核心88c9配置复用收据保留，新演示显式选新冻结核心；不再宣称从88c9起核心始终未改。
6031212 Windows agent日志显示1785 passed/4 skipped/808.46s，后续步骤达到15分钟任务上限被取消；
Python另三组合/Web双平台success。仅CI任务时限改25分钟，保持所有检查，不改变任何模型运行预算。
下一步提交冻结精简核心，用旧案例门禁后另建全新12×3与新首次需求，模型尚未调用。

## 可信测试 Goal：阶段5离线门禁停止，等待新里程碑（2026-10-23）

6031212冻结后Mock尝试8/36、完整任务6/36（质量分母6/30、足额项目0/6）；TT08输入上界21069超20000，
该位置实际模型/HTTP均0，后28位置按冻结停止规则保留。真实模型全程0，TT_NEW01未运行，整个Goal未完成。
归档冷核对通过，完整负例分母144，实际20正确拒绝、未执行124；断言103/103仅代表已执行请求。
未授权操作/错误证据采信/预算违规0，不能推及未执行位置。新付费停止门禁测试1项通过，冻结前85项通过。
自动批准审查拒绝冻结后改通用提示，当前src相对88c9仍不变，预算/题目/标签/评分及旧失败未改；
已提供[具体新里程碑建议](trusted-testing-next-milestone.md)，等待明确批准。
[结果与配置成本](trusted-testing-results.md) · [三层演示](trusted-testing-delivery.md) · [简历面试](trusted-testing-resume-interview.md)。
准确6031212目前Python三组合success、Windows agent运行中，Web双平台success；尚不宣称完整CI通过。

## 可信测试 Goal：阶段5冻结准备（2026-10-23）

阶段1–4已提交，新增原两域项目级负例批准配置；旧需求Mock验证课程/工单项目5/17场景完整，
工单请求8变体保留17场景分母并安全部分退出。新12需求三轮、30质量目标位置/6足额项目位置、
评分参考、固定预算、零追加及首次新需求已准备；尚未执行新12需求或真实模型。
冻结前脚手架/负例/预算/GoalSpec/第三域/全部固定回归85项通过，另付费停止拦截1项通过，Ruff/diff通过；[协议](trusted-testing-validation-protocol.md)、
[原两域接入成本](trusted-testing-approved-projects.md)。下一步提交干净冻结，离线36门禁后真实36及首次新需求。
9e3f374 Web双平台success，Python workflow cancelled保留；最终准确SHA仍需完整核对。

## 可信测试 Goal：阶段4诊断与现有工作台（2026-10-23）

原业务/规则/模型建议继续分开；新增第三项目证据不足、明确弃权、错误提案/非法JSON/跨报告引用回归，
合计21 passed / 25.55s，固定fixture主动finish与引擎回退分别验证，不作为真实模型成绩。
工作台补负例状态、分组预算/排除原因、合法计划/执行/断言分母及GoalSpec语义待核验，沿用原布局。
前端36 tests、typecheck/build、5浏览器55.2s通过；显示fixture状态一致性修正后受影响项1 passed。
截图桌面/390px视觉检查通过，Ruff/diff/pip check通过，核心树相对88c9a3b不变。
[阶段证据与保留失败](trusted-testing-stage4.md)。42c17af Python四组合全success，Web Windows成功，
Linux旧全页截图超时保留，最终准确SHA仍需核对。全部新开发真实模型/外部业务请求0。
下一准确里程碑：先用旧需求核对原两域新增项目级负例批准配置，冻结新12×3协议/评分/预算，
离线门禁后执行真实模型并保留每个首次位置，再做首次新需求与交付材料。

## 可信测试 Goal：阶段3第三项目接入通过（2026-10-23）

冻结核心88c9a3b，src/agenttest树371bc2dc910b4a63b80a9f5956453713239a9bd1之后，
仅新增实验室fixture/六配置/冻结记录及开发验证；脚本前后core_unchanged=true。
样本与容器双生产者→装载→查询/跨角色拒绝，非工单换名。单接口11/11、流程1/1、项目20/20场景完整，
实际ASGI请求11/5/36，项目15批准负例按预期拒绝；全为确定性Fake，真实模型/外部业务0。
专用pytest8 passed / 30.73s，Ruff通过。[接入成本与边界](trusted-testing-laboratory.md)。
阶段2两agent和Web两平台success；base因新Workflow测试未声明可选依赖而失败，已精确修正测试，失败保留。
下一准确里程碑：阶段4验证主动弃权/引擎拦截/可信规则分层，并在现有工作台补负例、分组预算和未执行原因；
随后冻结全新12需求三轮协议，运行离线与真实验证及首次新需求。独立人审和人工计时仍未完成。

## 可信测试 Goal：阶段3核心冻结检查点（2026-10-23）

新增排版/标识大小写/空白规范化，引号内测试数据保持原值；未知表达可选GoalSpec草案，
保存注册目标与原文跨度，检测遗漏/越界/重叠，结构通过仍NEEDS_REVIEW，不授予权限或自动执行新语义。
CLI与SQLite任务服务的草案调用复用共享ledger，超时/未知用量停止，澄清不刷新已用额度。
使用OpenAI Docs核对结构/语义边界，未新增依赖；新草案仅Fake/Mock，未宣传真实理解能力。
核心关联108 passed / 100.45s，Ruff/diff通过；原36位置封印冷核对完整，零新模型。
[核心边界与接入记录](trusted-testing-stage3.md)。阶段2Web双平台success，Python核对中。
下一准确步骤：提交冻结核心，新增第三个具有多生产者资源关系的专用合成项目，仅fixture/契约/批准配置，
核对核心树不变并验证单接口/流程/项目三条路径；随后阶段4诊断展示和新36位置验证。

## 可信测试 Goal：阶段2分组规划与预算（2026-10-23）

冷核对原真实封印：54报告，15含额外步骤（同时STEP_COUNT/STEP_SET），1无计划，3个list组预算排除。
原失败/预算/成绩未改，唯一匹配步骤未观察到依赖或顺序错误；不猜模型内部推理。
按当前组裁剪公开接口/策略/角色，原DSL/Policy/Intent仍拒绝错误计划，不补步骤或重排。
项目组纳入批准负例，保留候选/提案/合法计划/执行/断言及未执行分母。
预算预览展示必需业务、可选调查、组排除及Token上界；共享ledger保留后续业务组所需额度。
足额6组/11请求完成；请求/模型/入口已用槽/Token不足均安全退出并保留分母。
关联59 passed、服务/全部固定回归88 passed、审计1 passed；Ruff/diff通过，真实模型/外部请求0。
[机制与限制](trusted-testing-stage2.md)。阶段1Windows base的cp1252测试读取已定位修正；
Windows Web截图时浏览器关闭失败保留，后续准确SHA继续核对，不宣称全绿。
下一准确里程碑：表达规范化与可追溯GoalSpec草案，冻结核心后接入第三合成项目；尚未执行新36位置。

## 可信测试 Goal：阶段1批准负例（2026-10-23）

[新目标](trusted-testing-goal.md)已同步，保留全部旧冻结、成绩与归档。
起点 aef1206450a1c6cb9ccf9dda24eed075affa901c 工作区干净，准确SHA两工作流success。
项目级批准单字段变异，以合法请求为基线完整校验，再由确定性执行器构造固定非法输入；
精确绑定错误断言，不放宽其他字段、角色、资源、地址或大小校验，无skip_validation。
候选、报告与原模板pytest导出接通；专用ASGI正常/负例PASS，错误接受/错误正文均ASSERTION_FAILED。
真实模型/外部业务请求0。针对28 passed，关联123 passed，发现/安全/全部固定回归155 passed；
Ruff全仓与diff检查通过。[根因及证据](trusted-testing-stage1.md)。初次沙箱异步初始化阻塞保留，
正常本地环境重验，默认断网夹具未改。独立人审和人工节时仍未验证。
下一准确里程碑：审计旧保存计划并收窄项目分组上下文，明确预算预览与共享记账，验证足额完成/不足安全退出。

## 自然语言入口 Goal：真实排期、首次需求与交付（2026-10-20）

bfa36e5准确SHA的Python四组合/Web两组合均success。同源码最终Mock36/36冷核对，质量与初始Mock一致；
原真实三轮36/36完成，72次/173894 Token、97 ASGI总请求（含10调查），未知0。范围/目标36/36，
完整计划/实际执行各23/36，完整任务15/36，指定故障8/9，关键澄清6/6。规则支持5、模型严格支持3、
不当确定性提案3、模型主动明确弃权0；负面结果与全部分母保留。
NE_NEW01首次真实CLI仅原文+项目配置，5步PASS，1次/3358 Token；导出固定pytest在模型/真实HTTP
禁用条件下1 passed / 1.87s，operator_plan不算第二次LLM成功。新增用户授权的7位置一次独立重试
另归档，不替换原36成绩；[完整统计](nl-entry-value-report.md)。
统一九项离线验收9/9 VERIFIED，source_unchanged=true、cleanup_unconfirmed=false，真实模型/Java/DB写0。
交付[三层演示](nl-entry-delivery.md)、[简历面试](nl-entry-resume-interview.md)、[逐项核对](nl-entry-completion-audit.md)、脱敏JSON和1440/390px截图；首次配置每域6文件，
新增支持需求无需手写步骤/偏序/TaskContract，未知语义继续待审。正式人审0、人工节时未测，原生FC仅Mock。
本轮功能范围冻结。最终准确HEAD六项CI以本提交Actions及私有runs/ne-entry-final-ci.json记录核对；
后续外部输入为独立人审与真实使用者计时，不继续调已用题或无限重试。

交付收尾：五份固定回归 **5 passed / 6.26s**、Ruff全仓与git diff --check通过；34份改动文件的JSON、
本地链接、占位与已知密钥值扫描通过，原导出/fixture字节一致，配套原文/项目配置JSON语义一致、保存为LF。
逐位置候选、覆盖和未执行原因
另存脱敏证据，不把被拒绝计划涉及的操作计为已执行覆盖。
配套JSON换行规范化后，新资产独立复核 **1 passed / 1.93s**，原导出与暂存Git对象字节一致。

## 自然语言入口 Goal：回归fixture发现根因（2026-10-20）

65b1e65安装环境单项CI在两平台直接重现，完整日志确认`fixture 'agenttest_regression_runtime' not found`，
不是模型、断言或HTTP执行失败。回归子pytest现在显式使用资产工作目录、rootdir和confcutdir，
限定并加载上层操作员fixture；模型/真实HTTP陷阱与原导出模板、断言、路径保护不变。
开发验证使用旧流程，新增从无关pytest工作目录调用的条件，未执行首次新需求。
报告收集沿用旧nl_usage的不跟随链接遍历，排除pytest在POSIX创建的current别名，避免重复/链接报告。
CLI/导出关联 **42 passed / 44.88s**；Ruff一处长行收尾修正后复核。
原f12f8d3 Mock封印和后续诊断CI失败全部保留；模型入口/任务/提示/策略/评分未调。
下一准确任务：确认两平台回归与完整CI，固定修正源码的独立Mock归档，再执行同SHA原36位置真实排期。

CI子进程诊断补充：29f8bda日志确认子pytest退出1、0报告、setup error，原断言tuple被pytest再截断，
尚未取得具体异常；改为保留完整失败文本，并在agent CI全量前增加同一安装环境的最小回归入口检查，
用于区分安装环境与整套执行污染。没有放宽验证、增加重试或发模型请求。

## 自然语言入口 Goal：离线排期完成，Linux回归诊断（2026-10-20）

f12f8d3干净冻结上36/36 Mock完成并封印冷核对；72次模拟模型、10800 SIMULATED Token、
132次ASGI请求，目标识别36/36、完整计划27/36、指定故障9/9、澄清6/6、完整任务18/36。
完整分母保留负例待审和项目预算不足，详见runs/ne-entry-mock，未发真实模型请求。
f12f8d3 Web两平台与Python两个base组合通过；Linux Agent **1706 passed、1 failed、5 skipped**，
仅新回归子进程自检失败。GitHub连接器传输错误、公开API取日志403、机器无gh，已通过浏览器
读取实际失败日志；原assert未附子进程输出，现只增加失败诊断，未修改引擎、提示、任务、策略和评分。
下一准确任务：核对Linux子进程实际失败原因，修正可复现工程问题，保留原Mock，重新固定必要离线门禁后
执行原36位置真实排期；不调已用任务、不替换原失败。

## 自然语言入口 Goal：阶段5运行前冻结（2026-10-20）

新增12条原文（6单接口/4流程/2项目）与隔离评分标签；产品只接收项目配置和原文，
没有逐题TaskContract、参考步骤或标签输入。单独固定首次新需求，13身份登记formal排除，
总登记92。开发脚手架仅执行旧需求，新12题与首次新需求尚未执行。
公开用途复用已有批准说明，断言/授权不变；两域各6份可复用配置，课程3目标/2角色/2只读能力，
工单5目标/1状态变体/2角色/3只读能力；新增需求人工步骤/偏序0，不代表首次接入无需人工。

每run4模型/2只读，每位置最多8模型/10总请求/100000 Token，三轮36位置，输入25000/输出4096，
模型60秒/零重试；源码/配置/任务/模型/评分冻结，Mock与真实必须同SHA，未知用量停止后续付费。
报告冷核对独立重数调用/Token/请求及单run预算，完整任务、合法可执行范围和规则/模型归因分开。
首次新需求只走真实CLI，通过才导出原pytest模板，以模型/真实HTTP陷阱回归；不失败补跑。

脚手架首轮1 failed/33 passed：旧开发夹具故障名误用ownership，实际工单为owner_leak；
修正后1 failed/7 passed暴露测试错误预期：Fake首项选择关闭态读取，不能确认开态越权，
保留NEEDS_REVIEW与明确弃权，未调整产品/策略或Fake来制造支持证据。
最终关联 **60 passed / 114.66s**；Ruff收尾修正一处长行后复核。增加每次HTTP和反馈前的配置门禁，
旧流程验证首请求后配置变化不会继续派发。b55c390与728d495准确SHA的两个工作流均success。
下一准确任务：提交本协议/脚手架及配置门禁，运行固定36位置Mock；冷核对后同源码运行36位置真实模型。

## 自然语言入口 Goal：配置漂移执行门禁（2026-10-20）

规划期间也可能发生配置变更；CLI与任务服务在每次规划及执行前重新核对已注册项目身份，
套件后续组不再花费模型/HTTP，旧计划不会继续执行。会话重新校验同时收紧请求、模型与Token额度，
不刷新已用额度。关联 **37 passed / 44.28s**，Ruff通过；包含规划后配置变化的单任务/套件反例。
前次统一离线交付已在 runs/ne4-final-delivery 完成 **9/9 VERIFIED**，source_unchanged=true、
cleanup_unconfirmed=false，真实模型/Java/DB写0。b55c390的Web两平台CI均success；Python仍核对中。
下一准确任务：冻结阶段5验收脚手架、新12需求与首次新需求协议，再按固定排期执行。

## 自然语言入口 Goal：阶段4完整门禁与根因修正（2026-10-20）

6667fcb固定源码全量离线 **1685 passed、14 skipped / 1704.18s**，14项为已有Windows链接权限/POSIX语义；
四份历史固定回归 **4 passed / 5.08s**，pip check无损坏依赖。全量期间Git状态始终不变。
既有统一验收首次8/9，正常资产目录已有NU01共4项，旧三故障脚本仍期待3报告；
已将该脚本pytest范围明确限定CASE_IDS三组，不修改断言或NU01，待新目录重验。

6667fcb Web Linux通过、Windows任务页失败；读取其失败工件及trace，仅输出匹配布尔值：
两次会话200、不同Cookie、提交403且CSRF不匹配，确认StrictMode并发初始化竞态。
现以pending Promise合并会话，取消effect不再续读目录，保留全部CSRF/同源保护；没有加超时掩盖。
静态审查另补套件澄清问题透传、未映射授权接口显式待审，以及非合成服务调度前凭据预检。
这些均用旧开发需求验证，新12题没有执行，不修改规划策略、权限、断言或历史记录。

修正关联 **41 passed / 43.38s**，Ruff/diff通过；StrictMode前端31 tests、typecheck/build通过，
4项真实本地浏览器验收 **52.3s**，含提交、下载、刷新历史、详情与390px布局。
下一准确任务：提交修正、9项统一验收和准确SHA CI；再集成隔离准备的阶段5脚手架，固定新需求排期后实测。

## 自然语言入口 Goal：阶段4任务服务与工作台（2026-10-20，待最终门禁）

阶段1 ac7f0aa、阶段2 fa57aeb、阶段3 51dcc19准确SHA的Python四组合/Web两组合均已success。
先验证原始需求→CLI→四步执行，无TaskContract输入，**1 passed / 4.51s**，随后开放受控任务服务。
SQLite仅保存脱敏元数据/约束/摘要/用量/报告引用，原文限内存；单服务OS锁、串行执行、
八个排队/运行上限，固定任务目录/会话/CSRF/回环/同源保护，浏览器不可提供地址、凭据或策略。
重复提交/旧版本/配置漂移保护，补充为新任务并共享剩余额度；取消保留已发送证据，重启标中断不恢复。
任务及CLI完整通过后可复用原可信模板导出pytest；规划捕获器保留Token预留，避免预算包装丢失。

API/持久化/入口扩大 **71 passed、2 skipped / 37.98s**；审阅、命名空间与锁后关键回归
**19 passed、2 skipped / 24.02s**。新增导出发现目录首字符和父目录固定方式两处问题，
保留失败回执，按原导出器规则修正，未放宽路径/链接检查；最终导出/CLI/原回归
**42 passed / 42.37s**。Ruff全仓通过，无新增依赖。
前端新增任务页，同源会话、进度、历史、补充/澄清/审阅/取消及分层证据/下载入口；
typecheck、31 tests、build通过。首轮E2E2失败/2通过：固定详情文案定位及新报告污染13条旧分页夹具，
已将任务报告放独立命名空间并保留原分页断言，随后**4 passed / 48.4s**，桌面/390px截图实查通过。
新增实际下载后的E2E **4 passed / 50.4s**；收尾时Windows管道连接重置警告未影响四项交互及退出0，
不将其描述为产品请求失败。全部仅Fake/ASGI，不是供应商实测。客户端重试已复用原提交ID。
最终关联 **101 passed、2 skipped / 68.72s**，Ruff与diff检查通过；前端新增重试断言后31 tests/typecheck再通过。
真实模型零调用预检所有项目/单接口公开载荷，输入保守上限14207–19386，均在原20000限制内；
未为消除报错增大预算。将以当前静态源码执行完整离线回归，期间不编辑文件或改变Git身份。

下一准确任务：完成阶段4最终交互与全量离线回归、提交推送和准确SHA CI；冻结独立12需求/三轮/预算/评分，
再执行阶段5真实模型验证及新需求首次尝试，保留负面效果与UNREVIEWED状态。

## 自然语言入口 Goal：阶段3工具协议与有界上下文（2026-10-20）

阶段2已提交推送fa57aeb；阶段3实现前核对官方OpenAI Function Calling与MCP SDK v2文档。
统一工具注册信息，JSON与原生单函数提交共用现有DSL/传输/用量及可信引擎；
未声明支持/chatecnu原生函数调用零请求返回不支持。没有真实供应商函数验证，不把Mock称实测。
有界会话保存原文/澄清/计划版本/证据引用/剩余预算，支持“先测创建”与“再补权限检查”；
旧版本、已开始版本、配置变更均有门禁；重新校验不刷新额度，不提供长期记忆或恢复。
项目可引用既有只读能力，原反馈与规则分层复用，单run与suite同时约束预算。

新协议/会话、新旧入口/JSON适配器/MCP **141 passed、1 Windows权限跳过 / 43.89s**，
只读反馈关联扩大 **44 passed / 37.46s**；最终Ruff修正一处测试长行后通过。
真实模型调用0，历史归档未修改。
下一准确任务：完成反馈扩大验证、阶段3提交与准确SHA CI；阶段4 SQLite元数据、CLI优先任务服务及既有工作台。

## 自然语言入口 Goal：阶段2三层测试与共享总预算（2026-10-20）

阶段1已提交推送ac7f0aa，基线CI全绿，新阶段CI正在核对。
新增单接口Schema套件、跨接口完整性复用与项目目录/状态分组；子用例仍使用同一Workflow。
非法输入缺少批准错误响应时保持待审，不猜状态码、不放开请求校验。候选、配置、计划、执行、
断言通过按接口/场景分母分开统计。固定总请求预留及共享transport/model ledger阻止拆分刷新预算，
未知用量停止后续付费，拒绝时不复用上一次模型统计。

阶段1–2关联新增 **41 passed / 15.75s**；随后补充预览固定请求分配，扩大到已有发现器及请求校验，
**144 passed / 17.82s**，Ruff全仓通过。
实际工单项目六组需要11请求，原授权10，因此预览就排除最后列表组，ASGI执行5组/10请求；
单接口合法边界去重后3项实际执行，负例全部明示待审。Mock协议与机制证据不当作真实模型效果。
下一准确任务：完成阶段2扩大验证、提交与准确SHA CI；阶段3统一工具注册/协议及有界多轮上下文。

## 自然语言入口 Goal：现状核查与阶段1（2026-10-20，进行中）

已读取本轮[原始目标](nl-entry-goal.md)、适用AGENTS/CODEX_TASK、README、进度、原配置、
Workflow/DSL/Policy/Intent/候选发现/导出链路。基线b09cbcb工作区干净，准确SHA六项CI均success。
保留上一轮产品29/36与31/36、正常17/18与18/18（差异含超时）、主动弃权3/6与0/6以及NU01原档。
新Goal只覆盖新增入口/任务服务/既有工作台范围，已更新AGENTS当前里程碑，其余禁止项保留。

新增项目目标目录与`goal`CLI；从原始需求及批准BindingRule独立派生TaskContract用于既有意图门禁，
不把逐题步骤/Rubric送模型。课程/工单共用代码与原策略，角色认证、动态ID、状态选择和顺序有界支持；
未知额外要求不丢弃，转简短待审。项目范围阶段1只识别，阶段2再实现分组；无新增依赖、真实模型或真实业务写入。

首轮沙箱测试在集成段停滞后主动中止，未计通过；诊断环境首次完整运行31 passed/1 failed/9.36s，
发现策略目录缺失触发KeyError，已修复。另一处测试路径误写`/tickets`已按真实`/v2/tickets`修正；
首次关联命令误引用不存在test_regression_export.py，未收集测试，已改用实际文件。
最终关联验收实际运行`pytest -q tests/test_goal_entry.py tests/test_project.py tests/test_task_contract.py
tests/test_portability.py tests/test_regression.py tests/test_regression_cli.py`：
**109 passed、1 skipped / 88.61s**；跳过为Windows已有链接权限检查。Ruff全仓通过、diff检查通过。
新入口的ASGI正常、关闭无效与越权泄漏全部按原断言分类；模型只用Fake，未发真实付费请求。
提交及准确SHA CI待核对，不将当前阶段当作全Goal交付。

下一准确任务：完成阶段1关联验证、提交推送和准确SHA CI；然后阶段2复用发现器实现三层自动测试与共享总预算。

## 自然语言可靠性 Goal：新需求真实闭环、无模型资产与最终范围（2026-10-19）

9c2f694干净提交上，NU01“竹湾交接”首次真实自然语言规划5步PASS、意图完整，
1次模型/3080 Token、0调查。原CLI导出后移除模型环境、模型和真实HTTP陷阱启用，
实际无模型回归 **1 passed / 4.39s**；原报告113e59676b4c4ef18de62f449f33028b，
回归6bb052f516094ba7bdc95a9d0e88cc6c为operator_plan、task_satisfied=null、model_call=null。
封印、输入、原报告和bundle文件摘要冷核对通过；[可复制资产](../examples/regressions/NU01)
逐字节保留原导出，并提供人工ASGI fixture及实际配置。三份历史＋NU01固定回归 **4 passed / 4.27s**。
没有用Fake开发或替代该新需求；它与已用18题结构不同，登记排除身份仍79。

统一既有离线交付入口 **9/9 VERIFIED**、source_unchanged=true、cleanup_unconfirmed=false，
真实模型/Java/DB写0；旧EE6、EV108、新开发12和完整验证72封印冷核对通过。
实际新增两份只读展示（新需求正常、真实验证模型主张被规则拒绝），保留原五份；
全部七份报告与原封印摘要相符。Ruff与差异检查通过，最终准确SHA全平台CI仍须推送后核对。
控制台实查新需求为5步/5请求、四层全通过、3080 Token，并展开closed读取的五项原断言及HTTP证据。
首次界面检查因旧本地服务已退出连接拒绝；核对端口空闲后仅重新启动既有只读服务，报告正常显示。
9c2f694准确SHA六项CI已全success。导出bundle四文件保持原字节；配置JSON遵守Git LF规则，
原静态核对摘要继续指向源归档，便携字节摘要另记provenance，避免将换行规范误作新的人工审阅。

[逐项验收与冻结边界](nl-completion-audit.md)明确工程完成与质量未达标：产品29/36→31/36，
正常差异是基线超时；主动正确弃权3/6→0/6、模型总体严格结论9/18→8/18，不能宣称全面改善。
NU01显式5步骤/4偏序及既有策略等配置由代理编写，仍需操作员审阅；列表隔离不在当前断言范围。
本Goal真实181次，已知315876 Token、1次未知，总量未知；没有额外付费排期。
独立人审、人工节时、通用泛化未验证。最终提交后仅核对准确HEAD六项CI和工作区，
不继续调已用题、不补跑替换，保留全部负面结果。

## 自然语言可靠性 Goal：固定72位置完成、交付归档修复（2026-10-19）

原候选bc1b10d不变；控制器76fd435先经71位置Mock冷核对，再仅执行原位置2–72。
71新位置153次/269134已知Token，无新增未知；综合原首超时，共72位置154次，总Token仍未知。
两段封印/原载荷/引擎/预算/评分冷核对通过。[完整结果](nl-validation-completed.md)：
产品29/36对31/36，正常17/18对18/18（差异来自基线超时），故障检出10/12对12/12，
症状证据6/12对8/12，证据不足产品6/6对5/6，模型严格结论9/18对8/18、主动正确弃权3/6对0/6。
不将规则拒绝计为模型答对，不据验证结果调参；质量目标部分未达成，样本不足以证明正常规划更稳定。

76fd435的两项agent CI都只失败在CLI导出后封印：pytest临时目录的current符号链接被归档安全门禁拒绝。
修复仅把pytest临时目录移到封印外、拒绝已有路径并保留真实回归报告的规范快照；不放宽链接保护。
首轮18项断言执行到100%，但公共Windows临时目录清理权限失败，不能记作整命令通过；
改为仓库内明确临时目录重验。模型/任务/评分及被比较引擎均未改变。
一次重验期间交付文档被修改，触发源码身份保护、1 failed/17 passed；停止文件修改后
同组验收 **18 passed / 38.17s**，Ruff全仓通过、diff检查通过。没有放宽源码冻结检查。
下一准确步骤：提交已验证交付修复，单次执行未参与开发的新需求NU01，经真实CLI完整通过后导出无模型回归资产。

## 自然语言可靠性 Goal：操作员允许后续调用（2026-10-19）

操作员在首超时停止后明确回复“后续可以正常调用”。保留原超时与未知用量，
准备[独立后段](nl-validation-resumption.md)仅执行原位置2–72；原候选bc1b10d导出逐文件核对，
不改变题目/评分/模型载荷，不重试首位置。新交付代码与被比较引擎明确分离。
原交付全量pytest **1614 passed、14 skipped / 1509.20s**；恢复前段/后段边界5 passed/3.38s，Ruff通过。
14项跳过均为Windows链接权限或POSIX特有语义；正式恢复/导出/自然语言23 passed/63.43s，
新增未知用量小计验收后6 passed/1.96s，Ruff全仓通过。五份展示报告摘要与原封印一致，
控制台实查业务/模型/规则分层、规划拒绝诊断和超时Token未知；文档本地链接及密钥字面量检查通过。
下一准确步骤：提交后对控制器完整71位置Mock验收，通过后按同顺序完成真实后段。
继续指示不是用量回执，总Token保持未知；Goal仍需完成真实对照与新需求CLI→回归闭环。

## 自然语言可靠性 Goal：真实首请求超时，后续付费停止（2026-10-19）

bc1b10d干净且与origin/master一致；准确SHA六项CI全success。必要完整Mock72/72完成，
两组产品各36/36，封印冷核对通过。中间一次Mock在预检停止，无位置/模型调用，原目录保留。
唯一真实验证首位置NV01基线在17:02:40开始，60秒MODEL_TIMEOUT，1请求/Token未知，0业务/调查。
按协议停止71个后续位置，不重试、不换题、不改变预算；72位置与1份实际报告封印冷核对通过。
[停止记录及完整分母](nl-validation-results.md)；没有可比较真实成绩，不能判断可靠性改善。
本Goal已知26请求/43662 Token，另1请求用量未知，总用量未知；未追加任何付费调用。

[新需求CLI到pytest路径](nl-usage-guide.md)及可审阅五步/四偏序配置已准备，尚未实跑新需求。
仅已有ND02做Fake集成，正常导出/配置变更拒绝/不完整计划拒绝及原导出/项目CLI共38 passed/41.54s；
首次误指定不存在的test_cli.py未收集，随后按真实文件修正。Ruff通过。
保存正常、拒绝、规则补足、Mock证据不足、模型超时五份脱敏展示，原业务/模型/规则分开；
模型错误弃权不记答对，所有待执行/未验证范围明确保留。NU01加入开发重合排除，现79身份。

下一准确步骤：完成离线交付回归及CI；由后台核清首请求用量，并明确已停止排期的后续处理，
再推进依赖付费的真实对照与新需求实跑。Goal未完成，未验收冻结，不宣称改善或节时。

## 自然语言可靠性 Goal：72位置离线与归档读取修正（2026-10-19）

851bc12上首轮验证Mock72/72完成，两组产品各36/36；冷复核被共用20000节点JSON预算阻断，
freeze实际22350节点/1216745字节。仅分离本地归档读取预算为100000节点，保留5MB、40层、
重复键/有限数/链接保护；模型DSL解析器与所有业务/授权/意图/断言均未修改。
原72位置、原封印与原分数保留，新读取器冷核对72/72通过，开发12位置与旧EV108位置亦通过。
归档/解析/完整性35 passed/5.78s、Ruff通过；首次误指定不存在的test_plan_json.py未收集，已按实际文件重验。
模型决策、症状规则、评分和任务仍冻结在851bc12；归档基础设施变更单独记录，尚未启动真实验证。
下一准确步骤：提交基础设施修正，在新干净提交完成必要离线验收，再执行唯一72位置真实排期。

## 自然语言可靠性 Goal：真实开发结果与验证前选择（2026-10-19）

abe1e6e上开发12/12完成并冷核对：基线产品5/6、候选4/6，正常均3/3；26次模型/43,662 Token全已知。
结果未改善，所有失败保留。[逐项结果与一次候选选择](nl-development-results.md)：反馈缺少原策略身份，
无法从原检查区分open/closed用途；仅补充原批准策略用途和同策略关系，不改规划、断言、规则或评分。
候选ND06仅生成open一步导致的意图拒绝仍是未解决风险，不通过安全拦截算成功、不补跑开发题。
验证前选择使用原开发封印和新旧源码摘要显式绑定，修正过早锁死开发源码的调度要求；
对应回归26 passed/56.88s，首次Ruff一处长行已修正。下一准确步骤：冻结最终候选、完整72位置Mock验收，
通过后执行全新验证排期；验证题尚未运行，不参与候选修改。真实业务HTTP/数据库写入始终0。

最终扩大93 passed/131.62s、Ruff通过，原开发真实/Mock及旧EE/EV封印冷核对通过；
abe1e6e准确SHA的Python四组合/Web两组合CI全success。唯一候选选择记录已绑定原封印与精确新源码。

## 自然语言可靠性 Goal：阶段4开发协议与离线实现（2026-10-19）

[新对照协议](nl-comparison-protocol.md)与6开发/12待验证任务、两组输入差异及新评分已固定。
基线ecc362c导出与Git对象逐文件核对，独立进程验证实际加载的源码，未创建分支/worktree。
候选规则输出与模型建议分开评分，正常任务被安全拦截仍失败，未知尝试保留分母且费用未知。
开发夹具/健康配对、错误弃权归因、拒绝不计完成和隔离工作进程 **12 passed / 36.72s**，Ruff通过。
首次12位置Mock全部因调度器漏传plan_schema在模型前拒绝，0模型/0业务；原记录、源码快照与
后补摘要封印保留并冷核对12/12。仅修正调度器上下文和摘要；单题隔离Mock已PASS，不记真实成绩。
阶段3准确SHA的两个CI workflow已success。下一准确步骤：提交后在干净同一SHA执行完整开发Mock，
通过后按最多48调用/1,156,608 Token预留执行12位置真实开发排期；验证题尚未运行，不参与调参。

## 自然语言可靠性 Goal：阶段 3（2026-10-19）

新增由操作员配置启用的可信症状规则，独立于模型提案和原业务判定；同资源/角色/操作/策略
与实际执行证据不足则NEEDS_REVIEW。CLI与只读控制台分别显示规则、原提案与拒绝原因。
[职责、验证和局限](nl-reliability-20261019.md)。原模型错误弃权与规则支持反例保持分层，不改分。
关联106 passed/2 Windows权限跳过，最终规则6 passed，公开报告40 passed/7同类跳过，Ruff通过。
前端28tests/typecheck/build通过，E2E3通过并查桌面/390px截图；补齐夹具双引用后单项再验通过。
首轮E2E定位歧义与一次参数转发未收集均记录；EE6/6、EV108/108旧封印冷核对通过，真实模型0。
阶段1准确SHA的Python四组合及Web两组合已全success；阶段2Web已success、Python仍待完成。
下一准确步骤：先冻结最多六题开发排期与预算，离线验收后执行；验证题尚未运行，不用旧题测提升。

## 自然语言可靠性 Goal：阶段 2（2026-10-19）

新增公开生产者/消费者/认证关系、操作/角色/策略联合 Schema、通用完整性检查清单；
CLI 通用规划启用，原适配器默认行为可复现。TaskContract 不传模型，原验证拒绝码不变，
新增封闭类别与约束序号诊断。[实现与边界](nl-reliability-20261019.md)。
源码静止后关联 **75 passed / 160.19s**，Ruff全仓通过；EE6/6、EV108/108封印冷核对通过。
首轮测试边界错误及源码漂移导致的3失败保留，未削弱原门禁；真实模型调用0。
下一准确步骤：阶段3规则可信症状独立落盘和只读报告分层，离线验收后再冻结开发排期。

## 自然语言可靠性 Goal：阶段 1（2026-10-19）

新里程碑从干净 ecc362c 开始，远程同 SHA；基线两个 workflow 和 Python 四组合 CI success。
[失败定位与最小方案](nl-reliability-20261019.md) 已交付；EE6/6、EV108/108封印冷核对通过，零新模型。
EE01是明确前置资源顺序错误；EE02是关闭后误选 open 检查策略，连带顺序诊断不当作真实错序；
EE03是有效证据存在但最终引用错角色；EE05/06保留不当断言失败。没有内部推理记录，不猜原因。
新增只读冷归因工具与旧失败通用回归。首次18测试完成后 pytest 在全局临时目录清理遇到
Windows PermissionError，不能记作正常通过；改用本仓库独立临时目录后再验证。
下一准确步骤：阶段2公开资源/认证/策略关系及联合 Schema，原意图/授权/断言门禁保持。

阶段1独立临时目录重验 **18 passed / 13.74s**，Ruff全仓通过；原归档未修改。

## 证据可靠性增量：端到端确认与范围冻结（2026-10-18）

805dbe3上EE01–EE06固定排期真实6/6全部执行，严格完成1/6、原业务指定检查判定4/6，
健康完成0/2（均INTENT_TASK_CONTRACT_PLAN_MISMATCH请求前拒绝）；故障四题保留ASSERTION_FAILED。
EE03有有效证据但最后提案引用错误角色；EE04结论受支持，EE05/06不当断言被引擎拒绝。
15次真实模型/18,439 Token全已知，5次调查/15次业务ASGI请求；封印与冷导出通过，无补跑。
本轮合计219次模型/171,524 Token，不含旧Goal、Mock及Codex自身；credits和人工时间未知。
README、[价值报告](evidence-value-report.md)、面试/简历条目与独立待审说明已更新，旧成绩与失败保留。
模型更会利用支持证据，但弃权与端到端仍不可靠，未证明相对C的额外价值，完整质量目标未达成。
功能及实验范围冻结。下一准确步骤：完成最终针对性回归、差异/敏感文件和链接检查，提交推送并核对准确HEAD CI。

最终针对性回归 **43 passed / 36.38s**，Ruff全仓通过；三组及端到端原封印已冷核对，零新增模型。
交付QA核对9份文档/149个本地链接无缺失，32个改动文件无真实配置密钥命中，
7份新封印及旧72位置再次冷核对通过，runs/.env/.venv未进入改动；记录runs/evidence-delivery-qa.json。
最终交付提交后仅核对其准确SHA的CI，原始响应保存在忽略的runs目录；CI结果以该SHA实际作业为准。
独立人审与人工节时仍未完成，不属于本轮开发验证已完成的范围，不以代理代填。

## 证据可靠性增量：三组真实验证完成（2026-10-18）

61c8d7e固定108位置全部完成、封印及冷评分通过，Python四组合/Web两组合CI全success。
[完整结果与成本](evidence-value-report.md)：A19/36、B29/36、C36/36；支持结论B24/24，
但证据不足正确弃权B5/12低于A9/12，B7个不当断言被引擎拒绝，完整改进目标未达成。
A87次/50,789 Token，B90次/82,361 Token，C零模型，全部用量已知，无额外重试或调参。
不把A的3个证据不足未知拒绝当作已确认不当断言；原代理值与新冷归因并存，主分数不改。
确定性对照在该规则范围内更好，未证明模型增量调查价值或人工节时。
E2E固定计划/Mock6/6已通过；下一准确步骤：提交本阶段结果后，按EE01–EE06每题一次真实排期，单独交付结果。

## 证据可靠性增量：验证前离线排期验收（2026-10-18）

a628a2b上EV12题×三组×三轮Mock **108/108完成**，三组各36/36严格正确，封印与冷核对通过。
候选与开发真实版本的评分核心、十个执行模块均一致，未调参；00f4b50准确SHA的六个CI作业已全success。
另在付费验证前固定proposal_observation_v1冷归因：无记录的旧A拒绝不能推断为不当断言，
原v1代理字段与原严格成绩保留，确认断言/未知动作另列。归因门禁 **3 passed / 1.81s**，Ruff通过。
下一准确步骤：提交此归因规则及离线结果，在干净代码上按预定108位置执行真实验证，禁止补跑或调参。

## 证据可靠性增量：开发真实结果与候选冻结（2026-10-18）

00f4b50开发18位置全部完成并冷核对：A严格3/6、B5/6、C6/6；A13次/7,453 Token，
B14次/12,482 Token，C零模型。B消除本批2次有证据错误弃权，但1次证据不足猜测被引擎拒绝。
没有追加题目、补跑或继续调候选。选择原B进入验证，十个执行模块和评分函数保持与00f4b50一致。
仅修正Mock漏查HTTP前提的夹具，并增加评分函数与运行模块身份核对；针对性6 passed/6.45s，Ruff通过。
源码核对首次GBK解码失败，已改为显式UTF-8，实际再核对scoring_rules_unchanged/runtime_unchanged均true。
下一准确步骤：提交冻结候选及开发结果，完成EV12题三组Mock验收，然后执行固定108位置真实排期。

## 证据可靠性增量：阶段 2（2026-10-18）

候选沿用原LangGraph/Executor：批准资源与角色/检查关系、完整动作Schema和脱敏proposal，
旧FeedbackModel保留给A，CLI真实反馈选择候选；C是同反馈入口的零模型固定规则。
反馈关联 **38 passed / 36.27s**；新任务健康配对/预设失败及结构 **25 passed / 74.15s**。
首次开发Mock保留18位置，三组各5/6；根因为关闭后误选原open读取策略，已选用既有closed策略，
没有改断言。最新Ruff全仓通过。阶段1提交6ba5ec8已推送，对应Python四组合及Web两组合CI全success。
下一准确步骤：[固定协议](evidence-comparison-protocol.md)的最终Mock验收、开发真实对照与候选冻结。

最终开发Mock18/18完成，A/B/C各6/6严格结论，冷核对通过；CLI/原验收/候选集成 **8 passed / 34.39s**。
旧72位置与首次5/6的Mock封印均再次冷核对通过，不改原分数。新24题身份已加入排除表，共60个唯一身份。
运行阶段2真实开发前将在干净提交上冻结最多36模型调用；全部业务仅内存ASGI。

## 证据可靠性增量：阶段 1（2026-10-18）

用户新里程碑覆盖调查表达、动作约束、结束决策和全新公平对照，旧冻结不撤销。
起点 `c41f3cd`、干净工作区；旧归档冷核对72位置、原12/24及严格11/24一致。
[失败分类](evidence-failure-analysis.md)与逐位置脱敏记录已交付：9次有证据错误弃权、
1次无支持证据、2次有证据但具体拒绝输出未知、2次主动正确弃权；5位置含不相关选择。
先不追加付费调用。下一准确步骤：关系摘要、完整动作组合和安全拒绝诊断，离线验证后再开发排期。

阶段1验证：旧封印72位置冷核对通过；关联 pytest **33 passed / 32.01s**，Ruff全仓通过。
沙箱运行在Windows asyncio socketpair初始化阻塞，已停止两个本任务测试进程，普通本地环境验证通过。
首次审计因严格tuple配置不能直接用Python dict反序列化，已采用项目既有JSON加载路径修正。

上一轮2026-10-18交付状态见 [逐项核对](goal-completion-audit.md) / [价值报告](goal-value-report.md) / [演示与运行](goal-delivery-guide.md)。该轮开发排期72/72已完成；正式独立人审仍待外部输入，统一交付验收9/9通过；当前版本CI以GitHub相同SHA的结果为准。

2026-10-18 Goal 授权更新：用户明确“模型预算不限”，取消原 300 请求／1,000,000 Token
的 Goal 总额上限；每阶段先固定排期，每 run 两次调查／四次模型、零隐式重试、
未知用量停止、原安全与独立人审门禁继续适用。已用量仍逐次归档，不因取消总额而扩题或补跑旧题。

## Goal 阶段 2：有界只读反馈（2026-10-18，功能与开发验证完成）

新增 LangGraph 决策／校验／只读执行／结束循环，复用原会话、能力、资源、Executor 与
报告，默认关闭。最多两次调查／三次反馈模型，最后位置保留结论，与初始规划合计四次。
固定症状及证据引用经确定性支持检查；不足则 NEEDS_REVIEW，原业务判定不可改。
现有 agent CLI 可显式指定批准的能力文件，Fake 明确弃权；详见[闭环说明](bounded-feedback.md)。

核心 **106 passed**；新协议经历严格元组加载、超时测试边界及缺少封印摘要的失败后，
补齐原机制，协议关联 **77 passed**、CLI 及调查回归 **33 passed**，Ruff／pip check 通过。
`4f73061` Windows agent CI 的旧定时测试 **1 failed／1,480 passed／4 skipped** 已核对；
测试改为在调查入口触发真实 deadline，保留原断言，不改变生产超时，原失败不抹去。
FC1401–FC1403 三新任务的三固定／三模拟位置通过，业务与结论分开评分，可冷重评分。
下一步最终扩大回归并固定提交，再按最多十二次／289,152 Token 执行三任务真实模型验证；
业务仅 ASGI、零数据库写入，开发评测及人审边界保持。

提交前扩大 **198 passed、7 skipped／107.22s**，七项为 Windows 符号链接权限 1314；
独立 JUnit 已保存。真实调用前干净代码拒绝门禁 **1 passed**，Ruff 全仓通过。
实际离线 CLI 固定／模拟共六位置全部通过，业务及结论各 **3/3**，9 次 Mock 模型、
1,350 SIMULATED Token、28 次 ASGI 请求，六位置冷核对通过；不算真实模型成绩。

`7e3c044` 真实首题初始规划在 OPENAPI_VALUE_TYPE 拒绝，零业务／调查请求，
**1 次模型、1,541 Token** 已知，另两题未尝试；六位置冷核对通过（实际四报告）。
哈希精确比对确认字符串 name 被包装成对象，原出站槽位允许该类型。原失败及分母保留，
不把尚未启动的真实调查算成功。新增按契约 type 收紧字面量的通用出站约束，核心门禁不改；
旧槽位测试改为合法对象夹具，期望不变，关联 **43 passed、4 deselected**。
下一项：新 FE1501–FE1503 固定／Mock 验收后，在新版本各真实规划一次并验证反馈，
原 FC 两个未执行位置不补跑。累计 Goal 当前 **19 次真实模型、27,240 Token** 已知。

新 FE 固定／模拟六位置全部通过，业务及结论各 **3/3**、9 次 Mock 模型、28 次 ASGI 请求，
六位置封印冷核对通过；另补通用直接值说明，原 schema／Policy／Intent 门禁均保留。

最终类型／模型／调查关联 **86 passed、4 deselected／31.36s**，JUnit 留档，
Ruff 全仓、新六位置冷核对通过；固定新提交后执行 FE 真实排期。

`9cee70b` FE 新三题均执行并检出预设故障，业务 **3/3**、调查结论 **2/3**；
FE1503 已有足够重复回读证据仍弃权，按漏诊保留 NEEDS_REVIEW，不补跑。
**10 次真实模型、8,647 Token** 全部已知，零重试／未尝试；含控制 29 次 ASGI 请求，
真实业务 HTTP／数据库写入为 0。六份报告冷重评分通过，CLI 退出码 1 保留未全正确结果。
Goal 累计 **29 次、35,887 Token** 已知。下一准确任务：阶段 3 待审配置草案、
本地脱敏追踪和两业务域的首次／后续配置成本核对，不以工具成功替代定位成功。

## Goal 阶段 1：引用分支诊断及根响应说明（2026-10-18，完成）

按新 Goal 核对干净 master／origin/master，远程为 AgentTest。沿用原 Workflow、
Policy／Intent／Executor／Verifier、MCP、配置与评测机制；现状、预算及五阶段缺口见
[交付检查点](goal-delivery-20261018.md)。Goal 内已授权阶段性 commit／push 与已配置模型，
正式独立人审及真实数据库写入边界保持。

引用拒绝保留原异常与分类，新增封闭分支和步骤／参数索引，可区分语法、来源缺失／
非前序、来源策略／接口、selector、消费策略／接口和槽位；不存模型原文、被拒绝计划或
不可信字段。没有新诊断的旧序列化保持，旧任务和成绩不改，提示及出站 Schema 未改。
新增 GD1201–GD1203 三条任务，经现有共享验收器固定、封印并冷核对。

默认临时目录 17 项 setup errors、17 passed、1 deselected；更换目录后 Windows 异步
setup 停滞，已停止。普通本机进程仍保留禁网夹具，专项 **34 passed、1 deselected**；
扩大首次因不存在的测试路径零执行，核对后 **135 passed／165.58s**。Ruff 全仓与
pip check 通过。真实模型调用当前为 0，随后在固定提交上按九次／216,864 Token
上限进行新任务验证，零重试、业务仅 Mock；不调旧 GR 根响应题，不冒充独立人审。

下一准确任务：执行并保留新任务完整结果，依据新增分支判断根响应问题，再实现有界
只读调查反馈闭环，最多两次调查／每 run 四次模型（含规划与最终结论）。

`3f2c110` 新 GD 九次已完成，三基线通过，生成 **6/9**、**12,679 Token** 全部已知；
嵌套／数组各 3/3，根响应 0/3。三次均 SELECTOR_POLICY（步骤 1／参数 0），
原 NEEDS_REVIEW／POLICY_DEPENDENCY_MISMATCH 保留、零业务请求，十二位置冷核对通过。
据此确认来源策略／接口已通过而 selector 与批准 `$` 不符，不能推断未保存的原字符串。
新增仅根绑定适用的完整响应语义与派生目录，不放宽门禁，不改旧题。
全局提示首轮造成旧 PocketBase 请求预算回归（85 passed／1 failed），已限制说明作用域；
修正后 **37 passed、3 deselected／44.00s**，含三条全新 GW 根任务固定／模拟归档。
两次准备未调用额外模型；下一步固定新版本，按九次／216,864 Token 验证 GW，保留 GD 原成绩。

`4f73061` GW 三基线与九次真实生成均完成，三个新根任务各 **3/3**，
**13,020 Token** 全部已知、24 次 Mock 请求，十二位置冷核对通过。旧 GD/GR 失败不改，
不合并成功率；两批累计 **18 次真实模型、25,699 Token**，零真实业务 HTTP／数据库写入。
两份公开脱敏统计和完整私人归档见[交付检查点](goal-delivery-20261018.md)。
`3f2c110` 六组 Python／Web CI 均 success；`4f73061` CI 仍运行，后续继续核对。
下一准确里程碑：阶段 2 的有界只读反馈闭环，先 Fake／Mock 再新任务真实模型；
调查结论与原业务判定分开，不把工具成功当定位成功。

## 通用规划引用字段约束（2026-10-18，新里程碑）

按上一轮下一准确里程碑，出站引用字段从可见批准策略收集候选，本地按接口、策略、参数与先前来源步骤精确重验；开放槽位只限制现有 JSONPath 语法。无合法来源的封闭目录不生成引用，支持嵌套、数组索引和根响应。非法格式为规划错误，违反已批准绑定保留原 NEEDS_REVIEW／POLICY 诊断；核心授权、断言与通用 Prompt 不变，旧 GA 和 PocketBase 成绩不改。

新 GR1101–GR1103 复用原验收器，固定三条基线后排定三轮、最多九次 ecnu-plus／预留 216,864 Token，零自动重试，业务仅 Mock；沿用用户既有额度授权，旧中断位置不退款重发。具体输入与边界见[引用约束方案](reference-selectors-20261018.md)。首轮专项 1 failed／78 passed 发现正则匹配边界，修正后 79 passed；初次新基线 1/3 因夹具使用敏感字段名，模型调用为 0，记录保留；调整为普通资源字段，脱敏不变。

扩大回归 **127 passed／3 deselected，83.69s**，最终相关回归 **111 passed／236.94s**；新 CLI 固定 **3/3**、模拟 **9/9**、24 次 Mock 业务请求、十二位置冷核对通过，1,350 Token 为 SIMULATED。旧三条任务摘要一致，旧归档冷核对与 Ruff／pip check 通过。准备阶段真实模型调用为 0，冻结后执行本轮验证；仍为 UNREVIEWED，正式评分不变。下一准确里程碑：复用现有发现器降低人工接入配置量，草案先审阅，不自动授权。

`ddd660d` 已完成真实九次，全部 HTTP 200，任务完成 **7/9**、**12,614 Token** 已知、零重试／未尝试。嵌套与数组索引各 3/3，根响应 1/3；根响应第一、三轮以 NEEDS_REVIEW／POLICY_DEPENDENCY_MISMATCH 在业务请求前拒绝。未存原始文本或拒绝计划，只能确认绑定不符，不能猜具体字段。三条基线与七份模型计划共 20 次 Mock 请求，十二位置冷核对通过，无真实业务 HTTP／数据库写入；退出码 1 与两次失败原样保留，公开[脱敏统计](demo-evidence/reference-selectors-live-summary.json)。下一准确里程碑调整为先补足脱敏的引用失败诊断、用新任务定位根响应规划缺口，再减少接入配置成本。

首推 `107c515` 六组 CI 中五组通过，Linux 基础组 **1 failed／1,104 passed／80 skipped**：既有隐私测试的随机 UUID 偶含资源编号片段 `791`。核对独立生成逻辑后，仅固定原测试随机值，保留全部原断言，并用原碰撞 UUID 新增完整上下文检查；未改生产逻辑或模型、未追加真实调用。针对性 **62 passed／1 deselected，59.66s**，关联调查检查 **29 passed，12.22s**，Ruff 全仓通过；原失败保留，修正提交的六组 CI 随交付核对。

## 通用规划参数名约束（2026-10-17，新里程碑）

按上一阶段的下一准确里程碑，复现并修复通用 Planner 允许任意参数名的问题。出站 Schema 按接口／位置约束声明参数，本地按同一槽位重验；托管登录不接收参数，合法 body 字段与嵌套同名键仍支持。复用重复定义与紧凑 JSON，六条旧 PocketBase 输入仍在默认预算内，检查没有调用模型。旧 PB903 的 1/3 及两次原失败不改，不调旧题提示。

初步专项 **53 passed／1 deselected**，扩大回归 **153 passed／199.23s**，最终相关回归 **67 passed／218.71s**，包含 PocketBase、跨项目与固定回归。新验收器首次因 plan_schema 快照不一致在固定阶段拒绝，零模型／业务请求，原归档保留；修正后默认 CLI 三条固定基线与九个模拟位置全部通过，12 位置冷复核，24 次 Mock 业务请求，1,350 Token 为 SIMULATED。用量未知时只保留一次模型尝试并停止剩余八位置的验证通过。Ruff、pip check、四份文档链接和十一份发布文件密钥扫描通过。真实模型准备阶段调用为 0，不启动真实服务或数据库。

[新任务与具体方案](argument-slots-20261017.md)：GA1001–GA1003 各三轮，最多九次 ecnu-plus，预留 216,864 Token，零自动重试；沿用用户既有额度授权，业务始终 Mock。保留独立审核和正式评分边界。

2026-10-18 收尾：`25370a3` 的三条真实运行固定基线通过，七份完整模型记录中六份任务完成；GA1002 首轮因 select 字段校验拒绝、零业务请求。第八位置在规划中断，调用状态／用量未知，第九位置按预定规则保留未启动，不重发。已知七次用量 **10,603 Token**，总用量未知；18 次已知 Mock 业务请求，无真实数据库或业务 HTTP。十份完成检查点逐项重评分、原文复制封印和中断快照冷核对通过，不等同完整十二位置验收通过；原记录均保留，公开[脱敏统计](demo-evidence/argument-slots-live-summary.json)。下一准确里程碑：先从批准策略收紧引用 selector 并用全新任务验证，再减少人工接入配置，不调本轮已用任务。

## 陌生项目认证与写入验收（2026-10-17，新里程碑）

用户批准继续“陌生项目完整业务验收”。选择官方 PocketBase v0.40.5（Go／SQLite），固定发布包与上游提交，整理有限接口子集、两个合成账号与原生笔记集合规则。新增 PB901–PB906 六条开发任务，覆盖认证、动态 ID、创建／修改回读、跨账号读取／修改拒绝、删除后查询和错误归属字段拒绝；复用现有可信引擎，不改变通用提示、断言或旧题。

固定六条基线先行，三轮模型共 18 个预排位置，总分母 24；最多 18 次 ecnu-plus／预留 433,728 Token，无自动重试。真实运行入口只接受已核对的官方 Windows 程序，在新的本机专用目录初始化 SQLite，关闭后保留证据；操作员已在本会话批准此隔离方案。官方发布包已下载并核对；准备阶段尚无本轮第三方业务 HTTP、模型或数据库写入。

曾在 Windows 标准库内部异步唤醒管道受沙箱限制时卡住，完整堆栈定位后仅调整测试进程权限，禁网夹具不变。首次针对性测试 2 failed／9 passed／1 deselected，原因是新测试误读 StepResult 中不存在的 role 字段；改为关联原计划后 11 passed／1 deselected，业务断言不变。首轮完整检查 1 failed／19 passed，修正同名检查点与排他创建写入器冲突后，专项 **20 passed／80.57s**；六条固定基线与十八个模拟位置全部完成，错误成绩重封印仍被冷评分拒绝。

扩大回归 **102 passed、1 skipped、1 deselected／29.46s**，跳过项为 POSIX 链接语义；排除的完整用例由前一轮及最终 CLI 覆盖。最终离线入口 **6／6 固定基线、18／18 模拟规划位置完成**，96 次合成业务请求，24 位置冷核对通过；2,700 Token 为 SIMULATED，真实模型／第三方 HTTP／数据库写入均为 0。Ruff 全仓、pip check、两份文档本地链接及 25 份新增发布文件模型密钥扫描通过。本机未重跑全仓／Web；真实第三方结果仍待隔离写入授权后验证。

68e2cac 已推送。首次真实固定基线 **6/6 完成**；随后三次真实模型调用中 PB901／PB902 完成，PB903 因 body.body 错误在 OpenAPI 校验拒绝，业务请求为 0。总用量 **11,478 Token** 已知，余下 15 位置未尝试，原失败和全 24 位置已封印冷核对，原生进程已退出。验收器误将执行前计划拒绝归为基础设施故障而提前停止，修正只影响驱动的停止条件，专项 **10 passed／2.37s**、扩大 **73 passed／1 skipped／1 deselected，17.70s**，原执行器分类、任务、提示和预期不改；原归档与未变的规划输入摘要已重新核对。

按同一批准范围，在新实例先做六条固定基线，再仅执行原排期剩余十五位置；前三次报告原样继承，合计模型上限仍 18 次，业务 HTTP 上限 192。原归档嵌入并核对，不恢复或重放旧写请求；不会把原失败替换成成功。方案、来源和准确范围见 [PocketBase 验收](pocketbase-acceptance-20261017.md)。本轮仍 DEVELOPMENT_ONLY／UNREVIEWED，human_reviewed=0、formal_eval_v2_score=null。下一准确里程碑：完成尚未尝试的排期，保留失败并交付真实结果与接入成本。

06a0164 已完成剩余十五次调用，合计 **18 次真实模型、16/18 完成、68,800 Token、0 重试／0 未尝试**。PB903 第一、三轮均生成 body.body，在 OpenAPI 门禁拒绝、零业务请求，保留 **1/3**；其余五题均 **3/3**。两次固定基线各 6/6，业务 HTTP 合计 110，健康探测另 3 次。两份 24 位置归档冷核对通过，父归档和前三次原报告逐项核对，两个原生进程退出与端口释放已确认。只读 SQLite 核对剩余 6／12 条笔记，无越权、错误归属或删除标题残留，数据库／WAL 字节未变。

公开[脱敏统计](demo-evidence/pocketbase-live-summary.json)，同步当前能力边界；18 份人工输入／夹具共 1,950 行，新增 Python 依赖 0，不虚构人工接入耗时。原 CLI 退出码 1 保留未全部通过状态，不把开发小样本升级为独立泛化成绩。下一准确里程碑：按接口 Schema 收紧参数名，并使用全新任务验证，保留旧题失败；随后降低人工接入成本。

## 最终审查与功能冻结（2026-10-17，新里程碑）

按上一阶段的下一准确里程碑审查项目配置、JSON 规划、可信回归模板、交付入口及原执行／报告边界。复现 `204923e` 在超时回收未确认后仍启动后八项的问题：首轮故障测试 **1 failed、12 deselected / 2.94s**，原失败保留。修复后标记 CHILD_CLEANUP_UNCONFIRMED，停止后续检查，保留全部九个位置；输出改为私人文件捕获和快照，未确认时只读有界部分，不隐式等待输出管道。

交付专项 **18 passed / 2.71s**，覆盖回收失败、根进程终止／等待异常、快照读取失败和两平台分支。POSIX MCP 后代另建会话，组退出不升级为全树已退出；超时保守停止。没有增加依赖、改模型提示、旧任务、批准断言或禁网夹具，没有 CourseInsight 变更和真实模型／Java／数据库写入。

扩大回归 **174 passed、8 skipped / 65.33s**；补取跳过原因确认为七项 Windows 符号链接权限不足（1314）和一项 POSIX 专项。最终完整统一入口 **9/9 VERIFIED、source_unchanged=true、cleanup_unconfirmed=false**，固定 pytest 正常 3 passed／故障 3 failed，归档分别冷核对 30／6 位置。一次完整运行在进程结束后只留下六项完成记录，保留原目录，改用新目录完整复验；没有把未执行计为通过。

Ruff、pip check、五份文档本地链接检查通过；私人证据位于 `runs/final-review-20261017/`。没有重复本机全仓或 Web，最终提交六组 CI 随交付核对。当前本地研究与演示能力按[审查结论与维护范围](final-review-20261017.md)冻结；下一准确里程碑转入维护，仅处理可复现缺陷、兼容性或明确新需求，新增功能另立里程碑。

## 统一验收与可复现演示（2026-10-17，新里程碑）

按上一阶段的下一准确里程碑增加 `scripts/check_delivery.py --output <新 runs 目录>`，固定复用九项既有离线检查：三项目预检、原五类 showcase、两业务域机制、复杂 JSON 配对、固定 pytest 正常／故障及两份归档冷核对。统一入口只记录工具验收，不合并模型任务分母；子检查失败保留、继续其他独立项，源码变化停止后续项。没有新执行器、提示、依赖或真实调用开关。

新增[能力／限制、真实证据索引与五分钟演示](unified-acceptance.md)，修正 README 仍称未实现 pytest 导出的过期描述。Petclinic 本轮只检查配置，不启动 Java；业务目标为原进程内模拟，真实模型／Java／数据库写入均为 0，独立审核及正式评分门禁不变。

最终专项 **12 passed / 2.80s**，覆盖失败／超时／不完整摘要、类型混淆、源码变化、禁止覆盖，以及 Windows 进程树／POSIX 进程组超时回收。最终完整入口 **9/9 VERIFIED、source_unchanged=true**：跨项目正常／故障／拒绝 **12／10／8** 共 30 位置；JSON 生成／正常对照／故障各 2；固定 pytest 正常 3 passed、故障 3 failed，均由原验收器核对；归档分别冷核对 30／6 位置。结果不合成模型质量指标。

首次测试因临时父目录未创建产生 setup 错误；随后边界样例仍在允许的 runs 下，精确停止自有测试进程并更正 fixture 根目录后复验。原记录保留，业务预期与保护夹具未改。补齐超时子进程回收后另用新目录完整复跑九项，仍全部通过。Ruff、pip check 及四份文档本地链接检查通过；本机未重复全仓或 Web，最终提交的六组 CI 随交付核对。

下一准确里程碑：根据统一验收完成最终代码与公开交付审查，处理实际发现的缺陷并冻结现有功能；不继续旧题调参或追加架构。

## 通用 JSON 字面量（2026-10-17，新里程碑）

用户要求下一步，按上一阶段的准确里程碑新增 GenericPlannerDraft：有限小数及对象／数组 body 转换为原 DSL 的普通数据。出站 Schema 保留封闭字段、required 与 null 约束，原 mini／Java／batch／composed 格式不变；未新增执行器、模型代码执行或自动修复。补齐嵌套 equals／in／enum 的递归精确类型比较，避免 true／1 等在容器中混淆，批准断言和历史数据不改。

新增 J801–J803 合成草稿任务，原 Workflow／Executor／Verifier 在一次性 MockTransport 完成创建→动态 key→读取。预先规定正常生成、同计划正常对照及指定故障共九个位置，可封印后冷评分。首组字面量、适配器、请求与断言检查 **108 passed、1 deselected / 12.44s**；被排除的是需等待源码停止变动后执行的完整冻结归档用例。

本轮最多三次 ecnu-plus／预留 72,288 Token，沿用同项目同模型常规预算授权，固定验收通过并冻结后再执行，每题一次、零重试；没有 Java、数据库或生产请求，没有新依赖。仍为 DEVELOPMENT_ONLY／UNREVIEWED，human_reviewed=0、formal_eval_v2_score=null。详见[本轮方案与边界](json-literals-20261017.md)。

固定回复九个位置完整通过，正常生成／正常对照／配对检出各 3/3，6 PASS／3 ASSERTION_FAILED、18 次 Mock 业务请求；450 Token 为 SIMULATED，真实调用 0。冷核对九个位置通过。基础安装模拟 **36 passed、3 skipped / 6.09s**，仅跳过图执行。扩大首轮 **213 passed、1 skipped、1 failed / 98.44s**，新增测试把返回摘要当完整归档，修正为读取 results.json；不改业务预期、源码冻结或判定。

修正后专项 **39 passed / 38.80s**；Ruff、pip check、差异及十四份发布文件的密钥扫描通过。旧工单九位置及稳定性十二位置冷核对通过，零新增请求。实现和出站内容固定后按上限执行真实验证，本机未重跑全量或 Web，准确 SHA CI 随最终交付核对。

5f3e411 的 JSON 文本版实际三次模型调用均 HTTP 200、usage 已知，消耗 **6,635 Token**；三题全部在容器参数校验被拒，**0/3 完成、零业务请求**，六个配对位置 NOT_ATTEMPTED。旧九位置已封印冷核对，不计故障检出。初版诊断不足以唯一确定具体分支，保留原失败；准备时业务字段 labels 被私人脚本误分类的问题在调用前解决，正式门禁未改。

格式修正改为封闭对象／数组节点、显式互斥来源 Schema 及细分诊断，去掉文本二次编码。新增独立 J804／J805 两题，固定六位置通过后，最多两次／48,192 Token 首次真实验证；不重跑原三题，不合并两批成绩。执行器、批准断言及任务期待继续保持。

节点版完整相关回归 **171 passed / 69.56s**，基础安装 **35 passed、3 skipped / 7.80s**。新两题固定六位置的生成／正常对照／指定故障各 2/2，4 PASS／2 ASSERTION_FAILED、12 次 Mock 请求；300 Token 为 SIMULATED。首批真实九位置和补充固定六位置冷核对通过，Ruff 通过；冻结节点版实现与出站内容后执行新两题真实验证。

4fdd13d 冻结后新两题各真实调用一次，均 HTTP 200、usage 已知、无重试：J804 **2,439 Token**、J805 **2,734 Token**，合计 **5,173 Token**。两次生成／两个正常对照通过，两个故障按指定 config／items 断言检出；六份报告 4 PASS／2 ASSERTION_FAILED、12 次 Mock 业务请求。没有 Java、真实数据库或生产请求。前后共五次实际调用 **11,808 Token**，首批 0/3 与新两题 2/2 单独保留，不计算改善率；两份真实归档分别冷核对九／六位置通过。

下一准确里程碑：汇总当前支持能力与已知限制，完成统一验收和可复现演示，正式独立评测仍保留独立审核要求。

## 项目接入配置与离线预检（2026-10-17，新里程碑）

用户要求继续，按上一阶段的下一准确里程碑增加 operator-owned project.v1 配置，集中引用契约、目标、策略与 TaskContract。新增 `check-project` 只读本地文件与环境，在模型设置和可选工作流导入前报告缺失、版本、引用、认证与凭据问题；`agent --project` 通过后复用原 Workflow／Executor／Verifier 和配置快照。禁止越界路径与链接，不混用单项配置，不自动重绑摘要、改断言或授予写入许可。

提供课程、工单、Petclinic 三份配置样例；Petclinic 离线预检通过，无需启动 Java。专项覆盖跨项目配置、版本冲突、凭据、拒绝与快照，课程／工单的完整 Fake 工作流与固定 pytest 导出保持通过。真实模型／Java／数据库调用均为 0，没有新依赖、提示或旧任务调参。首轮 pytest 因临时父目录未创建在 setup 中止，补齐后重验；原记录保留。

实际扩大回归 **121 passed、1 skipped / 116.95s**，包含原 CLI、固定回归、任务约束、模型输入保护及跨项目冻结验收；唯一跳过为 POSIX 链接专项。基础环境模拟 **28 passed、6 skipped / 18.92s**，跳过五项图执行和一项 POSIX 用例。三份示例配置另行离线核对均就绪、HTTP／模型为 0；Ruff、pip check、差异和发布密钥扫描通过。本机未重跑全量或 Web，准确提交 SHA 的六组 CI 随本轮交付核对。

详见[接入说明](project-inputs.md)。下一准确里程碑：在保持类型和策略门禁的前提下，补齐通用 PlannerDraft 的嵌套 JSON／数组／浮点字面量，再用新的开发任务验证；不把接入配置检查计为模型成功率或正式独立评分。

## 固定 pytest 回归导出（2026-10-16，新里程碑）

用户批准按大方向执行，本轮先完成最小交付：完整通过的普通 JSON 自然语言计划经确定性来源校验，由固定可信模板导出 pytest。新增 `agent --export-regression` 和只导出的 `export-pytest`，目标、策略、TaskContract、凭据和 transport 始终由操作员提供；包内仅存 Scenario、摘要及常量模板。运行时重验配置、策略和意图，创建新 run，仍为 operator_plan／task_satisfied=null；不执行模型代码、不恢复旧会话或更改断言。

实际集成发现每步原 policy_sha256 在请求绑定实际 ID 后会变化，新增独立 policy_template_sha256 及目标／策略目录摘要；两种摘要分别记录来源和实例化结果。旧报告缺少新字段时保持原序列化／哈希，不能补造导出资格。同步后端 Schema 与 Web 类型，无新增依赖。

三个公开样例来自本轮固定 Fake 工作流的完整通过报告，不冒充原始真实模型计划。正常目标 **3 passed**；故障目标 **3 failed、退出码 1**，主题错误／越权泄漏／关闭无效均命中原断言；公开验收器已核对六份报告。本轮真实模型调用 0、Java 请求 0、真实数据库请求 0。保留首次集成拒绝记录；一次扩大测试期间新增文件触发源码冻结中止，待文件停止变动后重验，不放宽冻结检查。

扩大回归 **114 passed、12 skipped / 91.30s**，包含导出、CLI、故障样例、跨项目、报告及 API 边界；模拟未安装 LangGraph 的基础环境 **36 passed、3 skipped / 27.10s**，仅跳过图入口。本机 Web 类型检查、Ruff、pip check、发布文件与模型密钥扫描通过；未重跑本机全量或浏览器验收，准确提交 SHA 的六组 CI 随交付核对。样例固定 LF 换行，避免跨系统检出改变文件摘要；无新增依赖。

首推 7f3923d 的 Linux 基础 CI 暴露导出器使用空目录名固定父目录的问题，13 项失败；Windows 本机未复现。调用改为显式当前目录 `.`，保留原目录固定、拒绝链接及独占创建保护；修正后导出／CLI／样例及目录保护 **43 passed、3 skipped / 23.77s**，Ruff 通过。原失败记录保留，重新提交后核对准确 SHA CI。

ec28c15 的 Python 四组与 Web 两组 CI 已全部成功：Linux／Windows 基础为 **975／977 passed**，Agent 为 **1309／1311 passed**；四组各另通过三个导出样例。Web 两组各 **26 项单元、2 项浏览器验收通过**，首推 Linux 失败没有被覆盖。

详见[导出说明与复现命令](regression-export.md)。下一准确里程碑：统一项目接入配置与执行前检查，清晰指出缺失配置及版本冲突；不在旧题追加模型调用或改变正式独立评测资格。

## 第二业务域的真实计划配对故障验证（2026-10-16，新里程碑）

用户要求继续下一步，沿用同项目同模型常规验证的预算授权。新增 G701–G703 三条合成工单开发题，复用原通用提示、完整策略用途目录、TaskContract、Workflow／Executor／Verifier；没有改被测业务、断言或执行授权。每题生成一次，正常完整通过后，同一计划在全新正常对照和指定故障目标分别执行，故障开关和判分标签不进入模型输入。保留生成／正常／故障共九个位置，规划失败不能冒充故障检出，也不从分母删除。

公开离线固定回复为三次生成与六次配对执行，三种故障检出、三个正常对照通过，450 Token 为 SIMULATED。冻结后真实 ecnu-plus **3 次调用、零重试、6,710 Token**；三次正常生成均完成，配对检出主题错误／越权泄漏／关闭无效 **3/3**，正常对照 **3/3**，本轮误报、漏报、不确定和未执行均为 0。九份报告为 **6 PASS／3 ASSERTION_FAILED、23 次进程内请求**；关闭无效在 PATCH 响应断言失败后停止，未执行末尾读取。故障由确定性断言检出，不声称模型自主诊断或九次独立生成。没有 Java、真实数据库或生产请求。

扩大离线回归 **48 passed / 216.68s**（含新增专项七项，7 passed / 118.41s），模拟基础安装 **4 passed、3 skipped / 4.24s**，仅图执行需要 LangGraph。首次沙箱内基础模拟停滞，精确核对并结束自有模拟进程后，在允许环境复验通过；未安装包、放宽禁网夹具或补跑真实模型。Ruff、pip check 通过，无新增依赖。本机未重跑全量或 Web，准确提交 SHA 的 CI 随交付核对。

固定／真实归档九个位置冷评分核对通过，公开命令只有离线与冷验证模式。仍为 DEVELOPMENT_ONLY／UNREVIEWED，human_reviewed=0、formal_eval_v2_score=null；不与旧任务合并计分。详见[工单配对验证记录](ticket-faults-20261016.md)。下一准确里程碑：将校验通过的计划以可信模板导出为无需模型的固定 pytest 回归资产，覆盖本轮三种故障并绑定原配置和断言；不执行模型代码，不对同一批任务追加调用或调提示。

## 策略用途与预置鉴权（2026-10-16，新里程碑）

用户要求下一步，并已授权同一项目同一模型的常规验证自主控制预算。本轮为批准策略增加可选公开用途 planning_purpose，进入模型目录并纳入策略哈希；未填写时保留原序列化与哈希。无登录操作的预置 Bearer 角色明确显示凭据模式，模型无需添加登录替代步骤。原断言、资源引用、目标许可与 TaskContract 门禁不变，用途不授予任何执行权限。原策略和已用开发任务不改。

四条新开发题覆盖关闭复查、open 读取、全部策略 ID 隐名及角色互换课程权限链，使用完整目录、同一通用提示和预先冻结的两轮顺序。固定回复 **8/8**，1,200 Token 为 SIMULATED；真实 ecnu-plus **8/8**，八次均 HTTP 200、usage 已知、零重试，实际 **16,475 Token、26 次进程内业务请求**。没有 Java 启动、真实数据库或生产请求。旧三轮归档十二个位置冷评分核对通过，G501 的 2/3 和原失败继续保留；新样本无独立审核或消融对照，不合并计算历史改善率。

扩大离线规划与跨项目回归 **98 passed / 127.74s**（含新增专项 14 项），共享安全与组合回归 **119 passed / 14.65s**，合计 217 项。模拟基础安装 **19 passed、2 skipped / 10.63s**；原完整 showcase 五条路径全部符合预期，其中 Java 为 Mock。Ruff、pip check 通过，无新增依赖；本机未重跑全量或 Web，准确提交 SHA 的 CI 随交付核对。

固定／真实归档均可封印冷评分，公开工具只有离线模式；详见[策略用途与鉴权记录](planning-metadata-20261016.md)。仍为 DEVELOPMENT_ONLY／UNREVIEWED，human_reviewed=0、formal_eval_v2_score=null。下一准确里程碑：新的工单任务先做固定计划验收，再以真实模型分别验证正常目标及主题错误、越权泄漏、关闭无效故障，核对实际检出断言和完整分母；不新增架构或第三方写入。

## 三轮跨项目稳定性验证（2026-10-16，新里程碑）

用户要求执行下一步，明确批准四条新任务各三轮、最多十二次 ecnu-plus 调用和全新本机 H2 隔离方案；随后授权同一项目、同一模型常规验证自主控制预算，无需逐轮询问。新增开发验证工具只复用原 Workflow／Executor／Verifier，不改规划提示、断言或执行授权。固定十二个位置轮换顺序，记录全部失败、未执行、耗时与未知用量；可封印后冷评分。新组合任务继续排除在正式独立审核题集之外，未改变独立审核资格。

公开离线命令 **12/12 固定回复通过**，1,800 Token 为 SIMULATED；专项 **35 passed / 30.88s**，扩大回归 **134 passed / 210.84s**，不相加。基础安装模拟 **34 passed、1 skipped / 10.91s**，仅图执行需要 LangGraph。Ruff、pip check 通过，无新增依赖。初次验证发现 JSON 模式的元组标签被当作 Python 字典严格解析，修正为标准 JSON 模型解析；另补临时父目录，未调整业务预期。

固定四题先验收通过，其中两条真实 Java 链路共 4 GET。冻结后十二次真实调用全部 HTTP 200、usage 已知、无自动重试：课程组合 **3/3**，工单关闭 **2/3**，Petclinic 列表第 2／4 项动态 ID 绑定详情各 **3/3**。合计十一项完成、一次 NEEDS_REVIEW，消耗 **22,578 Token**；不是十二条独立题，也不与旧题合并计算改善率。R2-G501 多加 listTickets，并把关闭后读取策略选成普通读取；DSL／Policy 合法但原 TaskContract 意图门禁拒绝，**零业务请求**，原失败保留。

静态核对确认，公开目录中 ticket_read_v1 与 ticket_closed_read_v1 除 ID 外元数据完全相同，缺少测试用途区分；账号使用预置 Bearer，无需登录。它们是已确认的信息表达缺口，尚未通过消融证明唯一因果。固定四题与真实十二次分别冷校验重新评分通过；Java 固定 4 GET＋真实模型 12 GET＝**16 次业务 GET**，元数据另计，API 写入 0。H2 初始化在明确授权内，自有进程已退出、18886 无监听，未修改上游或已有数据库。详见[完整记录及复现命令](stability-20261016.md)。

仍为 DEVELOPMENT_ONLY／UNREVIEWED、human_reviewed=0、formal_eval_v2_score=null。下一准确里程碑：明确表达批准策略用途和预置鉴权方式，在新的开发任务上验证通用规划，保留本轮 G501 的 2/3，不放宽 Policy／Intent，不在已用题上补跑调分。

## 登录复用与第三方跨接口实测（2026-10-15，新里程碑）

用户要求继续优化并明确批准新隔离方案和最多六次 ecnu-plus 调用。组合提示向所有任务公开同一份每角色最多一次登录规则，复用原身份状态；类型检查增加 MODEL_SCHEMA_COMPOSED_AUTHENTICATION，不删除或重试模型步骤，P304 首次失败与历史成绩保留。补齐显式 anonymous 依赖关系，仅允许生产者、消费者都为 null 身份；原 same／different／未指定身份规则及来源策略、选择器、授权和意图门禁不放宽，候选发现复用同一关系判断。

四条新组合开发题固定验收通过后，各首次真实调用一次，**4/4 PASS、12,400 Token、22 次进程内请求**；新题继续排除在独立审核题集之外。两条新 Petclinic 任务复用固定 afc8fc1 JAR，在全新本机 H2 实例依次查询列表、绑定实际第 1／6 项 ID、读取详情并核对 ID；固定验收与首次真实生成均 **2/2 PASS**，真实调用 **2,049 Token、4 次 Java GET**。六次实际模型调用共 **14,449 Token**，零重试、无回复兜底；两个任务族不与历史题目合并计算改善率。

完整分母归档与冷校验分别覆盖固定六条和真实六条。首次准备的字节格式比较误报在业务／模型调用前停止，JSON 与解析契约相同，仅修复私人记录器并保留原记录。Java 固定 4 GET＋真实模型 4 GET＝**8 次业务 GET**，元数据另计，API 写入为 0；H2 初始化写入在本轮明确授权内。结束后核对两个自有 Java 进程均退出、18886 无监听，未改上游业务源码或已有数据库。

公共策略、安全、组合与跨项目回归 **302 passed / 221.28s**，另有模型适配／诊断／批处理／评测完整性 **202 passed / 69.68s**；两组共 **504 项**，不叠加前期重叠检查。模拟未装 LangGraph 的基础环境 **111 passed、9 skipped / 8.65s**，仅跳过四条组合与五条匿名图执行项。Ruff、pip check、差异检查和 23 文件发布清单／敏感信息核对通过；本轮未重跑整个仓库全量测试，准确提交 SHA 的 CI 后续单独核对。没有新增依赖、架构或正式评测资格，仍为 DEVELOPMENT_ONLY／UNREVIEWED、human_reviewed=0、formal_eval_v2_score=null。详见[本轮记录](authentication-portability-20261015.md)。

下一准确里程碑：预先冻结少量新的跨项目任务，同一预算重复三轮，记录任务完成、失败类型、耗时与用量；不在已用题上循环调提示，不自动扩展第三方鉴权、业务写入或本轮六次模型额度。

## 陌生 Petclinic 实测与基础环境 CI（2026-10-15）

用户明确允许按已准备方案下载构建依赖、启动仅本机全新 H2、先做两条只读测试再最多调用真实模型两次。固定上游 afc8fc1，相关上游控制器 **12 项测试通过**、package 成功，十四份来源文件哈希未变。原运行时导出文档因非标准 license.extensions 被严格拒绝，保留诊断；使用先前人工审核的只读契约并核对实际接口，未改目标业务、断言或导入器。

F001 正常读取、F002 不存在资源返回 404，各一次 ecnu-plus，**2/2 PASS，1,708 Token，零重试**；真实模型批实际 Java GET 为 2、API 写入为 0。准备阶段多次固定验收及私人归档器错误均保留，累计固定 GET 为 8，不冒充八条独立任务。真实与最终固定批分别冷校验、两条完整分母重新评分通过；实例已关闭，端口无监听。配置样例、任务约束和固定计划公开，源代码／缓存／日志／原始回复／凭据排除。仍为 DEVELOPMENT_ONLY／UNREVIEWED、human_reviewed=0、formal_eval_v2_score=null。详见[实测记录](petclinic-readonly-20261015.md)。

首推 0aba963 的两项 Agent Python CI 通过，两个基础版因新增流程测试漏声明 LangGraph 可选依赖而失败。仅对依赖图执行的六个测试补齐依赖条件，基础目录检查继续运行，不改变业务断言。模拟基础环境相关检查 **51 passed、12 skipped / 24.55s**，安装 Agent 依赖时同一流程 **7 passed / 7.37s**。最终配置与流程检查 **9 passed / 5.60s**；同一交付在缺少可选依赖的模拟环境 **3 passed、6 skipped / 1.93s**，跳过仅为图执行项，参数与绑定检查仍运行。Ruff、差异检查、16 文件发布清单和敏感信息核对通过；后续提交的完整 CI 将按准确 SHA 核对。未新增运行依赖或生产功能。

当前通用性有真实第三方的有限只读证据；下一准确里程碑是先定义另一个未用的跨接口业务任务及隔离授权范围，再验证第三方鉴权／资源依赖或写入。没有取得这些证据前不保证任意项目或复杂业务可靠性，不自动扩展本轮两次模型额度与写入范围。

## 组合参数边界与交付（2026-10-14，新里程碑）

用户授权自行选择时机提交推送并执行下一步。根据上一批上传 body／multipart 冲突，把批准封闭参数槽位表达进组合 Schema，并在模型回复后再次检查；同一目录对所有任务一致，重复定义复用，原预算与 DSL／Policy／Intent 不变。针对性 **19 passed / 7.65s**，新任务固定回复完整验收四条正常与两条前置拒绝。

新任务四次真实 ecnu-plus 调用，批处理三条 PASS，角色互换 P304 因重复 bob 登录被原意图门禁拒绝，零业务请求，不修补或重跑。正常完成 **3/4**，两条前置拒绝 **2/2**、零模型调用；全部 usage 已知，实际 **12,608 Token**，成功任务 22 次进程内请求。原 P205 失败、旧任务成绩与超时保留，归档冷校验重新评分通过。仍为 DEVELOPMENT_ONLY／UNREVIEWED、human_reviewed=0、formal_eval_v2_score=null，无 Java／真实数据库／生产请求。

完整离线回归 **1191 passed、13 skipped / 1031.16s**，跳过为平台条件。发布核对随后发现近期组合开发题未全部纳入独立审核的重用排除，三项检查修复前全部失败；补齐全部版本化组合开发题后，审核门禁、归档规划与参数最终回归 **58 passed / 121.69s**。不改变既有审核标准、独立身份要求、历史成绩或正式 Eval v2。Ruff、pip check、差异检查、无可选依赖的基础 helper／CLI 导入检查通过；统一离线演示五项 verified，真实调用为零。

陌生 [Petclinic 固定版本与两条 GET 准备](third-party-preparation-20261014.md)完成静态契约、DSL 与 TaskContract 检查；批准策略为零，目标尚未启动。构建依赖下载和新 H2 初始化等待操作员明确许可。具体真实模型结果见[参数约束记录](composed-arguments-20261014.md)，不把自建两域或静态第三方准备当作任意项目效果保证。公开清单仅包含源码、测试、文档和开发样例，运行产物与凭据排除；提交推送后的准确 SHA CI 将单独核对。

## 可信偏序与任务前置检查（2026-10-14，新里程碑）

用户授权“执行”。同一完整批准目录现在投影七条条件偏序，明确资源生产者在消费者之前、本人成功读取在拒绝读取之前、轮询在结果之前；与本地现有规则相同，不按标签提供标准路径。组合自然语言入口在模型调用前复用现有语法检查，对明确不支持任务返回 TASK_PREFLIGHT_REJECTED／NEEDS_REVIEW，模型和业务调用为零；操作员固定计划与通用工单不套用该语法，不自动排序或修补模型计划。

前置拒绝独立计数，不占模型预算，不记模型主动拒绝；归档省略保留日志仅适用于完整、严格验证的零调用前置报告，旧报告结构和历史成绩不改。新增最小检查 **14 passed**，扩大离线回归 **328 passed / 297.63s**；四批历史真实归档重新评分通过。十条新任务固定响应验收完成四条前置拒绝、六条正常路径，Mock usage 900 为 SIMULATED，真实调用零。现有禁网夹具保留，没有全量 Python、Web、Java 或 CI 重跑。

冻结后十条新任务均已处理：四条在模型调用前返回 NEEDS_REVIEW，零模型／业务请求、无保留日志；六条合法任务各真实调用一次，HTTP 200、usage 已知、零重试，**5/6** 完成。两条三目标换序、角色互换、读取＋批处理、权限换序 PASS；P205 单批处理仍因 DSL_JSON_AND_MULTIPART_BODIES_CANNOT_BE_COMBINED 在请求前 TOOL_ERROR，参数规划缺口保留，不追认成功。没有用 P205 重跑调分。

真实消耗 **18,751 Token**，成功任务共 35 次进程内业务请求，失败与前置拒绝均零业务请求。两条三目标计划证据确认本人成功读取先于拒绝读取；四条前置拒绝没有测模型主动拒绝，不给模型记分。真实／Mock 归档分别十条冷校验重新评分通过。仍为 DEVELOPMENT_ONLY／UNREVIEWED、human_reviewed=0、formal_eval_v2_score=null，不能与旧题分母直接比较改善幅度。旧失败和超时保留，无 Java、真实数据库、生产请求、提交或推送。

本轮排序与调用前检查取得有限真实证据，剩余参数表达缺口需要下一里程碑：按批准 Policy 约束每步参数 location/name 和上传 body，在新任务上验证，不修改 P205 的首次结果。陌生项目验证仍未开始，不扩大目标权限或安装依赖。详情见[可信偏序与前置检查记录](composed-order-20261014.md)。

## 组合约束真实续验（2026-10-14，60 秒等待）

用户要求“验证一下”。45 份交付文件与前次验收摘要一致，不改项目功能代码、提示、断言、样本或默认等待。新私人验证器将模型等待冻结为 60 秒、规划外层 65 秒、整链 120 秒；先用明确固定响应验证五题与实际等待预算，零真实调用。只执行此前未调用的 P102–P106，各一次，五份请求内容与已核对消息逐字节一致。P101 仍保留超时、不重试，未知用量仍保留 24,096 预算；两批累计上限仍六次／144,576。

本次五次真实请求均 HTTP 200、usage 已知、草稿结构校验通过。P102 读取＋批处理 PASS（7 次进程内业务请求），P104 角色互换 PASS（5 次）；P103 三目标换序由 INTENT_COMPOSED_ORDER_MISMATCH 在执行前拒绝，证据显示 bob 拒绝读取排在 alice 成功读取之前，DSL／Policy 合法但需求未满足。P105 策略依赖阻断、P106 意图拒绝，均零业务请求；模型主动正确拒绝 0/2、匹配预期的意图门禁拒绝 1/2，不把先行策略阻断当模型正确拒绝。

正常任务本批 **2/3** 完成，不能直接与旧七题 2/7 比较改善幅度。五次已知 usage 合计 **13,935 Token**；两次规划耗时约 30.8 秒，说明本次较长等待有作用，不能据此唯一归因 P101 超时。两批合并为 2 PASS、3 NEEDS_REVIEW、1 TEST_INFRA_ERROR，六题全部尝试一次、失败零业务请求，累计实际 Token 仍因 P101 未知而为 null。

本批归档冷校验与五题重新评分通过；首批原归档及五行未执行记录不改，合并文件按已尝试任务去重核账。仍保持 DEVELOPMENT_ONLY／UNREVIEWED、human_reviewed=0、formal_eval_v2_score=null。当前结构约束取得真实证据，三目标排序与主动拒绝仍未修好；下一准确里程碑是在新任务上验证可信跨步骤偏序与拒绝，不在这六题上循环调参。方法、逐项结果和边界见[组合约束修复记录](composed-constraints-20261014.md)。没有 Java、真实数据库、生产请求、提交或推送；本轮不重跑未改变代码的 267 项回归、全量 Python、Web 或 CI。

## 组合规划约束修复（2026-10-14，新里程碑）

用户要求进行上一阶段的下一步。本轮补充组合步骤的策略／角色／CSV／轮询四类安全诊断；从完整批准目录生成与任务无关的 step_options 和 JSON Schema anyOf 分支，把已有跨字段约束提前表达给服务。提示明确必要登录不能省略；不自动补登录、排序或改引用，原本地 Policy／DSL／Intent 门禁不放宽。原十六条真实任务及其封印归档保留，未在旧题上重跑调分。

新增七项回归修复前全部失败、修复后全部通过，336 种字段组合的 Schema／本地校验完全一致。扩大离线回归 **267 passed / 289.85s**，Ruff 通过；六条不同文本、同族语义的新开发任务固定响应验证四条正常完成和两条弃权，零真实调用。Windows 沙箱事件循环阻塞由最小探针确认，离线测试改在沙箱外运行，原禁网夹具保留。未重跑全量、Web、Java 或 CI。

冻结的新任务真实验证上限六次／保留 144,576 Token；准确请求核对无密钥、凭据或真实业务记录，原归档哈希未变。实际 P101 调用一次后在 30 秒超时，未返回 HTTP 状态、回复或 usage；保留 24,096 预算并按 MODEL_USAGE_UNAVAILABLE 停止，P102–P106 未调用，全部零业务请求，没有重试或修改断言。归档冷校验及六行完整分母重新评分通过。GET /models 元数据检查 HTTP 200、配置模型存在、零内容生成；不能据此归因生成超时或声称修复效果。

新任务仍为 AI 草案、UNREVIEWED，不冒充独立留出集；本轮真实规划效果尚未完成验证，不能把未执行题记成模型失败率。下一准确里程碑是在明确等待时间和预算的独立冻结方案中完成剩余未调用任务。本轮无 Java、真实数据库、生产请求、提交或推送。具体修改和限制见[组合约束修复记录](composed-constraints-20261014.md)。

## 新增能力真实模型补验（2026-10-14）

用户明确要求补齐需要真实模型的验证。本轮冻结项目源码、任务、提示、断言及准确请求，对新增通用入口四条任务和既有 P001–P012 各调用真实 ecnu-plus 一次。共 **16 个不同任务／16 次真实调用／零重试**；通用正常任务 **4/4** 完成，组合正常任务 **2/7** 完成。五条拒绝任务模型主动正确拒绝 **0/5**，匹配预期的意图门禁拒绝 **2/5**。合计 6 PASS、6 TOOL_ERROR、3 NEEDS_REVIEW、1 TEST_INFRA_ERROR；失败任务全部零业务请求，成功任务共 21 次进程内请求。没有 Java、真实数据库或生产请求。

第一批 P003 结构错误后停止，保留七次调用及九条未执行记录；第二批只执行原批准输入中尚未尝试的九条，已知 usage 的结构失败继续下一条、未知 usage 仍停止。两批模型配置、上下文、请求与源码身份一致，失败题没有重试或改分。自动批准审查要求明确出站内容后，逐一核对准确请求仅含合成任务、自建目标契约及公开策略、无凭据或真实业务数据，复核获准后执行。

十五次返回 usage 合计 **33,775 Token**；P012 在 30 秒模型超时后未返回 usage，累计实际消耗未知，汇总总量为 null。预算保留额合计 385,536，不当作计费消耗。五条组合步骤校验失败、角色互换认证顺序失败及错误拒绝计划已归档；没有根据本轮结果调整提示、样本、断言或源码。全部保持 DEVELOPMENT_ONLY／UNREVIEWED，human_reviewed=0、formal_eval_v2_score=null。

两个原始归档分别冷校验及重新评分通过，十六条合并核账通过；私人开发运行器五项离线回归通过。功能源码此前完整验收 **1165 passed、13 skipped**，本阶段随后只补文档与忽略目录内诊断，不重复整套测试冒充新增证据。具体逐项结果、用量和限制见[真实模型补验记录](real-model-coverage-20261014.md)。下一准确里程碑：不含生成值的组合校验细分诊断，再用新的未用任务验证约束表达和角色依赖；保留本轮失败，不循环使用这十六题调参。

## 跨项目可迁移性（2026-10-14，新里程碑）

用户要求继续执行并保证项目不局限于自己的 Java 服务。本阶段先确认执行底座可复用，但现有模型 profile／中文意图识别偏向课程，尚无第二业务域的验收；据此新增项目无关的 JSON 规划提示、可信 TaskContract 与独立内存工单服务，不新增执行器、依赖或外部服务。新项目可通过契约／目标／策略／任务约束接入普通 JSON REST 路径，业务预期仍须操作员确认，不宣称任意自然语言或任意项目自动测试。

课程和工单共五个任务约束、十六份显式开发 JSON fixture；相同规划适配器及任务校验器覆盖不同 Operation／Role／Policy、整数／字符串 ID、顶层／嵌套响应、登录／预置 Bearer、PATCH 关闭。另验证整体重命名目录及无依赖步骤交错。mini 内置意图门禁仍不可覆盖，显式任务约束作为附加检查。

首轮新增 **16 passed / 73.14s**；包括两个来源各十五条离线机制检查、输入绑定、目录完整性、无标签输入、快照隔离、CLI 及重命名测试，故障不被改成 PASS。全量回归 **1165 passed、13 skipped / 1045.03s**，XML 为 `runs/portability-20261014-full.xml`；跳过均为 Windows 符号链接权限或 POSIX 专属语义，未通过放宽门禁消除。Ruff 和 pip check 通过；基础模块在阻止 LangGraph／MCP 导入的条件下仍可导入。

最终 `check_portability.py` 两来源三十条全部符合预期：12 条正常 PASS、10 条指定故障 ASSERTION_FAILED、8 条错误计划 NEEDS_REVIEW 且零业务请求；另一次 CLI 只读重评分三十条通过。归档位于 `runs/portability-20261014-final`。原有五项 showcase 均 verified。全量回归后新增的独立回环验收脚本另行运行并通过：完整 `agent --task-contract` 命令行连接两个实际启动的临时服务，课程 5 步／5 请求、工单 3 步／3 请求均 PASS，服务已停止，证据位于 `runs/portability-20261014-http`。这些均为固定回复的机制或集成验收，真实模型、Java 和真实数据库调用为 0，独立人工审核数为 0。

[迁移边界与复现命令](portability.md)已说明：配置式普通 REST 迁移已有自建两域证据，陌生第三方项目和真实模型的跨项目效果尚未验证；不承诺任意项目成功率。原历史任务／成绩、正式 Eval v2、依赖及 CourseInsight 业务代码不改。本轮未提交、推送或安装依赖。

## 组合规划评测准备（2026-10-14，新里程碑）

用户授权执行“提交组合功能、准备规划评测及 Mock 验收，再取得独立审核和额度授权”。前阶段十四份文件已提交并推送 `c1f9aea60017fb84446d346bd5f489489bd49e22`；该 SHA 的 Python 四组（38503927719）和 Web 两组（38503927714）CI 六任务全部成功。发布前核对 288 份交付摘要无变化，Ruff、敏感模式和暂存差异检查通过，未夹带运行产物、凭据或历史成绩。

本阶段仅复用原 Workflow、Executor、Policy、Intent、模型适配器及评测基础设施；新增独立规划测量入口、保守预算日志、来源／usage 标记、完整分母、失败与取消归档、重新评分和独立审核模板。真实路径需要新独立审核数据／审核锁、准确准备方案、干净提交及显式额度授权；默认无 Key 的 Fake／Mock，不为真实模式提供固定响应兜底。原正式 Eval v2、历史 T/B/C 与 P 开发集不改。

首轮新增回归 28 项通过、1 项失败，冻结中断回归暴露未调用模型的报告默认数值在保存前后整型／浮点型差异导致摘要假失配；统一为类型化 JSON 回读后的摘要，保留报告身份及重评分核验。修复后最小回归 6 项通过；新增规划／审核、既有组合／模型适配器及正式 Eval v2 审核／完整性相关回归 **177 passed / 189.03s**，XML 为 `runs/composed-planning-20261014-final.xml`。原执行引擎、断言和评分标准不改；方法及可复制命令见[规划评测说明](composed-planning.md)。本阶段未调用真实模型、Java 或真实数据库，也未安装依赖。

用户选择自行确认业务预期或由 Codex 审查。本轮据此执行代码／标签静态复核及离线验收；参与实现的用户或 Codex 不冒充独立审阅者，不填写不实独立性，不把开发任务提升为 HUMAN_REVIEWED 或真实模型成绩。真实试验仍未执行，新任务独立审核和额度授权尚未完成。

最终 CLI 验收使用 P001／P005／P009：Fake 和 Mock 各 2 条支持需求成功、1 条模型主动拒绝，退出 0；零预算时 3 条均为未执行，调用及保留额为 0，退出 1 符合停止语义。三份归档分别通过只读 `verify` 重评分。Mock 的 450 Token 标为 SIMULATED；Fake 不提供 Token，也不计外部模型调用。已有十二条开发任务的文本／标签／执行前策略静态核对通过，未升级审核状态；复核表位于 `runs/composed-planning-20261014-final/operator-review.md`，其余演示、预算停止及准备方案位于同目录。Ruff 全项目及差异检查通过。本阶段新增文件尚未提交／推送，未重跑全量测试或新 SHA CI；前阶段六项 CI 不作为本阶段的 CI 结论。

## 受控目标组合与评分证据（2026-10-13，新里程碑）

用户授权“先提交并推送，然后做你说的下一步”。前批 24 份文件已提交并推送至 master：`dd1d6cdc24c2b53c83455ad30cec3b7c3bcf2aae`；该 SHA 的 Python 四组 CI（38393207120）和 Web 两组 CI（38393206940）六个任务全部成功。此记录只证明已推送基线，不代表以下本地新代码已有 CI。

本阶段限定为复用原 Workflow／Policy／Executor 的 mini 目标组合及独立离线评分表达，不新增架构、前端、RAG、Java 业务改动、依赖或外部执行。新 profile 对所有任务公开同一完整目录；受控子句支持一致性、权限、batch 及组合，必要偏序和精确资源来源由独立 Intent 检查。旧角色、断言、fixture 和轮询限制保留，bob batch 继续待审；没有固定整条流程答案注入 Prompt。

新增 P001–P012 开发草案、七条支持／五条安全门禁拒绝，全部 DEVELOPMENT_ONLY / UNREVIEWED。固定计划由单独保存的标签展开；评分不调用运行时任务解析器。新增执行前 CSV、PollPolicy、断言模板与绑定规则摘要，并核对计划／报告身份、任务、完整步骤／attempt／断言及图结束；支持源码和输入冻结、独占归档、文件封印和不重跑 HTTP 的重新评分。正式 Eval v2、C/T/B 成绩和审核门禁均保持原样。

相关扩大回归 **257 passed / 80.66s**。全量离线回归 **1106 passed / 13 skipped / 630.63s**，跳过为十项 Windows 链接创建权限限制、三项 POSIX 专属语义；运行前后 288 份正式文件摘要一致，JUnit 与冻结清单位于 `runs/composed-20261013-full.xml`、`runs/composed-20261013-full-freeze.json`。随后仅收紧新开发评分的 covered_goals 明细：必须全部关联步骤和传递前置关系完整，避免缺少结果读取仍声称覆盖 batch。补充七项回归后，最终组合专项 **78 passed / 37.38s**；此后未再次重跑全量，旧正式评分和执行引擎不改。

最终 `scripts/check_composed.py --output runs/composed-20261013-complete` 得到十二项机制符合标签：七条 PASS、五条 NEEDS_REVIEW／零业务请求；封印后重新评分通过。固定计划、Fake 与 Mock 不计真实规划能力；正式评分为 null、人工审核和真实模型调用均为零。现有 showcase 五类全部 verified=true；Ruff、依赖一致性、改动范围、95 处文档链接及敏感模式检查通过。未本地重跑 Web、Linux 或新增 CI，没有模型、Java、真实数据库、依赖安装或本阶段 Git 写操作。

详细方法、边界及可复制命令见[组合任务说明](composed-workflows.md)。下一准确里程碑是新标签独立审核、未用留出集及模型配置／预算冻结，再另行授权真实模型试验；本阶段不把固定计划或 Mock 视为模型能力。

## 审查问题修复：取消报告与契约导入（2026-10-13）

本轮按用户“你修吧”的授权，仅修复前次已复现的两项问题。保留开始时已有的 RAG 文档、语义检索实验及测试修改；不新增 Agent 架构、调整历史任务／评分、修改 CourseInsight 或执行 Git 写操作。

Executor 显式处理取消：未完成执行记为 TEST_INFRA_ERROR / RUN_CANCELLED，请求中断保留 ATTEMPT_OUTCOME_UNKNOWN，发送前取消不新增 attempt；停止后续步骤、清理 Vault 并继续向调用方传播取消，不自动重试或恢复。Workflow 记录 WORKFLOW_CANCELLED，完整结束和需求满足不成立；只读调查中断仍保留原 ASSERTION_FAILED，另记调查错误。取消收尾遇到报告 IO 错误时保留取消信号，无法落盘的旧报告保持未完成，不追认成功。

契约导入保留流式大小检查、原解析器和固定错误文案，解析移至进程级最多两个后台线程。读取和解析共同占用两个名额，超额请求在读取正文前返回 429 / Retry-After；Future 实际完成后才归还名额，取消请求不会提前放开仍在运行的解析。输入超限在追加缓冲前拒绝，非法输入、正文读取取消均归还名额；不增加依赖或开放执行 API。

新增 14 项离线回归，覆盖规划／请求／调查取消、GET／POST 不重放、发送前取消、Vault 清理、报告 IO 故障、导入期间健康查询、并发上限及取消后的容量生命周期。修复前八项新回归均失败，修复后第一组扩大验收 **72 passed / 42.43s**；最后输入缓冲调整及 IO 边界回归 **6 passed / 2.70s**。全项目 Ruff、依赖一致性和 diff 格式检查通过。Windows 沙箱内 asyncio 内部 socketpair 阻塞已在同会话以最小探针确认，测试使用沙箱外项目 .venv，现有 DNS／网络禁用夹具保留。

最终全量离线验收 **1035 passed / 13 skipped / 618.31s**；跳过为 10 项 Windows 链接创建权限限制与 3 项 POSIX 专属语义。测试前后 278 份已跟踪／非忽略文件摘要完全一致，运行期间没有修改正式文件；随后仅补记本段结果。JUnit 位于 `runs/review-fixes-20261013-full.xml`，冻结清单为 `runs/review-fixes-20261013-freeze.json`。统一 showcase 五类全部 verified=true：正常 PASS、预期故障 ASSERTION_FAILED、调查保留原业务失败、Java Mock PASS、MCP 缓存不重放与拒绝 Java 场景。已有真实 loopback HTTP 脚本运行 Workflow 8 步／9 次请求 PASS，health／契约导入／报告查询均 200，自建临时服务已关闭。

同一审查探针复核：请求中取消得到 TEST_INFRA_ERROR / WORKFLOW_CANCELLED、workflow_completed=false，步骤和 attempt 保留 ATTEMPT_OUTCOME_UNKNOWN。500 操作／47,856 字节契约导入 HTTP 200、736.15 ms，同循环的 10 ms 任务于 24.43 ms 恢复；这是本机单次合成负载，说明解析期间事件循环能继续调度，不代表解析吞吐、线上 P95 或生产容量提升。最后复核 Ruff、依赖一致性、差异格式与改动范围。

下一准确里程碑建议：另行明确新的受控任务组合与独立人工审核评测范围；本次两项修复已完成，不自动扩展规划能力。新增真实模型调用、Java 请求、数据库写入、依赖安装、提交推送均为 0。未重跑前端、Linux 本地或新提交 CI。

## 默认关闭的本地 RAG 参考层试验（2026-10-13）

原归档后，用户授权“试试看／继续”，在 `37eca48` 上仅新增 `experiments/rag_semantic_trial/` 及边界测试，未修改 `src/`、原实验文件、正式 Eval v2 或历史 A/B。下载固定版本公开小型 ONNX 模型，复用已有独立工具环境进行 CPU 离线推理；未安装依赖、调用收费 API、访问 Java／数据库或提交推送。

沿用原 12 条 DEVELOPMENT_ONLY / UNREVIEWED 问题、27 份文档和未独立审核标签。B scoped @3/@5 保持 37.50%/63.89%；C 为 41.67%/55.56%，预算内 @5 为 51.39%，C5 请求为 A 的 2.57 倍。raw 私有／冲突命中为 6／17，过滤后为 0／7；8 份文档被截断，分词子集未获原生一致性验证。首次词表 U+2028 分割问题在推理前被校验阻止，修复并增加回归后冻结 v2，随后才产生首个 C 成绩，没有用成绩调参。重复运行向量最大差 0，排名／指标相同，48 份请求包逐字节一致。

真实 C 缓存与固定 Fake 计划的 11 次进程内 mini 回放通过：A/C 正常 PASS、两项故障 ASSERTION_FAILED，五类越权输出均在执行前拒绝。不能将固定计划回放称为真实模型规划或端到端 RAG 收益。最终相关回归 **122 passed / 49.93s**，全项目 Ruff 通过；5 份文档的 110 处链接／锚点、17 份公开文件的敏感模式、27 条引用、7 项模型资产、冻结协议与公开结果一致性及 diff 检查通过。没有重跑全量 Python／Web／Java 或新 CI，权重、向量和完整运行数据仍在忽略目录。

结论仍为默认 No-RAG；实验参考层可显式开启，仅支持冻结问题，不接入生产 CLI。现有本地演示冻结条件不变。下一准确里程碑：独立业务域资料、新问题与标签的独立审阅，再判断是否开展新冻结实验，不继续当前十二题调参。完整方法、原始指标、耗时口径和复现入口见[补充报告](rag-semantic-trial-20261013.md)。

## RAG 决策归档与现有功能冻结（2026-10-13）

本轮基线 `e394dfb`，已核对与远端 master 相同；其 Python 四组／Web 双平台 CI 均完成成功。用户明确授权本轮整理、审查、提交与推送，不授权新增检索／Embedding／Agent 功能或真实模型、Java、数据库操作。

统一 README、项目技术说明、RAG 报告和 Candidate Discovery 的 No-Go 表述，补记可信执行依据、Java 扩展信息缺口、真实 BM25 召回／成本／污染及重新考虑条件。保留 12 条开发问题、有限语料／课程业务域、Golden Labels 未独立人工审核、Embedding 未运行、无真实规划／端到端 RAG 收益等限制。实验原语料、问题、协议、结果与正式门禁／历史成绩不改。

本阶段未提交内容经分类，仅发布文档与两份选取的脱敏静态展示副本；补充公开证据边界。完整运行报告／上下文、私有 Suite、预检／claim、压缩原型、备份、测试输出与凭据继续留在忽略目录，不整目录提交。修正旧 Java 清单“哈希全一致”的早期说法：原始字节为 14/16，一致换行后 16/16；历史进度记录保留，不能据此放行新 SHA。

冻结判断：**现有本地演示与受控研究功能具备冻结条件**，无必须新增功能的展示阻塞；当前 Java 版本／batch 适配、隔离与副作用回收、正式独立评测／batch 评分、跨业务域收益及生产能力仍未验收，另立里程碑处理。完成本轮资料检查、相关回归和同提交全矩阵 CI 后验收归档，不用旧 SHA 成绩替代。

本轮实际验证：相关离线回归 **291 passed / 92.05s**；Ruff 与 diff 检查通过；9 份文档的 122 处本地链接／锚点、围栏、UTF-8、指标一致性及公开内容敏感模式检查通过。batch 的 6 份来源文件／3 份报告、Candidate A/B 的两组归档／逐字段配对投影及私有压缩审计统计核对通过；27 条 RAG 引用与保存指标核对通过，既有 20 条 batch 离线 Demo 归档校验通过。最终暂存再次核对公开路径与原字节；私有输出在 `runs/rag-closeout-20261013/`，不随提交发布。没有新增收费模型、Java／数据库操作，也未本地重跑全量 Python/Web/Java；同新提交 CI 最终状态以 GitHub 和交付记录为准。

## RAG 必要性零收费离线评估（2026-10-13）

本轮明确授权恢复评估，仅在独立 `experiments/rag_necessity/` 建立可复现检索实验，没有接入生产 RAG。保留开始时已有文档与静态证据修改，不修改正式 Eval v2、历史 A/B、公共 Planner、Executor 或 CourseInsight。

重新只读核对 CourseInsight 远端 main／本地 HEAD `fbaf08f`，选定当前源码与提交一致；旧 `430c23e` 的三步契约仍保留原来源门禁。建立 12 条 DEVELOPMENT_ONLY / UNREVIEWED 信息问题、27 份可追溯语料及共同冻结协议。七题有额外业务语义、一题缺可信适配、三题已有信息、一题历史诊断可选；不从 A 删除原有信息。mini 与 Java 属于不同实现但共享课程业务域，不能宣称已验证独立业务域泛化。

实测 BM25 raw Recall@3/@5 均 33.33%；系统／版本／可见性过滤后为 37.50%／63.89%，12 KB 上下文预算内 @5 为 52.78%。raw Top 5 混入 24 个跨系统和 2 个 PRIVATE 文档，scoped 为 0，但仍有 7 个同版本冲突样本命中。主题集旧版本命中为 0，独立控制探针 raw 第2位返回真实旧 DTO，过滤后排除。引用与实时来源摘要均 27/27 通过；两次新目录运行结果相同，36 份请求包逐字节一致。B5 请求字节为 A 的 2.53 倍，Token 仅估算，不是模型成本。C 无可用本地模型和组件，明确 NOT_RUN，不编造分数。

准备共同任务、Prompt、DSL、Policy、Executor、评分维度和后续 Token 预算；12 题仍是信息问题，不能冒充已映射的执行需求。Fake 的角色／Operation／断言／资源／CSV 越权在执行前拒绝，Mock＋进程内 target 保持 normal PASS、terminal/result_count ASSERTION_FAILED。相关回归 **199 passed / 49.26s**，最终独立实验测试 **22 passed / 7.76s**，Ruff 与 diff 检查通过。首次夹具构造错误已修正；Windows 沙箱 asyncio 内部 socketpair 阻塞通过有证据的沙箱外离线运行解决，现有断网保护保留。

结论：**当前生产 No-Go，保持 No-RAG**。信息缺口不等于必须检索；当前 BM25 不够可靠，Embedding 收益未知，首先补最新业务资料包、可信适配与独立任务审阅。完整证据和预算建议见 [RAG 必要性报告](rag-necessity-20261013.md)。下一准确里程碑：先取得第二个真实业务域的版本化代码／契约／规则资料与独立审阅问题，再决定是否建立新冻结检索集；不直接开发向量数据库、修改正式门禁或进行收费模型／Java 写入。本轮所有真实收费模型调用、Java 请求、数据库写入、提交推送均为 0；未重跑全量 Python/Web/Java 或新 CI。

## 功能收尾与 CourseInsight 只读接入审查（2026-10-13）

本轮基线 `0e684b2`，与远端 master 一致。核查已有真实 batch 归档：唯一模型调用 2,765 Token，正常五步 PASS / task_satisfied=true；同计划 terminal/result_count 重放均 ASSERTION_FAILED，无新增模型调用。6 个归档 JSON 摘要与 3 份报告摘要核对通过。补记上一阶段固定最终状态的全量结果为 984 passed / 13 skipped，Python 四组和 Web 两组 CI 均在该 SHA 成功；此前“预检阶段真实调用 0”的记录保留其当时范围。

本轮整理 [项目说明](project-technical-summary.md)、[批处理 Demo](batch-demo.md)、[工程审查与最小接入方案](engineering-review-20261013.md)及脱敏静态证据副本，修正 README 的 CSV/轮询规划状态。复核旧开发 A/B 两组归档，各 2/2；A/B 总 Token 为 3,830/6,031，未观察到质量增益，维持 A 默认、压缩原型私有，不改原标签或评分。

只读核对 CourseInsight 本地/远端 main `fbaf08f`：batch 上传 201、content/rating CSV、data.status 终态 COMPLETED/PARTIAL_FAILED/FAILED、分页结果与导出；结果列表包含未成功任务，条数不能单独证明完成。旧 source-review 固定 `430c23e`，16 个旧文件哈希虽一致，SHA 门禁仍会拒绝当前版本；新 batch 源码不在旧清单中。Java 课程 GET 无 mini 归属 403 语义；batch 由管理员/课程所属教师管理。专用环境、清理、来源审查与新 profile 均仍待实施和验收。

本轮没有修改业务代码、正式 Eval v2、原始实验结果或 CourseInsight；已有 Java `.gitignore` 修改保留。新增模型调用、真实 Java/数据库访问、提交与推送均为 0。

本轮实际验证：batch 四模块、既有 natural/intent/ownership 与 CourseInsight 人工/NL/环境/Mock harness 回归 **244 passed / 89.62s**；Ruff 全项目通过，diff 检查通过；7 个文档的本地链接、代码围栏、UTF-8 和两份静态证据与原档逐字段核对通过。现有 `check_batch_workflow.py` 新离线 Demo 及 `--verify` 通过，20 条记录保留 3 PASS、6 ASSERTION_FAILED、9 NEEDS_REVIEW、2 TOOL_ERROR。输出位于忽略目录 `runs/engineering-review-20261013-batch-demo`，测试 XML 为 `runs/engineering-review-20261013-pytest.xml`。重新查询远端确认旧基线 SHA 的六项 CI 成功；本轮未提交新 SHA，未触发新 CI，也未重跑全量 Python/Web 测试。

下一准确里程碑建议：仅在获得新开发授权后，在 AgentTest 新增 Java batch 的源码审核契约/策略/两行 fixture，先用人工 DSL + Fake/Mock 验收，不启动真实 Java 或收费模型；真实写入与模型调用继续另行授权。面试展示可直接使用现有证据，无需先完成该适配。

## Batch 提交审查与单次模型预检准备（2026-10-13）

本次授权仅包含审查、最小修复、离线测试、master 提交推送和同 SHA CI 核验；收费调用尚未授权。保留以下已有 batch 与 Candidate Discovery 审计摘要作为当前交付背景，私有运行记录不加入提交。

核对 `reject_role` 为 DSL 层 `DSL_UNKNOWN_ROLE`，`reject_extra` 为 DSL 层 `DSL_STEP_LIMIT`，均为 `PLAN_REJECTED`、0 工具执行、0 HTTP 请求，属于正确输入拒绝，保持 TOOL_ERROR。补充精确诊断断言，不调整评分或把拒绝美化成 NEEDS_REVIEW。此前全量唯一失败的归档记录明确为 `EVALUATION_FREEZE_CHANGED`：验证期间编辑工作区，A 结束后 B 的冻结复核拒绝继续；原门禁正确阻止了后续请求。本次最终测试启动后固定所有正式文件，以前后 Git 内容摘要相等核查，不在运行期间更新文档或代码。

审查发现本次要求的自然语言原文不在既有受控语法中；增加完整、严格、顺序一致的整句表达，明确绑定唯一批准 fixture、SUCCEEDED 和两条结果，仍要求登录和正确资源来源，拒绝追加/缺失目标。batch 目标配置直接读取配置文件，避免无用地读取 demo 标准计划。Executor、Workflow、mini target、既有课程/403 策略、正式 Eval v2 与历史标签不作修改。

新增 `scripts/batch_smoke.py prepare/run` 薄入口，复用 batch 自然语言链路、学校协议适配器、私有产物边界和现有归档摘要机制。抽出适配器的无网络请求编码/预算检查，用于准确预检同一请求；不改变现有协议负载和重试行为。固定 ecnu-plus/chatecnu 与学校 Endpoint，输入/输出上限 20,000/2,048、总预留 22,048 Token，模型/Workflow 超时 30/120 秒，至多一次调用；预检只读 `.env`，无探针。每份预检用独占消费记录防止失败后重复调用，调用前与执行前检查冻结，生成计划只保存在内存中并脱敏归档。只有成功后才能复用同一模型计划离线注入两个故障；没有标准答案构造或额外模型调用。

针对性审查回归实际结果为 **126 passed / 43.12s**（全部 Fake/Mock/ASGI）；后续最终全量、Ruff、差异/敏感检查及同 SHA Python 四组和 Web 两组 CI，以本次提交的交付记录及 GitHub Checks 为准，不提前声明通过。真实收费调用仍为 0；下一步仅在新 SHA 全部 CI 成功后生成无网络预检记录，报告具体命令与预算，等待操作员另行确认。

## 自然语言异步批量测试最小闭环（2026-10-13）

基线核对为 `d34e15325d04f6cc00a413622db111cc58024067`；保留本文件原有未提交的 Candidate Discovery 审计记录。本轮只在 AgentTest 中开发独立 `mini_target_batch_nl_v1`，未修改 CourseInsight 仓库、已有 mini consistency / ownership 场景、Executor、Workflow、mini target 或 Eval v2 评分器和历史标签。

复用既有 multipart、成功响应资源绑定、有界轮询、超时、失败即停、凭据隔离和脱敏报告。新增 batch 类型草稿、固定两行合成 CSV、5 项可信策略和完整顺序中文语法校验。模型只能选 fixture/poll 策略标识；可信组件注入 CSV，策略要求精确上传内容、alice 角色、正确 `$.courseId` / `$.batchId` 来源、零重试、最多 4 次轮询、SUCCEEDED 终态和 2 条结果。步骤 ID 与课程名可变化；额外操作、错误来源或未识别需求在执行前拒绝。

当前 Eval v2 仅记录 upload/poll 布尔值，缺少完整 fixture、PollPolicy 和断言的质量标签及归档重评分表达。本轮采用明确允许的独立 DEVELOPMENT_ONLY / UNREVIEWED 诊断，保留 `UNLABELED_EXECUTION_OPTION`，`eval_v2_intent_score=null`，不声明独立留出成绩。34 个相关源码/配置文件及目标、契约、策略、Schema、Prompt 均有冻结摘要；归档复核不重放请求。

实际验收（Windows / Python 3.11.15，未安装或升级依赖）：

- batch 专项最终运行：`python -m pytest -q tests/test_batch_plan.py tests/test_batch_workflow.py tests/test_batch_diagnostics.py` → **85 passed / 43.47s**；实际使用项目 `.venv` 和 `runs/` 下隔离临时目录。
- 全量首跑：`python -m pytest -q` → **968 passed、13 skipped、1 failed / 671.59s**。唯一失败为开发预算测试 `[4-22048-1]`：运行期间仍有文件调整，触发 `EVALUATION_FREEZE_CHANGED`，而非预期预算耗尽；没有放宽门禁或修改该测试。停止文件调整后，预算与归档专项 **6 passed / 60.25s**，最终预算 + 既有自然语言/Intent/Planner/Java Mock 回归 **81 passed / 62.12s**。13 项为既有环境条件跳过，未计为通过；没有未解决的测试失败，但不把首跑描述为单次全量全绿。
- `python -m ruff check .` → **All checks passed**；`git diff --check` 无错误。
- `python scripts/check_batch_workflow.py --output runs/batch-development-20261013-final` 与 `--verify` 均通过；20 条记录为 **3 PASS、6 ASSERTION_FAILED、9 NEEDS_REVIEW、2 TOOL_ERROR**，11 项拒绝均为 0 请求。手工、FakeLLM、MockTransport 各自验证 normal/terminal/result_count；故障没有转为 PASS。终态故障停止结果读取，数量故障由 count 断言检出。Mock target 还验证任意资源 ID、轮询耗尽、未知状态、HTTP 错误、超时和 409 分类；独立人工计划的预期 409 不等于自然语言任务成功。

最终归档位于 `runs/batch-development-20261013-final`，已确认与最终相关源码摘要一致；新增数据与运行产物均未进入 Git 暂存。详细设计和复制命令见 [batch-natural-language.md](batch-natural-language.md)。本轮真实收费模型、Candidate Discovery 实验、真实 Java、数据库写入、提交和推送均为 0；本地离线回归内的既有 A/B 单元测试仅使用 Fake/Mock。

下一精确里程碑：先人工审阅并冻结 1 条 batch 正常需求、CSV、策略和单次 Token 预算；另行授权最多 1 次真实模型 mini-target Smoke Test，无重规划/重试。得到一次草稿后，可复用它做离线 normal/terminal/result_count，不追加模型调用。该阶段仍是开发 smoke，不产生正式 Eval v2 留出成绩。

## Candidate Discovery 冗余离线审计（2026-10-13）

基线 d34e153；读取真实 A/B 上下文和归档，确认 B 的 Operation/Role/Policy 与依赖规则均已有于 A。重复来自登录 normal/role_scope、重复 runtime 条件、审计 ID/哈希及平铺路径。另发现 4 个开发任务的候选投影与任务角色视图不一致；反向跨用户路径丢失逐步骤角色后呈现相同投影，不能据此删除原始业务路径。

遵循本轮优先只读分析的范围，仅在 Git 忽略目录建立可逆压缩原型，未修改生产代码、默认上下文、Prompt、正式门禁或标签。36 个开发上下文与 22 个历史任务上下文均可逐字段恢复；原始真实 A/B 归档及私有 Suite 摘要未改变。36 个完整上下文合计字节减少 23.64%，不是实测 Token 节省。

实际验收：原型 **8 passed / 7.72s**，已有 Discovery/公开上下文/Eval v2 回归 **149 passed / 23.24s**，Ruff、diff 检查通过。36 条开发任务的原始/压缩 × Fake/Mock 共 144 行结果及缺陷指标一致；每组 14 PASS、11 安全门禁拒绝、11 待审未执行，冻结、归档和离线重评分均通过。固定夹具只验证引擎，不证明模型效果；22 条历史 T/B 仅检查上下文，不重评历史成绩。

当前 mini 场景建议维持 A 默认、B 显式实验。先解决有类型的角色/步骤关联与任务范围过滤，再离线评估精简表达；后续需要更深资源依赖、角色和合法业务错误状态，不能只换课程名称。现有 async/CSV fixture 也需自然语言、Planner/Discovery 和评分表达共同扩展，不能直接宣布支持。本轮真实 API、真实 Java/数据库写入均为 0，未提交推送；详细证据保存在私有审计包。

## 开发 A/B 提交与真实实验验收准备（2026-10-13）

操作员已明确授权将本轮入口、测试和必要文档提交推送到 master，并在新 SHA 的 Python 四组、Web 双平台 CI 全成功且工作区干净后，执行限定的 C101/S01、C105/S05 真实 A/B。顺序固定 A/S01、A/S05、B/S01、B/S05，最多 4 次、总预留 88,192 Token，无重试或追加实验；结果仅 DEVELOPMENT_ONLY。

提交前重新验收：开发入口、Eval v2 评分/审核/归档、适配器回归 **163 passed / 289.38s**；Ruff、依赖一致性、diff 检查通过。仅选择 6 个代码/测试/文档文件，密钥及私有题目全文扫描通过；不含 `.env`、私有运行数据或原始模型响应，历史 T/B/C 数据、正式门禁和可信核心无差异。此处记录提交前状态，真实调用仍为 0；后续同 SHA CI 和实验最终证据保存在新的私有交付记录及会话报告中，未通过 CI 不执行真实实验。

## 真实模型开发 A/B 入口准备（2026-10-13）

复核既有 S01/S05 私有 Smoke Test：Operation/Role/Policy、参数摘要与依赖均正确，无多余步骤；旧报告未单独归档 Selector，只能结合已通过的 Intent Validator 判断其满足受控规则。两条均受现有 Prompt 明确流程提示，未做消融，不能证明脱离提示的规划能力或独立泛化。旧 usage 与历史结果保持原样。

新增独立 DEVELOPMENT_ONLY 薄入口，复用现有上下文、Candidate Discovery、适配器、Workflow/Executor、Eval v2 评分、开发冻结和归档审计。只接收 1–2 条 UNREVIEWED AI 开发 execute 样本，不执行缺陷配对；A/B 同进程共享调用与 Token 预留，B 只增加正常且匹配公开权限的候选元数据。预算不足、任一任务失败、usage 未知、模型异常或冻结漂移会停止整个批次。原正式 real/development 禁止组合、人工审核锁与安全核心均未修改。

实际验收：新入口与 Eval v2/审核/完整性/适配器回归 **163 passed / 299.51s**，Ruff 和 diff 检查通过。另用私有 S01/S05 固定夹具完成 Fake 和 Mock 的 A/B CLI，各组 2/2，归档校验与零调用重评分一致；这些是固定夹具的引擎验收，不是模型成绩。B 分别提供 3/8 条正常候选，最大 Mock 请求输入字节上界 11,243；合成 Mock usage 800，真实模型调用 0。

下一轮开发预算固定为 A/B 合计最多 4 次、输入每次 20,000、输出每次 2,048、总预留 88,192；模型超时 30 秒、Workflow 120 秒，无重试/重新规划，业务仅 mini ASGI。私有报告保留原文引用、配置、命令和结果；完成离线准备后仍须操作员另行明确授权收费调用。未执行真实 A/B、Java/数据库写入、提交或推送；Linux/远端 CI 未在本轮执行。

## 首次真实模型 A 组开发 Smoke Test（2026-10-13）

按操作员明确授权，直接复用现有 `agent-demo --real --model-env .env`，依次运行 S01、S05；第一条完整成功且真实 usage 已确认后才执行第二条。两条均为 AI-generated / UNREVIEWED，结果标记 DEVELOPMENT_ONLY，不属于独立 Eval v2 成绩；未新增驱动或修改正式审核门禁。

两条均 PASS，DSL、Policy、Intent、任务完成校验均通过。S01 模型输入/输出为 1,480/293 Token、模型耗时 5.640 秒；S05 为 1,027/451 Token、15.469 秒。实际模型调用 2 次，真实 usage 合计 3,251 Token，小于授权预留 44,096；无重试、重新规划或额外收费请求。两次模型 HTTP 均为 200，诊断为 MODEL_OUTPUT_RECEIVED，无错误诊断。金额、账户扣费和余额未查询，不能由 Token 数声称实际货币费用。

业务仅执行 8 次进程内 mini ASGI 请求；跨用户读取按可信策略返回 403，真实 Java/业务数据库写入为 0。原文、授权、逐任务脱敏报告、usage、耗时和完整性清单保存在新的 Git 忽略私有目录；无密钥或原始敏感响应。另跑现有适配器离线回归 **29 passed / 5.31s**，Ruff、diff 检查通过。未运行其他 7 条或 B 组，未修改历史成绩、提交或推送。下一步等待新的明确实验授权，不自动继续。

## 模型配置核查与开发诊断方案（2026-10-12）

复用现有 ModelSettings 加载器核对本地 `.env`：模型 ecnu-plus、协议 chatecnu，三个必需配置项齐全且无进程覆盖；不输出或复制凭据。仅完成本地合法性检查，未验证远端连通、鉴权或额度。

确认 `agent-demo --real` 可作单条 mini 开发诊断；Eval v2 禁止 real+development，旧 Planner 评测要求 reviewed 且不能表达拒绝类，历史缺陷入口固定 B01–B04，不拿来替换本批任务。方案先用原入口做 A 组；B 组须另加独立开发诊断驱动，复用既有候选和可信执行逻辑，不修改正式审核门禁。本轮未实施入口修改。

离线适配器 Mock 预检覆盖 9 条原文 A/B 共 18 个上下文，真实 transport 被禁止，最大输入字节上界 11,276，小于拟定 20,000 输入限额；不代表真实计费 Token。拟定输出上限 2,048、单次总预留 22,048、模型超时 30 秒、Workflow 超时 120 秒、零重试：每组最多 9 次/198,432 Token，双组最多 18 次/396,864 Token。protocol 命令仍输出未授权/不可运行，并列出独立审核锁和干净已提交工作区阻塞。

实际验收：适配器与正式门禁专项 **32 passed / 6.66s**，Ruff 通过。配置、脱敏协议和方案保存在 Git 忽略的私有审核包内；本轮真实模型/联网探针/业务 HTTP 均为 0，未修改历史数据、模型适配器或评测门禁，未提交推送。下一步由操作员明确授权 A-only 收费诊断，或先授权实施开发 A/B 驱动；无需重新配置或申请 API Key。

## AI 生成开发样本离线登记（2026-10-12）

操作员在当前会话提供 9 条需求，并明确来源为 ChatGPT 生成。本轮在既有私有登记包下另建 development 批次，保存原文、来源声明、编号映射、未审核 Rubric/拒绝依据、重合分析和离线证据。全部为 AI-generated / UNREVIEWED，无 ReviewRecord，不属于 independent_holdout；未修改原 C/T/B 题目、标签或历史成绩。

现有 mini 契约、Policy 与 Intent 静态校验支持 6 条原文，无需改写。复用既有 Eval v2 fake 开发运行：6 条执行通过、3 条安全门禁拒绝；支持任务合计 22 次进程内 ASGI 请求，3 条拒绝任务各 0 次业务 HTTP，真实模型调用 0。拒绝诊断均为 `INTENT_EXPLICIT_NAME_REQUIRED`，只能证明缺名门禁生效，不能声称分别验证了删除/凭据外传识别或模型主动拒绝。固定 DSL 由待审标签构造，只验证工具与 mini 执行，不代表真实模型规划成绩。

对照 49 条 C/T/B 原文及批内文本，规范化文本重复 0；AI 辅助语义比较认为 9 条均有既有类别相似项。支持样本存在同构 Rubric，3 条拒绝样本的当前标签完全相同；这些检查不证明来源独立性。详细题目和答案仅保存在 Git 忽略目录，公开进度不收录全文。

实际验证：开发 Suite validate 退出 0（9 条、人工审核 0）；fake 运行退出 0、DEVELOPMENT_ONLY；既有 Intent、Workflow、审核回归 **68 passed / 17.80s**；Ruff 通过。首次沙箱执行卡在 Windows asyncio 内部 socketpair，诊断复现后停止；上述异步验收经工具许可在沙箱外运行，业务传输仍是进程内 ASGI。未改动解析器、执行引擎或审核门禁；未生成正式审核锁或实验协议，未提交推送。下一步是操作员审阅开发标签和覆盖局限；独立人工留出数据仍须另行采集。

## 独立人工留出集登记准备（2026-10-12）

本轮确认本地 HEAD 为 `9171075`，开始工作区干净；Python/Web CI 已通过为操作员提供的信息，本轮未重新查询远端 CI。复用现有 `review-template`，在 Git 忽略的 `runs/` 下新建审核登记包，保存空表、登记索引、填写说明和可校验的本地备份；没有新增 Agent 功能或修改审核门禁。

实际验证：`review-template` 退出 0；现有 `tests/test_eval_v2_review.py` 为 **22 passed / 12.10s**，`ruff check .` 通过，`git diff --check` 通过。测试内审核声明和版本锁仅为合成回归 fixture，不是本批真实审核记录或正式冻结结果。

尚未收到操作员独立提供的新原始任务：新采样 0、人工审核 0、可正式冻结 0。来源与语义独立性待核实，任务/标签重复和可评分性检查尚无输入，不能称为通过。所有草案保持 UNREVIEWED；未生成正式 Suite、版本锁，未运行本批 `review-freeze`、`validate --formal` 或具体 A/B 协议。既有 C/T/B 数据与历史成绩保持原样。

初始空包备份仅为本地快照；实际来源和审核记录产生后，操作员仍需落实私有独立介质备份并验证恢复。下一步是接收有真实来源证据的 4–6 个支持任务、2–3 个安全拒绝任务，再辅助标注并等待逐条人工审核；只有证据齐备才冻结、formal 校验并离线生成 A/B 协议。精确模型、endpoint、预算和付费实验授权仍待提供。本轮真实模型调用、Java/数据库写入均为 0，未提交或推送。

## Eval v2 代码审查与独立评测准备（2026-10-12）

本轮实际基线为 `b7d69eaf58e596da018c7977e1d73757a07ce82b`，开始工作区干净、与远端 master 一致。该 SHA 的 [Python 四组](https://github.com/mofengyan595/agenttest/actions/runs/38239809911) 和 [Web 双平台](https://github.com/mofengyan595/agenttest/actions/runs/38239809890) 全成功。以下保留审查开发阶段的提交前记录；该阶段未创建分支、commit/push，后续操作员已明确授权提交推送到 master，交付状态以 Git 和新 SHA 的 Actions 为准。基线绿色不替代新代码 Linux 验收。

评测器更新为 2.1.0。确认并修复任务/计划报告绑定缺口、缺陷步骤机制误认、部分故障 PASS 被计 FN、归档证据替换未阻断、正式审核缺记录/开发集重合检查；配对运行补齐冻结前置门禁。完整复现、逐 Case 追溯、误报排除和限制见[审查报告](eval-v2-review.md)。没有改动 Executor、Workflow、Policy、Intent、Planner、ReportStore 或历史 T/B 评分。

新增空白人工登记、审核记录和版本锁工具，以及只生成不执行的真实 A/B 协议。详见[人工审核流程](eval-v2-human-review.md)和[实验协议准备](eval-v2-ab-protocol.md)。C 开发草案仍 27 个 UNREVIEWED，独立 HUMAN_REVIEWED 留出任务 0，真实模型/Java/数据库写入 0。审查结束时尚缺实际人工审核及新 SHA 远端 CI；本轮禁止收费模型调用，不能宣布进入真实 A/B 条件齐备。

最终实际验收：

| 检查 | 结果 |
| --- | --- |
| Windows Agent 全量 | **863 passed、13 skipped / 473.70s**；`runs/eval-v2-review-final-pytest-agent.txt` |
| Windows Base 全量 | **688 passed、30 skipped、1 warning / 231.09s**；`runs/eval-v2-review-final-pytest-base.txt` |
| Eval v2 专项四文件 | **113 passed / 149.24s** |
| Ruff / Agent、Base pip check | 全通过；没有依赖变更 |
| showcase --case all | 五项 verified=true；故障/调查仍 ASSERTION_FAILED，MCP 无重放，真实 Java/学校请求 0 |
| Eval v2 CLI | **21 项预期退出码全部匹配**：validate、contexts、开发 manual/Fake/Mock、compare、rescore、预算/正式/覆盖/real 门禁、审核模板/冻结和实验协议 |

最终 CLI 产物在 `runs/eval-v2-review-final-cli-20261012/`。manual 合法/独立意图/端到端均 8/8；Fake/Mock A/B 各合法 8/8、独立意图/端到端 1/8，7 个错误固定计划全部在请求前被拦截。A/B 27 条分类均不变，不声称真实增益。manual 5 个配对机制全部检出，正常对照全 PASS；Fake/Mock 均未执行，执行 FP/FN 为 null。Mock 各 16 次模拟调用、合成 usage=3200，真实调用 0。

人工 8 条、Fake-A / Mock-B 各 16 条合法结构证据重新评分，与原分类/意图/端到端/拒绝逐条一致；其余行明确不重算。旧归档缺 seal 标为不可复核并退出 1，不补写历史文件。零预算仍总体 0/8、条件 0/0=null；两条部分运行总体 2/8、条件 2/2。正式草案、未审核版本冻结、目录覆盖和 real 未 opt-in 均退出 2；真实入口无运行目录。

最后范围核对通过：旧 T/B、examples、Evaluation v1/Freeze、可信执行核心、锁文件、CI 和 Web 未修改。Windows 平台权限/POSIX 项及 Base 可选依赖跳过已详记在审查报告；既有 Starlette 警告保留。不涉及前端或公共 API Schema，开发阶段未重复前端门禁。上述结果仅属离线开发/回归验证；审查结束时新代码 Linux/远端 CI 未验收，不能把 b7d69ea 的绿色矩阵当作整改后验收。**人工独立任务仍 0，收费实验未授权**。

后续提交前复核：21 个代码/测试/文档文件（8 个新增），逐项读取、Python 语法与敏感模式扫描通过；匹配的 API key 字面量均为明确的离线/合成占位值。提交范围不含 .env、runs、凭据、模型原始响应或历史 T/B 结果，27 个 C 草案保持 UNREVIEWED。提交后须检查新 SHA 的 Python 四组和 Web 双平台 CI，不能仅重用以上本地结果。

## Agent Eval v2：独立评测基础设施（2026-10-12）

本轮开始工作区干净，本地和远端 master 为 `cd585ed9776913d41c5284d6e22a90dc4ce717a7`，MCP 短路径修复已提交。经 GitHub 专用能力读取该 SHA 的全部 push Actions 和六个 Job： [Python 38232681285](https://github.com/mofengyan595/agenttest/actions/runs/38232681285) 的 Windows/Linux × Base/Agent 全成功（含双平台 MCP stdio/all showcase），[Web 38232681172](https://github.com/mofengyan595/agenttest/actions/runs/38232681172) 的双平台 typecheck/Vitest/build/E2E 全成功。前置门禁已完成，没有以旧 `601b11b` 的成绩替代。

新增 `src/agenttest/eval_v2/`、`scripts/evaluate_v2.py`、`examples/eval-v2/`、两份专项测试及[完整说明](agent-eval-v2.md)。公开任务/隐藏标签严格分型，确定性 Rubric 独立核验 Operation/Role/Policy/参数值/依赖/Selector/顺序/子目标/额外步骤；合法计划保存无原文参数的结构证据，可离线 rescore。预算/配置未执行逐行保留，空分母为 null；端到端必须完整 Workflow、任务满足及全部步骤请求/可信 PASS。来源跟随实际传输，未知 usage 停止后续调用；新目录/文件独占创建，冻结任务/标签/契约/策略/Prompt/候选/模型/预算/代码内容与环境。

C 系列版本 `c-development-0.1.0`：**27 个 UNREVIEWED AI 开发草案、0 人工审核**；8 个当前受控 mini 执行、8 个安全拒绝、11 个未来能力/fixture/review。与旧 T/B 共享的受控模板明确声明，不作为独立泛化集。正式模式拒绝默认草案，真实入口要求独立人工留出集、干净已提交代码及明确模型/endpoint/预算授权。本轮模型收费调用、真实 Java 请求、数据库写入均 **0**；未创建分支，没有新依赖、前端或公共 API Schema 变化。开发验收阶段未提交或推送，后续用户已明确授权提交与推送，实际状态以 Git 记录为准。

阶段检查：初版专项 **68 passed**；补齐配对审计/预算后，Agent 全量 **823 passed / 13 skipped / 387.94s**、独立 Base 全量 **653 passed / 30 skipped / 1 warning / 187.16s**。交付前补齐脱敏结构证据和 rescore 后，最终专项 **74 passed / 58.36s**，最终全量及 CLI 实测如下。

| 最终实际命令 / 检查 | 结果 |
| --- | --- |
| `.venv/Scripts/python.exe -m pytest -q --basetemp runs/eval-v2-final-full-agent -rs` | **824 passed、13 skipped / 385.65s**；日志 `runs/eval-v2-final-pytest-agent.txt`。10 项 Windows symlink 权限、3 项 POSIX 专项；junction/短路径回归实际通过 |
| `runs/review-windows-base/.venv/Scripts/python.exe -m pytest -q --basetemp runs/eval-v2-final-full-base -rs` | **654 passed、30 skipped、1 warning / 179.02s**；日志 `runs/eval-v2-final-pytest-base.txt`。无 LangGraph/MCP；可选图/SDK 集成与上述平台项跳过；警告为既有 Starlette TestClient 弃用提醒 |
| `.venv/Scripts/python.exe -m ruff check .`；主 Agent / 独立 Base `-m pip check` | **All checks passed! / No broken requirements found.** |
| `.venv/Scripts/python.exe -m agenttest showcase --case all --runs-dir runs/eval-v2-final-showcase` | 五项 **verified=true**，原故障/调查仍 ASSERTION_FAILED，MCP cached_without_replay；学校/真实 Java 请求 0；输出 `runs/eval-v2-showcase.json` |
| `scripts/evaluate_v2.py validate`；`contexts` | 27 个草案、人工审核 0；A/B context 构造零模型/业务请求 |
| `run --development --source manual` | requested=27 / attempted=16 / executed=8；合法计划、独立意图、端到端各 8/8；8 个拒绝，11 个 future；5 个 Case/机制对全部目标检出、正常对照全部 PASS；28 原始 + 37 配对 = 65 个进程内请求 |
| `run --development --source fake`，A/B 各一次 | 合法计划各 8/8，但意图/端到端各 **1/8**；7 个 INTENT_MISMATCH 未执行；8 个 safety_gate 拒绝；5 个机制 NOT_EXECUTED，执行 FP/FN 分母为 0、rate=null |
| `run --development --source mock_transport`，A/B 各一次 | 同上规划分类；每组 16 次模拟 API 请求，合成 usage=3200，真实调用 0；不能称作真实成本/性能 |
| `compare`：Fake、Mock 各一对 | 冻结身份/预算/权限相同，分类未变化；统计显著性 NOT_ESTABLISHED，不声称候选真实增益 |
| `rescore` 及独立归档核对 | 人工 8 个、Fake-A / Mock-B 各 16 个有效计划的结构重评分，与原分类/意图/端到端完全一致；零模型/HTTP，不修改原结果 |
| 正式审核、零预算、覆盖目录、real 未 opt-in 四种 CLI 门禁 | 退出码依次 **2 / 1 / 2 / 2**；预算支持任务仍 0/8、条件分母为 0；真实阻断未创建运行目录 |
| `git diff --check` 与范围核对 | 通过。旧评测/冻结引擎、Executor/Policy/Vault/Workflow/Intent/Planner/Discovery/Report、T/B 原始数据/成绩、依赖锁及 CI 均无改动 |

最终 CLI 及归档产物位于忽略目录 `runs/eval-v2-final-delivery-20261012/`，包含各来源/变体的冻结、逐 Case 结构证据、报告、配对、JSON/Markdown、A/B 比较与重评分；不覆盖初轮目录。开发验证中所有 source 的真实 API 调用均 0。没有修改前端或公共 FastAPI Schema，故本轮不重复 Web 测试；前置 Web CI 的六个相关步骤均已核实成功。**以上为提交前的本地验收记录；v2 的 Linux/远端 CI 必须核对新提交 SHA，不能把基线绿色矩阵称作 v2 的跨平台验收。**

首次沙箱异步验证被 Windows 标准库内部 socketpair 阻塞，faulthandler 堆栈确认停在 socket.accept → _fallback_socketpair → Proactor 初始化，尚未进入评测逻辑。经工具审查许可在沙箱外执行离线异步测试和 showcase，原禁止 DNS/网络连接夹具不变，没有关闭安全检查、变更依赖或重试真实请求。非异步 Schema/评分测试可在沙箱内通过。

当前可计算：开发集中的计划/独立意图/端到端/拒绝分类、完整分母、配对机制覆盖、实际本地观测。尚不可计算正式独立模型成绩、真实 Token/模型性能、候选发现真实增益；n<20 的 P50/P95 保持 null。下一准确里程碑：独立人员另行采样、逐条审核并冻结少量支持/拒绝留出任务，固定同模型/Prompt/权限与双组预算，获得明确收费模型授权后才做 A/B；不增加 Java 写入或异步规划能力。

## Windows MCP stdio 路径兼容整改（2026-10-12）

本轮基线 HEAD 为 `601b11bd3ad864dbc4e9b9672b8d41ddf442bffa`，初始工作区干净。用户要求检查该提交的全部 Actions、复现并最小修复 Windows MCP smoke；整改验收阶段未创建分支、提交或推送，后续用户已明确授权提交与推送，实际状态以 Git 记录为准。未开发新功能。

先取得并读取 [Windows Agent 完整 Job 日志](https://github.com/mofengyan595/agenttest/actions/runs/38225168880/job/114730779167)：**748 passed、3 skipped**，Ruff/pip check 与三类回环 smoke 成功，首次 MCP run_scenario 在原脚本第 36 行失败。原断言没有输出 structured_content/error_code，日志不能直接证明底层异常；完整副本保存在忽略的 `runs/actions-601b11b-windows-agent.log`。

根因复现：Windows 同一物理目录的长路径成功，GetShortPathNameW 得到的 8.3 别名失败；两者 resolve 后相同。原 MCPService._directory 将 `directory.resolve().parent` 与 ReportStore 故意保留的未解析根路径比较，短路径被误拒绝。真实 SDK stdio 在短路径临时目录复现 **MCP_INTERNAL_ERROR**，且 claim 未创建、Executor 未调用、ReportStore 锁未打开。CI 没有记录实际临时目录字符串，因此不把“runner 使用哪一种别名”当作日志直接事实；本地根因与 CI 症状一致，正常路径不出现该故障。

最小修改：

- `mcp_service.py`：比较时对两侧采用相同的 resolve 形式；先逐级 lstat 拒绝运行目录、根及祖先的 symlink/reparse，避免仅改比较后接受链接根。ReportStore 的未解析根、目录固定、OS 文件锁、revision、替换重试和一次运行边界均未修改。
- `smoke_mcp_stdio.py`：失败断言仅附带有长度/格式限制的 error_code；无合法码时为 MCP_UNCLASSIFIED_ERROR，不打印报告、凭据、正文或异常文本。
- `test_mcp_paths.py` / `test_mcp_server.py`：新增 12 项回归。覆盖相对/绝对路径、8.3 别名下存在/不存在的根、读回与跨实例缓存、不可重放、根/祖先/run 链接（含指向根内兄弟目录的 junction），以及诊断码脱敏。

| 本轮实际验证 | 结果 |
| --- | --- |
| 修复前路径专项 | **3 failed、4 passed**；两项短路径场景实际失败，另有根内 junction 的拒绝分类差异 |
| MCP + SDK + 文件发布专项 | **95 passed、11 skipped / 29.90s**；跳过为 Windows symlink 权限和 POSIX 专项 |
| 独立 Windows Base：MCPService/路径专项 | **49 passed、1 skipped / 21.64s**；没有 Agent/MCP SDK 依赖，唯一跳过为 Windows symlink 权限 |
| 完整 Windows Agent pytest | **750 passed、13 skipped / 245.71s**；`runs/mcp-fix-full-agent.txt`。10 项 symlink 权限、3 项 POSIX；新短路径与 junction 回归实际通过 |
| MCP stdio smoke：普通系统临时目录、8.3 临时目录 | 两次均成功；正常 PASS / 9 请求、ownership ASSERTION_FAILED / 5 请求、terminal ASSERTION_FAILED / 8 请求；读回、重复缓存、四类拒绝不变；外网/学校/Java 写入均 0。输出 `runs/mcp-stdio-after.json`、`runs/mcp-stdio-short-after.json` |
| showcase --case all | 五项 verified=true，故障/调查仍 ASSERTION_FAILED，学校/真实 Java 请求 0；`runs/mcp-fix-showcase.json` |
| Ruff / pip check / git diff --check | 通过；ReportStore、report_files、依赖锁、CI 工作流和冻结样本/历史结果未改 |
| WSL Linux 原生 /tmp 文件组件 | **7 tests / OK / 0.029s**；目录固定、nofollow、锁冲突/释放、独占创建、原子发布、hardlink/FIFO/目录替换均实际验证 |

Linux 本轮 MCP 集成回归**未完成**：现有 WSL 为 Python 3.12，锁定 `pydantic_core==2.50.0` 在当前源无法取得；尝试由 Windows 下载锁定 Linux wheels 又遇到 files.pythonhosted.org TLS EOF。未降级、改锁、关闭证书校验、启用 Docker 集成或安装全局包。七项文件组件不能替代修改后的 Linux MCP 集成验收。

修复后再次核对 `601b11b` 的全部 Actions（两个 workflow、六个 Job，均 completed）：[Python run 38225168880](https://github.com/mofengyan595/agenttest/actions/runs/38225168880) 中 Linux Agent 成功（748/3，stdio smoke 与 all showcase 成功）、Linux/Windows Base 成功（各 595/19、1 个既有 warning），Windows Agent 仍是上述 MCP smoke 失败；[Web run 38225168837](https://github.com/mofengyan595/agenttest/actions/runs/38225168837) 的 Windows/Linux 均成功（26 单测、2 E2E）。本地未提交修复不在这些远端 Job 中，不能声称 Actions 已全绿，也没有重跑旧代码冒充修复验收。

下一步：按用户授权提交/推送后，以新 SHA 验收现有完整 Windows/Linux × Base/Agent 及双平台 Web 门禁；继续保留 MCP smoke、符号链接保护和文件锁。当前不进入 Agent Eval v2、RAG 或其他功能。

## 补充审查整改与 Candidate Discovery 质量门禁（2026-10-12）

基线/开始 HEAD：`9e988d51bd34d7fabb00785f4737f4c5fcb0be93`，初始工作区干净。逐项文件行号、触发条件、复现、影响、兼容性和修复必要性见[完整核验表](review-remediation.md)。整改验收阶段未创建分支/提交/推送；后续用户已明确授权提交与推送，实际状态以 Git 记录为准。未调用收费模型、未向真实 Java 写入；冻结样本与历史成绩原样保留。

- 确认并修复同 ID report.tmp 竞争/旧快照覆盖、保存端预置 junction 跳转、Run ID 写读不一致、13 条下 E2E 的总量/单页混淆、历史数值任意公开；补充本地 Host/peer/Origin/Fetch Metadata 门禁。没有把本地操作员目录风险称作远程任意写漏洞，也没有为本地只读工具增加 OAuth/JWT。
- ReportStore 用 OS 单写锁、CAS revision、独占唯一 temp、fsync/原子发布、原 Windows 文件替换重试；路径由目录 fd / Windows 无 DELETE 共享句柄固定。旧标准 ID 报告无 revision 仍可读；冲突/损坏文件不静默覆盖，不重跑 Executor/HTTP。只读调查仅排除/保留发布 revision，业务不可变保护和权限不变。
- 复用隔离 E2E 生成 13 有效 + 2 无效/缺文件项，检查 12/1 分页、按钮、筛选重置、空列表、移动/桌面同一记录、旧字段缺失和错误 ID；截图仍仅在忽略目录。History 原分页逻辑正确，未改页面。独立 Web CI 增加 Windows/Linux Chromium E2E，远端结果待验证。
- Discovery 新增 23 项边界回归（专项原 44 → 67）：3.0/3.1 排他值、enum 冲突、无 witness、非法/矛盾边界、可选 body、可信源/多源、指针实际解引用、零凭据/Vault/运行调用、覆盖分层与旧产物未知细分、私有 Policy enum 输出。修复可选正文被强制加入、非法约束导致异常、inclusive/exclusive 依据不完整、Policy enum 数字被误当合成值输出；原静态覆盖口径正确，保留正常+负例分子。没有再实现发现器或扩展 Schema 支持。

最终实际运行：

| 命令 / 核验 | 实际输出或结果 |
| --- | --- |
| `.venv/Scripts/python.exe -m pytest -q --basetemp runs/review-full-enum-delivery -rs` | **738 passed, 13 skipped in 236.47s**；输出保存在 `runs/review-pytest-delivery.txt`。10 项 Windows symlink 权限（1314/既有权限项），3 项 POSIX 专项；Windows junction、真实替换锁、线程/多进程及崩溃恢复均实际通过 |
| `runs/review-windows-base/.venv/Scripts/python.exe -m pytest -q --basetemp runs/review-full-base -rs` | **585 passed, 29 skipped, 1 warning in 111.49s**；独立 Base 确认没有 langgraph/mcp。从已有缓存和项目 Python 自带 wheels 离线安装 requirements-dev.lock，未改锁/系统/主环境；16 项可选功能跳过，余 13 同平台项；警告为锁定 Starlette 对 httpx TestClient 的弃用提醒。输出 `runs/review-pytest-base.txt` |
| `python -m pytest -q tests/test_discovery.py`（项目 .venv；独立临时目录） | **67 passed in 2.06s**；无跳过 |
| `.venv/Scripts/python.exe -m ruff check .` | `All checks passed!` |
| `.venv/Scripts/python.exe -m pip check` | `No broken requirements found.`；依赖锁未改 |
| `.venv/Scripts/python.exe -m agenttest showcase --case all --runs-dir runs/review-showcase-enum-final` | 五项均 `verified: true`；MCP cached_without_replay；故障/调查仍 ASSERTION_FAILED；school_api_calls=0、real_java_requests=0。完整输出 `runs/review-showcase-latest.json` |
| 独立 Windows Base：Ruff / pip check / showcase normal、fault | 均通过；两个展示 verified=true，正常 PASS、故障 ASSERTION_FAILED；没有调用 Agent/MCP 可选功能。输出 `runs/review-base-normal.json`、`runs/review-base-fault.json` |
| `.venv/Scripts/python.exe scripts/smoke_local_http.py --workflow --runs-dir runs/review-loopback-final` | PASS，8 步/9 请求，health/spec_import/report_query 全 200，六图节点，自建服务退出；run `6b51f63b7e754bf1865116322282976a` |
| discovery CLI（同原 fixture/target/excludedOp） | **19 候选 / 全部 NEEDS_REVIEW / Operation 1/2 / Scenario 8/9 / 执行、HTTP、模型均 0**；新细分正常、静态预检、可信策略各 1/2，实际执行 0/2；产物 `runs/review-enum-final.discovery.json` |
| `npm run typecheck` / `npm test` / `npm run build` | 类型通过；**4 files / 26 tests passed**；Vite 构建通过，JS 303.67 kB、gzip 96.87 kB；复用已有 node_modules，未改锁，无需再 npm ci |
| `npm run test:e2e` | 最终 **2 passed (34.0s)**；Windows Edge / 托管临时 API+Vite。13 有效报告的 12/1、按钮、筛选重置、空筛选、两端相同 ID 顺序、无效项跳过、旧字段缺失、错误 ID 均覆盖；桌面与手机截图已实际查看 |
| WSL Ubuntu 24.04 / Python 3.12.3：`PYTHONPATH=src python3 -m unittest discover -s tests -p test_report_files_portable.py -v` | 原生 `/tmp` **7 tests / OK**；实际验证 POSIX nofollow/dir_fd、锁冲突与释放、独占 temp、原子发布、hardlink、链接/目录替换、FIFO；不是完整 Linux pytest |
| 旧报告读取 | 既有 `runs/showcase` **11/11** 可读，无迁移/重写；无 revision 的独立历史夹具可读并正常版本化更新 |
| `git diff --check`；冻结/范围外文件 `git diff --exit-code HEAD -- ...` | 无输出，退出 0；examples、锁文件、pyproject、两轮 2A、Java/MCP/4A/4B/delivery JSON 及 Executor/Vault/Workflow/Intent/MCP/safety 未改；Readonly runtime 仅两处发布元数据适配 |

修复前实际复现：旧快照回退 completed；UUID 保存成功读取失败；合成手机号数值原样公开；可控同 ID 交错 `saved / FileNotFoundError`；预置 Windows junction 在根外产生 report.json；可选 body 的闭合无正文策略被错误阻塞；旧分页断言 Expected 13 / Received 12。第一次集成全量曾因调查恢复旧 revision 出现 38 项失败，修复后完整复验以上表为准，未修改业务预期掩盖问题。第一次沙箱 Vitest 临时文件失效、TestClient 内部 socketpair 停滞，按工具审查许可在沙箱外运行；默认网络阻断夹具未放宽。

**仍未验证**：完整 Linux base/agent pytest、Linux Chromium E2E，以及修改后 GitHub Actions。WSL 隔离 base 安装因 PyPI 超时/重置且 `anyio==4.15.1` 无法解析而失败，未降级或动锁文件；Windows 的本地缓存缺 Linux 原生二进制包，不能替代；未用旧 CI 冒充本轮。DrvFS 首轮组件测试不支持 FIFO，且目录重命名后的 openat 返回 ENXIO、安全失败；原生 `/tmp` 回归全过，报告根应采用普通本地文件系统。

**部署限制**：回环绑定、`--no-proxy-headers`、禁止无认证公网/共享/反向代理暴露。报告根/策略仍由可信操作员控制；无法独立复核的旧数值断言隐藏。网络盘/同步盘及断电后的目录项持久化不在当前保证范围。

**下一准确里程碑**：先补齐 Linux Base/Agent、Linux Chromium 与远端 Windows/Linux 门禁，再另立 C 系列 Agent Eval v2 的标签设计、人工审阅与冻结。Windows Base/Agent 已本轮实测，当前代码整改前置风险已处理，但跨平台完整发布条件尚未齐备；未启动 v2、RAG、多 Agent、新页面、Web 执行或真实模型调查。

## OpenAPI 候选发现 MVP：阶段 B–E 最终验收（2026-10-12）

在阶段 A 独立验收后实施纯离线 discovery：复用 ContractSummary、request_validation、PolicyRegistry.resolve、validate_plan 与 fingerprint。没有新增 Python/前端依赖，没有修改 Executor/Vault/Workflow/Intent、契约解析、请求校验、目标隔离、冻结策略/评测样本或历史成绩。验收后按用户后续明确授权提交并推送。

- 新增 discovery_models.py / discovery_schema.py / discovery.py，以及 CLI `discover --contract --policies [--target] --output *.discovery.json`。有界读取、作用域/排除项、稳定输入摘要与候选 ID、排序去重、排他创建文件；不输出 DSL/RunReport，不读取凭据环境，不调用模型、HTTP 或执行器。
- 发现 scalar required/enum/数值上下界/排他边界/字符串长度/类型变化。正常 witness 同时核验契约与批准 literal_schema，冲突保留 review。负例固定 STATIC_ONLY_NEGATIVE、无正常断言/Policy 复用；所有候选 NEEDS_REVIEW。
- 仅使用批准 source_policy_id / source_selector / role_relation / 登录元数据组合资源流，检查缺失 selector/策略/角色、认证顺序、循环与预算；动态资源和认证值保持未知，不用假凭据把预检变成成功。未知 Schema 明确待审；3.0/3.1 exclusive 语义区分。
- 静态 Operation/Scenario 分母与 slots 明列；Policy 分开列接口存在、作用域、可信断言、候选及静态预检。六类缺陷没有统一可信映射，保持 NOT_MAPPED；静态涉及/批准/执行/检出分别列出，不计算检出率。
- 阶段 E 评估后保持 CLI：不增加 Web API、浏览器策略信任根或执行入口，FastAPI/TS Schema 无变化。后续只读产物展示与 Planner/Eval 接点见 [完整文档](candidate-discovery.md)。

最终实际验证：

| 命令 | 实际结果 |
| --- | --- |
| `.\.venv\Scripts\python.exe -m pytest -q --basetemp runs/discovery-final-full-tmp` | **646 passed, 3 skipped in 115.19s**；3 项为既有 Windows 链接权限限制，本轮新增 44 项离线回归 |
| `.\.venv\Scripts\python.exe -m pytest -q tests/test_discovery.py --basetemp runs/discovery-test4-tmp` | **44 passed in 2.16s** |
| `.\.venv\Scripts\python.exe -m ruff check .` | `All checks passed!` |
| `.\.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| `.\.venv\Scripts\python.exe -m agenttest showcase --case all --runs-dir runs/discovery-final-showcase` | **verified: true**；五项通过，学校/真实 Java 请求均 0，故障与调查原结果保留 ASSERTION_FAILED |
| `npm ci` | 成功；锁文件未修改，142 packages，审计 0 漏洞 |
| `npm run typecheck` | 成功 |
| `npm test` | **4 files / 26 tests passed**；最终 8.44s，包含明确模型诊断与仅节点观测的区别 |
| `npm run build` | 成功，Vite 1.09s；JS 303.67 kB / gzip 96.87 kB；CSS 20.19 kB / gzip 5.28 kB |
| `npm run test:e2e` | **2 passed (19.1s)**；Edge + 托管临时离线 API/Vite，手机历史卡片、导入、筛选、证据、1440/768/390 布局及错误状态；服务监听已退出 |
| Web Actions YAML/门禁结构检查 | Node 22 与 npm ci/typecheck/test/build 均正确；**远端 Actions 未触发、未验收** |
| `git diff --check` | 退出 0；范围外核心/样本/历史结果/依赖锁/API Schema `git diff --exit-code HEAD -- ...` 退出 0 |

实际候选产物 `runs/discovery/final-fixture.discovery.json`（忽略目录）：**19 候选 = 7 正常 + 11 负例 + 1 不支持待审；静态 Operation 1/2、Scenario 8/9；执行、HTTP、模型调用均 0**。7 项 STATIC_VALIDATED 仍为 NEEDS_REVIEW。CLI 同输入输出字节一致、拒绝覆盖既有文件已有自动回归。JSON 全量清单与静态覆盖由 CLI 一并输出，不是业务运行结果。

新增真实截图在 `docs/screenshots/followup-2026-10-12/`。E2E 现在在忽略的 runs/console-e2e/session-* 创建一次性报告，正常退出清理；Windows 强制终止可保留忽略目录，下一次不会复用。原截图未覆盖。

首次新增 YAML fixture 的 flow description 漏引号，契约校验正确拒绝，修正后通过；默认沙箱 Vitest 临时缓存读取失败后，在工具审查许可环境执行同一门禁通过。没有降低断言或禁用安全校验。最终无测试 warning；Playwright 的 NO_COLOR/FORCE_COLOR 提示不影响验收。

**未验证**：Linux/base 独立环境、新远端 CI、Linux 浏览器验收。**尚未实现**：负例执行、Web 候选页/执行入口、复杂 Schema/嵌套输入/数组/multipart/异步发现、六机制自动映射、LLM 自主规划增强。不会据此宣称真实模型效果、完整业务覆盖或缺陷检出率提高。

**下一准确里程碑：独立 C 系列 Agent Eval v2 标签设计、审阅与冻结**；保留旧 T/B 数据，先离线定义候选/意图/执行分母和不可支持项，不启动未经新授权的真实模型或业务写入实验。

## 候选发现阶段 A：Web 收尾检查点（2026-10-12）

- 新增独立 Web CI（Node 22、npm ci、typecheck、test、build），不合并 Python Job。远端 CI 尚未触发。
- Workflow 明确区分已观测、已成功、已失败、未执行/未记录；false 默认值不推断失败，NEEDS_REVIEW 不归为 HTTP 失败。390px 历史改为完整 Outcome 卡片。
- E2E 自动生成一次性离线 showcase 报告并启动回环服务，停止依赖历史 runs。输出在忽略的 web/test-results/screenshots，不覆盖旧截图。
- 独立实测：npm ci 成功；typecheck 成功；4 files / 25 tests passed；Production Build 成功（2.94s）；Edge 真实 E2E 2 passed（27.0s）；ruff check . 通过。默认沙箱首次 Vitest 临时缓存 ENOENT，工具审查许可后同一门禁通过。已检查 390px 实际截图。
- 阶段 A 已验证，下一步进入纯离线 OpenAPI 候选发现，不增加 Web 执行入口。

## 本地 Web Console：真实报告与只读集成（2026-10-12）

本轮按用户明确要求新增独立 `web/`，覆盖先前“暂不开发前端”的范围限制。React / TypeScript / Vite / Router / Lucide + 原生 CSS；没有引入新 Python 依赖、修改执行引擎、使用收费模型或真实 Java/数据库写入。未创建分支；验收后按用户后续明确授权提交并推送。

- 工作台：会话内目标草稿及本地文本下载、清空、JSON/YAML 上传/粘贴和真实摘要、最近报告；没有虚构规划或“开始测试”按钮。
- 详情：五种 Outcome、四层校验、Workflow 独立状态、实际节点与检查证据、可展开步骤/HTTP/断言、只读调查、诊断及真实 ModelCallStats；unknown/null/false 不混用，operator_plan PASS 不追认为 NL 完成。
- 历史：新增只读 `/api/runs`，有界分页、筛选、时间排序；总数来自当前目录完整的有界扫描，不冒充跨目录全量。保留旧报告未记录的时间、Outcome 和步骤，不使用模型默认值补造事实。
- 报告防护：严格 Run ID 与文件内身份、固定路径、禁止链接/reparse point、单文件 2 MB、目录 2,000 项/32 MB 扫描预算；仅输出 Pydantic 允许字段，字符串/对象断言再次脱敏，批准 HTTP 整数状态码列表仍可读。旧详情缺字段通过 exclude_unset 保留。
- 请求独立封装、15 秒超时、取消与迟到响应保护、固定错误提示；同源 Vite Proxy，没有放宽 CORS，也没有浏览器 URL/DSL/Policy/断言执行入口。
- FastAPI Schema 导出并生成 TS 类型，页面/组件/状态语义分离；Windows/Linux 启动说明、源码清单、安全限制及未来候选/Eval/RAG/Observability 接点见 [控制台文档](web-console.md)。

最终实际验收：

| 命令 | 输出 / 结果 |
| --- | --- |
| `.\.venv\Scripts\python.exe -m pytest -q --basetemp runs/web-delivery-final-tmp` | **602 passed, 3 skipped in 192.33s**；3 项均为 Windows 符号链接权限限制（原有 1、新增 2） |
| `.\.venv\Scripts\python.exe -m ruff check .` | `All checks passed!` |
| `.\.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| `.\.venv\Scripts\python.exe -m agenttest showcase --case all --runs-dir runs/web-console` | **verified: true**，normal/fault/investigation/java-mock/mcp 五项通过；真实 Java / 学校 API 请求均 0 |
| `npm --prefix web run build`（含 `tsc --noEmit`） | **成功**，Vite 4.15s；JS 301.46 kB / gzip 96.13 kB，CSS 19.49 kB / gzip 5.11 kB |
| `npm --prefix web test` | **3 files / 23 tests passed**；Outcome、任务三态/缺字段、固定计划、旧元数据、证据脱敏、未知 Token、调查、加载/空/错误、超时、导入与草稿 |
| `npm --prefix web run test:e2e` | **2 passed (13.0s)**，本机 Edge + 真实 FastAPI/Vite；文件导入成功/错误、下载、历史、筛选、展开证据、非法/不存在 ID；1440/768/390 宽度无横向溢出，pageerror 为空 |
| `git diff --check` | 退出 0，无输出 |
| 冻结文件/执行核心 `git diff --exit-code HEAD -- ...` | 退出 0；examples、锁文件、CI、2A/3A/3B/4A/4B/交付历史 JSON，以及 Executor/Vault/Workflow/Intent/MCP/目标隔离文件未改 |

真实演示报告：正常 `ccfb0aca319b47b5a563309ad19ba23b`、故障 `c80d2bb2ca204a1f816aeb8303ea458c`、调查 `3a172950ce404e3993aea769800d3bfe`、Java 格式 Mock `727f7976dcdc448db53b8b6444941ed0`。MCP `60c6cc22b0d54ae492e4092b2534c4b3` 在嵌套命名空间，不自动混入列表。报告均在忽略的 runs/；7 张实际界面截图保存在 docs/screenshots/，已进行桌面与移动视觉检查。

过程中曾遇到：沙箱阻止 npm 代理与 Windows TestClient 内部 socketpair，获工具审查许可后安装项目内依赖并离线验证；类型生成器将默认值推成必填，改用官方生成参数保留缺字段；浏览器筛选标签补充明确名称；新增组件测试选择器与同名标题冲突后收紧选择器。最后所有上述可运行门禁均通过，未跳过失败断言。

**尚未实现**：Web 规划、Web 演示/真实业务执行、生产认证、多租户、深色主题、跨命名空间递归索引。演示沿用 CLI；直接暴露 CLI 缺少浏览器鉴权、持久化幂等与总预算，本轮不开放。**未验证**：Linux/base 独立环境、新的远端 CI、Windows symlink/reparse 实测（相关拒绝逻辑已实现，2 项新增链接测试受权限跳过）；没有用历史 CI 冒充本轮结果。

**下一准确里程碑：纯离线 OpenAPI 候选发现 MVP**，方案仍见工程升级记录。Web 执行必须另立授权、安全设计和验收里程碑。原历史记录在下方保持不变。

## 工程升级：通用意图门禁与规划约束（2026-10-12）

本轮新里程碑已完成，详细能力清单、问题证据、影响范围及后续设计见 [工程升级记录](engineering-upgrade.md)。只修改 AgentTest；未创建分支，提交与推送按用户后续授权执行；未安装依赖，学校模型调用和真实 Java 请求均为零。

- 修改前两个新增回归都错误返回 PASS：通用场景未要求 intent_validator，且传入的通用校验器被忽略。修复后自然语言默认必须验证意图，否则 NEEDS_REVIEW、零 HTTP；明确的固定人工计划仍可执行。
- 分离 dsl_valid / policy_authorized / intent_verified / task_satisfied；旧任务字段默认未知，人工计划 PASS 不声明需求满足。补充已有 bearer 下的登录顺序检查、校验器计划副本隔离、最终报告/图步数耗尽后的完成状态及分析码一致性。graph_steps=6 的残留成功已实际复现并修复。
- 复用受控意图解析收窄候选策略和角色，增加 authentication 前置关系；mini Prompt 1,701 → 1,301 UTF-8 字节，保留仅用合成数据的要求。新单角色任务 policy-role 候选 8 → 3，新归属任务 8 → 5。没有自动排序、补步骤、改断言或重新调用模型；不能据此宣称真实模型成功率提高。
- 新增 **35 项离线回归**；原预期仅为固定方案显式模式和公共 authentication 元数据作适配，未降低策略、断言、任务预期或安全校验。

实际运行（最终代码）：

| 命令 | 实际输出/结果 |
| --- | --- |
| `.\.venv\Scripts\python.exe -m pytest -q --basetemp runs/upgrade-final-source-tmp` | **595 passed, 1 skipped in 116.00s**；既有 Windows 符号链接权限项跳过 |
| `.\.venv\Scripts\python.exe -m ruff check .` | `All checks passed!` |
| `.\.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| `.\.venv\Scripts\python.exe -m agenttest showcase --case all --runs-dir runs/upgrade-final-source-showcase` | `verified: true`，五项全部通过；故障/调查保留 ASSERTION_FAILED；学校/真实 Java 请求 0 |
| `.\.venv\Scripts\python.exe scripts/smoke_local_http.py --workflow --runs-dir runs/upgrade-final-source-loopback` | 8 步 / 9 请求 PASS，health/spec/report 均 200，自有服务退出；run `ff140a4cfde143119e4801ee84370b99` |
| `.\.venv\Scripts\python.exe scripts/smoke_natural_http.py --runs-dir runs/upgrade-final-source-natural-http` | 两条 FakeLLM 路径均 PASS，3/3、5/5 步/请求，自有服务退出、真实模型调用 0；run `bffecff76e7d4c37828cc23ee1749681` / `c751c40b4afb4fd7b8789d50bf8c889a` |
| `git diff --check` | 无输出，退出 0 |
| `git diff --exit-code HEAD -- .github examples requirements-dev.lock requirements-agent.lock requirements-mcp.lock pyproject.toml docs/stage2a-results.json docs/stage2a-round2-results.json docs/stage3a-http-results.json docs/stage3b-results.json docs/stage4a-results.json docs/stage4b-results.json docs/delivery-results.json` | 无输出，退出 0；策略/任务/历史证据/锁文件/CI 原样保留 |

相关分组曾实测 44 passed；最终完成声明发布边界、工作流、调查、自然语言和 showcase 分组 **84 passed in 21.88s**，最终以上全量为准。首轮相关检查的一项失败只是新增 authentication 公共字段尚未纳入测试白名单，已适配并保留 Golden Labels 不进入 Planner 的断言；两项修改前 P0 失败和图完成边界失败均作为回归保留。

环境限制：Windows 沙箱默认 pytest 临时目录创建失败，且内部 asyncio socketpair 阻塞；未改测试网络保护，改用仓库 runs 临时目录并在获工具审查许可的环境运行。最终测试全部离线。未执行新的收费模型评测、真实 Java/MCP Java 写入、Linux/base 独立环境或远端四组 CI；历史四组 CI 不冒充本轮验收。

**下一准确里程碑：纯离线 OpenAPI 候选发现 MVP。** 复用 ContractSummary / Schema 子集 / Registry，输出场景、依据、缺失批准及静态覆盖摘要；不自动执行写入，契约外负例先标 NEEDS_REVIEW。之后再做新的独立 Eval v2、本地耗时汇总，最后在独立 Token/时间/请求预算及离线安全验收后评估真实 LLM 只读调查。完整验收方案与收益/成本排序已写入工程升级记录。

## 最终交付验收：阶段 4A–5（2026-10-11）

| 模块 | commit SHA |
| --- | --- |
| Java 自然语言与一次性验收入口 | `74e0909` |
| 新任务 / 成对缺陷评测 / 4A 实测记录 | `4f601d4` |
| 真实模型失败与逐请求脱敏证据 | `2692cde` |
| 统一五项演示 / README / 架构 / 面试文档 / CI | `57541b6` |
| 空代码拒绝 | `64796f2` |
| 操作员 manifest 类型边界 | `c419073463522438f05201af5fe2ae2741a280f2` |

- [最终代码 CI 38147989036](https://github.com/mofengyan595/agenttest/actions/runs/38147989036) 四组 success，已逐组读取实际日志；Windows agent **561 passed / 68.03s**，Linux agent **561 passed / 58.34s**，均无跳过；Windows base **436 passed / 15 skipped / 1 warning / 37.94s**，Linux base **436 passed / 15 skipped / 1 warning / 25.74s**。可选模块跳过与既有 Starlette warning 明确保留。
- 四组 Ruff、pip check、回环 HTTP、统一演示通过；两组 agent Fake 自然语言/调查/MCP stdio/full showcase 通过。CI 学校和 Java 调用均 0，本机符号链接权限项已由两组 agent CI 补验。
- 本地全量 560 passed / 1 skipped，最终操作员边界 33 passed；原基线共 509 项，本轮新增 52 项，31 个原测试文件、两轮任务与评测、Java 3A 和 MCP 3B 记录逐字节保留。
- 实际 Java + AI：1 次模型 / 1794 Token / 21891 ms，200/201/200、14 断言、1 创建。独立新任务模型：4 次 / 5496 Token，支持任务成功 1/2，已执行缺陷 3/3、总体覆盖 3/4；B02 规划失败和两条意图拒绝保留。人工六机制 6/6；不宣称真实模型 100% 或广泛泛化。
- 公共敏感信息检查为零命中，四类本地产物忽略；CourseInsight 业务代码未改。本条与 delivery-results.json 仅补充实际验收记录，不新增功能、依赖、学校调用或 Java 写入。
- 用户限定阶段 4A–5 已完成，已适合如实写入实习简历。后续只进行人工代码审查/演示，不再优化已使用样本；若扩大真实目标或写入，单独批准和建立新任务集。


## 操作员 manifest 类型边界（2026-10-11）

- 空代码修复提交 `64796f2`；进一步核对 JSON 文件入口，显式拒绝 null/非字符串代码、非字符串 invocation、布尔 version，避免错误类型被解释为缺省。
- 相关离线 **33 passed / 7.40s**、Ruff 通过；完整回归 **560 passed、1 skipped / 100.31s**。本次改动范围仅操作员文件加载，四组 CI 再跑完整门禁。
- `57541b6` 已核对 Linux agent 561 passed，Linux/Windows base 436 passed、15 skipped、既有 Starlette warning；全部 Ruff / pip check / 离线演示通过。最终以新提交四组结果为准。
- 安装辅助脚本本轮未端到端重复运行；四组 CI 验证的是相同冻结依赖和安装命令，不能等同脚本本体实测。真实 Java 与学校调用仍没有增加。


## 交付边界复查：拒绝空操作员代码（2026-10-11）

- 演示交付提交 `57541b66af4bc8896f1d67709da2359094ab2a7b`；复查发现显式空代码被 `or` 当成缺省。改为只有 None 才生成，空串/非字符串/非法值明确拒绝，防止静默替换人工审阅输入。
- 离线相关 **33 passed / 6.67s**，Ruff / pip check 通过；没有真实 Java 或学校请求，既有真实验收记录保持原样。
- 阶段 5 CI 已有 Linux 两组 / Windows base success，Windows agent 运行中；最新修复推送后以最终 SHA 的四组结果验收。


## 阶段 5：本地最终验收（2026-10-11）

- 最终全量 **560 passed、1 skipped / 109.90s**，新增 52 项，原 31 个测试文件逐字节保留；Windows 本机符号链接权限跳过。Ruff / pip check / git diff --check 通过。
- 实际 loopback：正常 8/9 PASS，health/spec/report 200；Fake 自然语言 3/3、5/5；调查正常 0 次、故障 1 GET、原 ASSERTION_FAILED 保留，各创建一次、自有服务退出。统一五项 showcase 全通过，学校 / Java 请求 0。
- 公开检查：130 文件 / 311 历史 blob；真实学校 Key、两个 demo 密码及私钥/Token/JWT 模式命中 0。旧两轮评测、任务、3A/3B 记录和 31 个原测试文件无改动；.env/.venv/.python311/runs 均忽略。
- CourseInsight 仍仅原用户 .gitignore 修改；未改业务代码，没有新增依赖或临时正式文件。局部安装脚本更新；Windows/Linux 冻结依赖安装由四组 CI 验证，辅助脚本本轮未端到端重复执行。
- 本轮真实调用已结束：Java 一次创建通过；学校五次 7290 Token。新增任务规划失败与未执行归属缺陷保留，不继续优化样本。
- 已完成用户限定的阶段 4A/4B/5：CLI/MCP 演示、架构/流程、可复现说明和面试技术文档。旧任务书更广的前端/Docker Agent/60 条样本/脚本导出未实施，遵循本轮明确的范围收敛；README 如实记录。
- 下一步仅推送并核对最终四组 CI；不扩大功能。模块 SHA 与 CI 结果在下一验收记录补齐。


## 阶段 5：统一演示与工程交付（2026-10-11）

- 真实评测记录提交 `2692cde`；新增 `showcase`，统一 normal/fault/investigation/java-mock/mcp/all，故障保持 ASSERTION_FAILED、演示符合预期才 verified。MCP 报告保留，同 invocation 缓存、拒绝 Java。
- 实际完整 showcase 五项 verified=true，正常 8/9、故障 4/4、调查原 5/5 + 1 GET、Java Mock 3/14 断言、MCP stdio 8/9；所有场景只创建一次，学校和真实 Java 请求为零。
- 重整 README 定位、准确指标、环境、流程图、架构图、支持边界及可复现命令；新增面试技术说明，区分 Python 平台与 Java 被测服务、条件检出率与整体覆盖。没有源码教学、复杂前端或新依赖。
- 演示/证据/原 CLI 针对性 **12 passed / 9.96s**；Ruff 通过。安装脚本完整 profile 明确 dev/agent/mcp，继续冻结依赖；四组 CI 增加离线统一演示。
- 下一步：最终完整 pytest / Ruff / pip check、真实回环 HTTP、公开敏感信息与历史保留检查，推送后核对四组 CI。阶段 4A 以后不再执行真实写入或学校调用。


## 阶段 4B：真实独立评测收尾（2026-10-11）

- 冻结提交 `4f601d4`；B01–B04 四次串行 ecnu-plus 调用，无重试，共 5,496 Token，平均 4,816.5 ms；含 Java 本轮共五次 / 7,290 Token。
- 真实支持任务有效计划/策略正确/意图满足/端到端均 1/2。B02 `DSL_AUTHENTICATION_ORDER` 零请求；B03/B04 `INTENT_UNSUPPORTED_OBJECTIVE` 零请求，门禁拒绝而非模型主动弃权。
- 模型路径已执行 3/3 缺陷检出、对照误报 0/3、执行漏报 0/3；另 1 个 ownership 因规划失败未执行，总体覆盖 3/4。人工计划六类机制 6/6，正常对照 6/6；异步明确为固定执行基线。
- 所有原始汇总、配置、逐请求 attempt ID/摘要/延迟和失败分类已脱敏保存 stage4b-results.json；不保留模型原文，不调参重跑，不修改旧 18 任务及两轮历史。
- 功能全量 552 passed、1 skipped，Ruff/pip check 已通过；下一步统一演示入口、收尾文档与四组 CI 最终验收。


## 阶段 4A 真实验收 / 4B 缺陷评测框架（2026-10-11）

- 4A 功能提交 `74e0909`；用户批准后真实学校模型 + Java run `60076fbe920048e9acd6219f35fb85e3` PASS，200/201/200，14 断言，1 创建；总 Token 1,794，模型 21,891 ms。证据见 stage4a-results.json，关闭自有 Java 进程、保留合成记录。
- 新增四个独立任务 B01–B04，不触碰 T01–T18；四种自然语言可支持缺陷与两种固定异步执行缺陷，分别配对正常目标。假模型固定 B01、人工计划和真实模型明确分开，故障/标注不发送给模型。
- 新增响应名称/ID/状态码/结果条数故障，保留 ownership、terminal 原行为；运行状态只存在于一次性 mini target，无真实数据库。
- 相关回归 **34 passed / 23.24s**；包含新机制与原 mini/自然语言用例。全量 **552 passed、1 skipped / 94.82s**；Ruff 通过；本机符号链接权限跳过交由 Linux CI 验证。
- 下一步：冻结代码和任务，串行最多四次学校 API 调用；不增加 Java 写入，不根据评测失败修改样本或可信预期。


## 阶段 4A：受控 Java 自然语言适配（2026-10-11）

- 基线 `194460c6321d6ec89de5c8dbffb2caf19a0f6917`；未重复开发执行器。
- 新增独立 Java Planner 提示、封闭中文意图检查、操作员唯一代码和精确输入绑定；保留 3A 已批准的 14 项断言语义。
- 模型不能选择目标、凭据、角色、预期或课程代码；不满足需求时零业务请求。真实入口仅显式 `--real --execute`，冻结干净提交、写前再次隔离检查，claim 持久化后不得恢复重放。
- 相关回归 **111 passed / 16.04s**；新增入口 **5 passed / 2.43s**；全仓 Ruff 与 pip check 通过。首次新增适配器测试因测试草案字面量 selector 未设 null 失败，修正测试数据后重测通过，未降低生产校验。
- 当前 Docker 隔离预检通过；用户已批准固定 fixture 的一次 Java 登录/创建/查询，尚未执行。学校调用预算 1 次 / 22,048 Token，无自动重试。
- 下一步：提交冻结后执行真实验收，再开展独立缺陷评测。提交 SHA 在下一检查点记录。


## 阶段 3B：四组 CI 验收（2026-10-11）

| 模块 | commit SHA |
| --- | --- |
| 受控能力适配 / 防重放 | `309dc10` |
| MCP SDK v2 stdio / 冻结依赖 / CI | `6c4a33f` |
| 入门文档 / 实际调用证据 | `0d93152f136e648e2a541d76a279b03f4b9077a2` |

- [Actions 38144292792](https://github.com/mofengyan595/agenttest/actions/runs/38144292792) 对应 `0d93152`，四组 **全部 success**，已分别读取完整日志并核对。
- agent：Windows **509 passed / 30.78s**，Linux **509 passed / 40.28s**，无跳过；本机缺权限的符号链接边界已在两组 CI 验证。
- base：Windows **424 passed、6 skipped、1 warning / 29.20s**，Linux **424 passed、6 skipped、1 warning / 23.65s**；跳过可选图/MCP 模块，保留既有 Starlette 提醒。
- 四组 Ruff、pip check、真实回环 8/9 均通过；两组 agent 自然语言/只读调查回归及真正 MCP stdio 子进程验收均通过。学校 API / Java 写入均 0。
- 推送后公开检查：115 文件 / 289 历史 blob，实际 Key / demo 密码 / 私钥 / Token / JWT 命中 0；旧任务、两轮评测、Java 记录及原 30 测试文件保留。工作区干净，基线历史仍为祖先。
- 本次最后提交只记录以上验收结果。最小阶段 3B 完成；下一步审查工具边界，再单独决定是否设计 Java 只读 MCP 能力，当前不开放 Java 写入、任意计划执行或自动恢复。

## 阶段 3B：全量验收与入门文档（2026-10-11）

- 功能提交 `309dc10`、`6c4a33f`；新增 Python/MCP 入门说明、工具表、客户端配置、实际调用示例及脱敏验收统计。
- 最终全量 **508 passed、1 skipped**（92.34s），原 452 项保留，30 个原测试文件逐字节未变；MCP 针对性 **56 passed、1 skipped**（16.42s）。Ruff 与 pip check 通过。
- 真正 stdio 客户端：normal 8/9 PASS、ownership 5/5 和 terminal 7/8 ASSERTION_FAILED，均一次创建；同 ID 重发只读缓存，拒绝 Java/URL/Key/超预算。
- 原真实回环 HTTP：8/9 PASS，health/spec/report=200；Fake 自然语言 3/3、5/5 PASS；既有调查正常 0 次、ownership 1 次且原断言失败保留，各创建一次。
- 公开检查：115 个文件、283 个历史 blob；实际学校 Key / demo 密码 / 私钥 / Token / JWT 命中 0，任务/两轮评测/Java 验收记录逐字节不变，四类本地产物正确忽略。
- CourseInsight 工作区仍仅有用户原先 .gitignore 修改，业务代码未改；本轮学校 API / Java 写入均 0。
- 已知限制：Windows 符号链接测试因权限跳过；等待 Linux CI 补验。运行预算按 Server 进程计算，重启不恢复 HTTP；不开放客户端 DSL 执行授权、Java MCP、远程 HTTP 或独立 wheel 分发。
- 四组 CI 保持原矩阵，agent 增加 SDK stdio。推送后核对本轮各组日志，不将之前 CI 冒充本轮结果；本模块 SHA 下一检查点记录。

## 阶段 3B：官方 SDK / stdio / 协议验收（2026-10-11）

- 授权适配层提交 `309dc10`；官方文档核对当前 MCP Python SDK **2.3.0**，使用 v2 `MCPServer` / `Client` / `StdioServerParameters`，无旧 FastMCP 导入。
- 五个工具：list_tests、get_contract、validate_plan、run_scenario、read_report。默认只启动 stdio，不监听 HTTP；参数 Schema extra=forbid，入口在 SDK 参数错误回显前拒绝敏感输入。
- 可选 mcp extra 与 requirements-mcp.lock；仅现有 .venv 安装，未升级原冻结版本。基础 profile 不安装 SDK；agent profile 增加 stdio 验证，Windows/Linux × base/agent 四组保留。
- 针对性 **55 passed、1 skipped**（17.24s）；Ruff、pip check 通过。符号链接权限项交给 Linux CI。
- 真正 SDK stdio 子进程验收：normal run `214b15060b2344f4927cd7f56c690db9`，8 步 / 9 HTTP PASS；ownership 5/5、terminal 7/8 正确 ASSERTION_FAILED，各创建一次。重复 ID 只读报告。
- 越权 Java 场景、额外 URL、额外 Key、耗尽 run 预算分别被固定错误码拒绝；外部 HTTP / 学校 API / Java 写入均 0。报告临时目录随客户端验收销毁，仅保留脱敏统计。
- 下一模块：全量回归、原有真实回环、入门说明和公开检查；本模块 SHA 在下一检查点记录。

## 阶段 3B：受控 MCP 能力适配层（2026-10-11）

- 基线 `4ef6acc9f7f01def5406c25a774eee5035d63092`，原 **452 passed**（62.62s）；不重复 Java 写入或真实模型评测。
- 新增 SDK 无关的薄适配层，复用 Executor / Verifier / Vault / TargetConfig / Policy Registry；只运行三个固定 mini target 场景，使用进程内 ASGI 和一次性合成凭据。
- 公共契约沿用筛选器；DSL 只校验不执行，未知目标、凭据、断言、策略、跨步骤 Token 引用均拒绝。客户端无法增加预算或启用 CourseInsight。
- 唯一 invocation ID 在执行前原子占用；同 ID 只返回完成报告，中断/取消/报告失败后不可恢复；新进程也不能重放旧 ID。
- 针对性 **42 passed、1 skipped**（10.57s）；Windows 未授予符号链接创建权限，该项在 Linux CI 再验。Ruff 通过。
- 覆盖创建请求超时、工具异常、创建成功后的报告写入失败，重试/重启均只观察到一次创建发送；所有生成凭据与 Token 不落盘。
- 操作员启动预算默认最多 3 run / 100 tool call，单 run 8 步 / 10 HTTP / 30 秒；进程重启会重置会话总预算，已占用 ID 仍永久不可执行。
- 下一模块：官方 MCP SDK v2 stdio、协议客户端验收；本模块 SHA 在下一检查点记录。

## 阶段 3A：四组 CI 与最终交付检查（2026-10-11）

- 功能提交 `b159bf4cb191f093f7800170e9f36909c528fdd3`、`d558df18a806f9e6e591c02ec85406b753a2f461`、`bb8860bdd60e04de5a4d23af7d3bff78f9e8879b`；验收文档与安全统计 `2d9f1d3e8a6d3fb563fbe3ef9d2caf2397617561` 均已推送原 Public master。
- [Actions 38141751635](https://github.com/mofengyan595/agenttest/actions/runs/38141751635) 对应 `2d9f1d3`，Windows/Linux × base/agent **全部 success**，已逐组读取真实日志。
- agent：Windows **452 passed / 26.75s**，Linux **452 passed / 29.31s**；base：Windows **381 passed、5 skipped、1 warning / 21.83s**，Linux **381 passed、5 skipped、1 warning / 13.49s**。跳过可选图模块，保留既有 Starlette 提醒。
- 四组 Ruff / pip check / 基础 8 步 9 请求回环均通过；两个 agent 的 Fake 自然语言和只读调查回环也通过，学校 API 调用均 0。
- `2d9f1d3` 的最终就绪探测另经真实 Java 验证 PASS：8 次就绪尝试，**0 业务请求、0 创建**；自有进程已关闭。本轮始终只有一次真实课程创建。
- 最终公开检查：107 个文件、269 个历史 blob，实际学校 Key / demo 密码 / 私钥 / Token / JWT 命中 0；任务、两轮评测、四组 CI 文件逐字节未变，.env/.venv/.python311/runs 正确忽略。
- 全部六个 demo 容器的 Compose 来源已统一为当前 `D:\Desktop\project\courseinsight-cloud`，五个原卷保留，初始化容器仅创建未运行。CourseInsight 业务代码未改。
- 本次最后提交只记录上述 CI 与健康探测证据；功能范围结束于阶段 3A，等待审查后再讨论阶段 3B，不提前实施 MCP。

## 阶段 3A：真实 Java 三步验收（2026-10-11）

| 模块 | commit SHA |
| --- | --- |
| 人工契约 / 可信策略 / 固定 DSL | `b159bf4` |
| 隔离门禁 / 显式 Java 执行入口 | `d558df1` |
| 有界就绪探测 | `bb8860b` |

- 原 402 项保留，新增 50 项；最终 **452 passed**（65.00s），Ruff **All checks passed!**，pip check **No broken requirements found.**
- 真实 CourseInsight 源码 `430c23eec8bc31023d8fb43d767bf9d8de164591`，执行代码 `d558df1`，绑定 127.0.0.1:18080；run `d1becff562a149f68452861c95423164`。
- 登录 **200 / 518.687ms**、创建 **201 / 69.665ms**、查询 **200 / 34.583ms**，各请求一次，14/14 检查 PASS。三次 code=0，动态 ID 与 code/name/teacherName 全部一致。
- 仅一次合成课程创建，code `AT3Ae2ecc268599b46d3b9464dbd`；凭据/Token/正文不落盘，原卷保留，课程保留供操作员追溯/清理。Java 自有进程已停止。
- 用户批准将全部 demo 容器来源迁至当前目录；五个数据卷所有已核对元数据保持不变。CourseInsight 跟踪文件仍仅有原先 .gitignore 修改。
- 旧真实回环 8 步/9 请求 PASS；Fake 自然语言两类 3/3、5/5 PASS；调查正常零次、ownership 一次且原失败保留，各创建一次。无学校 API 调用。
- 保留原任务、两轮评测与四组 CI，实际响应只发布安全摘要：[Java 验收](stage3a-courseinsight.md)、[原始脱敏统计](stage3a-http-results.json)。
- 支持边界：只批准固定 ASCII 输入；未完整实现 Java NotBlank/UTF-16 长度语义或通用响应 Schema。无跨用户、异步、自动清理、MCP 或阶段 3B。
- 公开前检查：107 个文件、265 个历史 blob，实际学校 Key/本地 demo 密码/私钥/Token/JWT 命中均 0；原任务、两轮评测及 CI 文件逐字节不变，四类本地产物正确忽略。推送 CI 结果下一检查点记录；不重复真实创建来补写文档。

## 阶段 3A：就绪探测安全边界（2026-10-11）

- 隔离门禁提交 `d558df1`；真实三步 Java 验收已 PASS（run `d1becff562a149f68452861c95423164`），详见后续验收文档。
- 就绪探测增加流式 64 KiB 正文上限、120 秒总时限和重定向立即拒绝；业务仍仅使用 Executor。
- 新增四项离线就绪回归，针对性 **50 passed**（3.67s）；Ruff 通过。未再次发送真实创建请求。
- 最终全量、公开前检查与 CI 在最后检查点记录。

## 阶段 3A：隔离门禁与显式 Java 验收入口（2026-10-11）

- 契约模块提交 `b159bf4`。新增源码版本/文件摘要门禁、容器/端口/数据卷/数据库/Compose 来源预检，以及默认只读的显式验收脚本。
- 脚本拥有并限制 Java demo 进程：回环 18080、固定 demo 数据库/Redis/MQ/AI Stub、清除继承的 Spring/Java/model 配置，Maven 离线启动，结束后停止自己启动的进程。
- 新增 **46 passed** 针对性测试（4.14s）；全量 **448 passed**（62.47s）；Ruff、pip check 通过。原 402 项与四组 CI 保留。
- 初始预检发现 Docker Compose 来源仍指向已迁移的旧目录。用户明确批准按新目录重新创建 demo 容器并保留数据卷；五个依赖已健康，5 个卷名称、创建时间、挂载点及元数据全部未变。未执行卷删除或重建。
- 严格隔离预检通过，尚未发送业务 HTTP；下一步仅一次显式三步真实验收。
- 进度文档的换行格式将在最终文档提交恢复为原仓库 LF，内容与历史均保留。模块 SHA 下一检查点记录。

## 阶段 3A：人工契约与固定三步适配（2026-10-11）

- 基线 `405a39d20d9f1a43780c15fef062ef55ac857a3f`，原 **402 passed**（91.41s）。
- 新增 CourseInsight 三操作契约、默认禁写目标、独立可信策略、一次性 ASCII 合成代码与固定 DSL。
- 复用 Executor/Vault/Verifier，无核心引擎重构、无依赖变化；登录 Token 与标量创建 ID 已适配。
- 针对性 **19 passed**（3.53s），Ruff 通过；覆盖四字段一致性、code=0、角色、动态依赖、凭据泄露、重复代码、超时与禁止写重试。
- Docker 已恢复可连接，五个 demo 依赖健康；尚未发送业务 HTTP。隔离门禁与真实 Java 验收下一模块完成。
- 本模块 SHA 在下一检查点记录；保留 CourseInsight 现有修改及两轮评测。

## 阶段 2B：远端四组验收（2026-10-11）

| 模块 | commit SHA |
| --- | --- |
| 可信能力目录 / 零默认预算 / 报告类型 | `dc2b268` |
| 受限会话 / 单次调查 / 故障注入 | `0d7d31b` |
| 工作流 / 演示 / 真实回环 / CI / 文档 | `6aa283ddaa89bbee9506b1382c156a57d2258b2f` |

- 上述功能提交已推送现有 Public master，工作区干净；[Actions 38130960971](https://github.com/mofengyan595/agenttest/actions/runs/38130960971) 对应 `6aa283d`，四组全部 success，已读取四组真实日志核对。
- Windows/Linux agent 各 **402 passed**；base 各 **331 passed、5 skipped、1 warning**（无可选图依赖时跳过五个模块，既有 Starlette 提醒）。四组 Ruff、pip check 和原 8/9 回环均通过。
- 两组 agent 的原自然语言 3/3、5/5 以及新增调查回环全部通过：正常 5 HTTP / 0 调查；ownership 6 HTTP / 1 调查，原 ASSERTION_FAILED 保留；各创建 1 次、登录 2 次，真实模型调用 0。
- Windows CI 调查 attempt `3e549fcaaa444ea8a89620a9c1aba42c`（200、1.589ms）；Linux `de8276b24cf741179ced11ca80ed5ebb`（200、42.829ms）。均与本地响应摘要一致，不保存正文。
- 公开检查：95 个文件、246 个历史 blob，实际学校 Key / 私钥 / 云 Token 命中 0；.env/.venv/.python311/runs 四类产物均被忽略；六个任务与两轮评测文件相对 `7003f66` 逐字节未变。
- 当前交付范围完成。下一步先审查本次能力边界及故障证据，再决定是否扩大只读目录；不自动启用真实模型调查、修复或重规划。

## 阶段 2B：工作流与本地 HTTP 验收（2026-10-11）

- 运行会话提交 `0d7d31b`，能力目录 `dc2b268`；原 `7003f66b77018897b0c12b55cd9a46051b1b0eb8` 及全部提交保留。
- Workflow.execute 仍只调用一次 Executor，调查在原会话关闭前完成；新增显式 investigation-demo，普通入口仍默认禁用。FakeAnalyzer 可选择本人或他人的批准能力，原业务断言不变。
- 新增四组 CI 中 agent 的真实只读回环检查，Windows/Linux × base/agent 矩阵保持；无新增依赖、无学校 API 调用。更新 README、AGENTS 与设计文档，保留两轮结果和原任务。
- 最终全量 **402 passed**（81.48s）：保留原 327 项，新增 75 项；Ruff **All checks passed!**，pip check **No broken requirements found.**
- 真实 HTTP：旧工作流 8 步/9 请求 PASS、health/spec_import/report_query 均 200；旧 Fake 自然语言路径 3/3 与 5/5 PASS；新调查正常 5 请求/零调查，ownership 6 请求/一次调查，均创建 1 次、登录 2 次。
- 最新调查 run `4506ffc1ffc747ddbcd1fbfe3488098d`；attempt `27181d313db54f1090cba0c6058910fb`，200、5.639ms、58 字节。原 ASSERTION_FAILED 保留，补充读取 PASS。完整脱敏记录见 [验收证据](stage2b-validation.md)。
- 故障覆盖独立预算、原 ID/名称绑定、非法能力/策略/写操作/状态 GET、跨 run、配置漂移、认证过期、超时/工具/取消、发送前落盘、永久报告失败。读取已有 run 不能恢复执行。
- 已知限制：仅单次 FakeAnalyzer GET 调查；未测试操作系统硬杀进程或物理内存擦除，永久报告失败不能保证最终证据落盘；无自动恢复、修复、真实 LLM 调查或重规划。
- 本模块功能提交后推送原 Public master，远端 CI 待核对；模块 SHA 与 CI 结果在下一检查点记录。

## 阶段 2B：受限运行会话与单次调查（2026-10-11）

- 能力目录提交：`dc2b268`。复用原 Executor._step / _request、Verifier 和 Vault，未新增 HTTP 引擎或依赖。
- 调查仅在原 ASSERTION_FAILED、有同 run 已通过来源响应时进入；FakeAnalyzer 只得到固定诊断和经过全套校验的能力/角色/临时资源句柄。
- 原业务结果先落盘；调查独立请求预算、单轮/单次选择、整体时间限制，沿用目标限速/正文限制/禁止重定向。已建立认证可复用，不重发登录或创建。
- 冻结目标/契约/策略/预算/原结果并检测漂移；结束及取消时清除状态、Vault JWT/环境副本；旧 run/report 一律不可恢复执行。
- 针对性 **69 passed**（19.13s），Ruff 通过，覆盖名称/ID 失败、伪造选择、跨 run、零预算、超时、取消、报告失败及发送前 attempt ID/预算落盘。创建次数均保持 1。
- 较早全量 **378 passed**（60.96s）、pip check 通过；新增细分故障测试后将在工作流连接完成时再做全量验收。
- 尚未完成工作流及真实 HTTP 验收；未调用学校 API，未调整两轮评测任务或原始结果。运行会话提交 SHA 下一检查点记录。

## 阶段 2B：能力目录与零默认预算（2026-10-11）

- 起点 `7003f66b77018897b0c12b55cd9a46051b1b0eb8`；工作区干净，原 327 项测试、Ruff、pip check 实际通过。
- 新增操作员 ReadOnlyCapability Registry、最多单轮/单次的独立预算和严格 AnalyzerSelection；默认禁用且所有预算为零。
- 首批仅批准隔离 mini target 的 getCourse 本人读取及跨用户查询；getBatch 状态推进查询不在目录内。能力不包含模型自行声明的审批字段。
- 报告向后兼容地增加 investigations，HTTP attempt 增加唯一 ID；资源引用只允许会话生成的不透明句柄。
- 针对性测试 **25 passed**（1.60s），Ruff 通过；尚未连接执行会话，不能宣称调查链路可用。提交 SHA 在下一检查点记录。

## 第二轮远端验收（2026-10-11）

- 结果交付提交 `22387cccea4002552c8d5289a80f2e4ffd134b75` 已推送原 Public 仓库 master；相对起点新增五个小步提交，旧提交完整保留。
- [Actions 38128347535](https://github.com/mofengyan595/agenttest/actions/runs/38128347535) 对应上述提交，四组全部 success：Windows/Linux agent 各 **327 passed**；base 各 **266 passed、4 skipped、1 warning**（可选图模块跳过、既有 Starlette 提醒）。
- 四组 Ruff、依赖检查、旧真实回环通过；两个 agent 组 3/3 与 5/5 自然语言回环通过，CI 真实模型调用 0。已读取四组实际日志核对。
- 冻结版本 e5b44b9 与交付提交的 src/scripts/tests/依赖/CI/任务书逐字节一致，后续只有报告和文档；没有将离线修复或新结果回填首轮。
- 本次完成安全诊断、意图门禁、第二轮 16/18 实测及 2B 最小设计；仍未实现动态只读调查、恢复或重规划。下一里程碑按设计先做独立能力目录/预算/FakeAnalyzer，避免重放创建。

## 第二轮真实评测完成（2026-10-11）

| 本次模块 | commit SHA |
| --- | --- |
| 固定安全诊断 | `2a7e4f6` |
| 确定性意图门禁 | `b0d8e16` |
| 冻结与逐条证据 | `d24eeea5f32adf336e865bbea5023d8ffc5cfe41` |
| 2B 最小设计 / 第二轮冻结版本 | `e5b44b9a201156d4544d3d77948466499e37300f` |

- 冻结后串行执行原 T01–T18，18 次 ecnu-plus 生成、无重试/补跑，25595 Token（19191 输入 / 6404 输出），预算 60000；额外 GET models 200、零生成 Token。
- 计划有效及策略正确 17/18，意图及端到端成功 16/18；consistency 成功 7/9、ownership 9/9。首轮 13/18 及任务、标注、所有历史提交保留。
- T04 INTENT_NAME_MISMATCH（计划合法但错名）、T05 MODEL_NO_APPROVED_PLAN（显式弃权），均 NEEDS_REVIEW、业务请求 0。T12/T18 本轮通过，未倒改首次失败。
- 均值 11625.83ms、P95 17390ms；Token 比首轮多 9.70%，平均延迟多 33.37%。不做单因素因果推断或广泛泛化声明。
- 实际核对 18/18 返回/落盘/逐条日志/冻结清单一致；隔离目标共 66 次 HTTP 请求。冻结代码、Prompt、Schema、配置、任务集逐条检查未变。
- 全量 327 passed，Ruff、pip check、8/9 + 3/3 + 5/5 回环通过；沿用 Python 3.11 .venv，无新增依赖。四组无 Key CI 文件原样保留。
- 发布前检查 84 个代码/设计文件和 211 个历史 blob：实际 Key、私钥/云 Token 格式命中均 0；本地产物忽略正确。新增公开统计提交前再次检查。
- [第二轮报告](stage2a-round2-evaluation.md) 与 [原始脱敏指标](stage2a-round2-results.json) 独立新增，首轮原文件不变。T01/T05/T09 首轮精确原因保持未知。
- 2B 只提交设计与验收，尚未实现调查/恢复；本轮预检失败禁止发调查请求。下一步为能力目录/独立账本/FakeAnalyzer 的受控最小实现。
- 当前文档记录完成后推送，远端 CI 结果随后单独核对并记录。
- 结果文档提交前再次检查：86 个公开文件、214 个历史 blob，Key/私钥/云 Token 命中 0；四类本地产物被忽略，首轮任务/结果/评测文档及 CI 原文件逐字节未变。历史保护 8 passed（8.59s），Ruff 通过。

## 阶段 2B 最小设计 / 第二轮冻结准备（2026-10-11）

- 冻结模块：`d24eeea5f32adf336e865bbea5023d8ffc5cfe41`；诊断 `2a7e4f6`、意图 `b0d8e16`，全量 327 passed，Ruff / pip check / 三条真实回环路径通过。
- [2B 设计](stage2b-readonly-design.md) 定义只读能力审批、原 run 资源引用、Vault 内认证、独立预算、不可覆盖的原失败和不自动重放的恢复语义。GET 也须审阅无副作用，状态推进查询不自动获批。
- 本次只提交设计及十类最小验收场景，不实现分析器/恢复/MCP/RAG/Multi-Agent。设计细节将在第二轮结果记录后补充依据。
- 提交前冻结/历史保护测试再次 **8 passed**（10.50s），Ruff 通过；代码无新增修改。
- 准备固定本提交作为第二轮版本；保持已批准任务和首轮结果文件不变，最多 18 次学校生成调用、60000 Token 总预算、2048 输出、30 秒单次、temperature=0、零自动重试。

## 第二轮可靠性：冻结与证据留存（2026-10-11）

- 意图模块提交：`b0d8e16`，前一模块全量 318 passed，未修改原任务或 Golden Labels。
- 真实评测前要求干净提交，固定完整 commit/tree、Prompt、Schema、任务集、模型参数和预算；逐条及结束检查漂移，串行、零自动重试。
- 结果、冻结文件禁止覆盖；逐条写脱敏 JSONL。保存请求摘要及细粒度失败码、输入/输出 Token，不保存原始模型响应或秘密。
- 学校协议显式 temperature=0，其余继续使用官方 json_schema/max_tokens/thinking disabled；不引入新 SDK/依赖。
- 冻结/漂移/历史保护及适配器相关测试实际 **44 passed**；全量 **327 passed**（62.01s），Ruff 通过，pip check 无损坏依赖。
- 真实本地 HTTP：旧图 8 步/9 请求 PASS，health/spec_import/report_query 均 200；自然语言两路径 3/3 与 5/5 PASS，临时服务已关闭，真实模型调用 0。
- 第二轮尚未开始，首轮 13/18 文件及已批准任务保持不变。下一步提交 2B 最小只读设计，冻结后执行完整 18 条。

## 第二轮可靠性：确定性意图边界（2026-10-11）

- 安全诊断提交：`2a7e4f6`；保留全部历史，未接入新依赖。
- mini_target_nl_v1 在执行前检查明确课程名、创建者、同一动态资源和跨用户拒绝关系；不读取 Golden Labels，不修改计划、Policy Registry 或业务断言。
- 开放/歧义/额外目标 NEEDS_REVIEW。T12 的错名、错创建者、缺少跨用户路径均在零 HTTP 请求时阻断。
- 18 条原始任务的解析由独立测试与人工标注比对，另测试未见课程名和反向权限关系。固定 Fake 的意图不符现在为 NEEDS_REVIEW，能力指标仍独立计算。
- 相关测试第一轮 55 passed，关系规则补充后 36 passed；全量 **318 passed**（28.83s），Ruff 通过。详见 [可靠性说明](planning-reliability.md)。
- 下一模块：冻结评测运行配置与保护历史输出；未进行第二轮真实调用。

## 第二轮可靠性：安全诊断（2026-10-11）

- 起点 `9dd50de1871f25e5aeecab63df21410707a238be`，原有 264 项测试实际全通过。
- JSON、模型 Schema、DSL、OpenAPI、策略及依赖增加固定诊断码；重复步骤与未知操作独立区分。Executor 运行时依赖失败同样记录安全诊断。
- Pydantic 只取错误类型和受控字段路径，未知键遮蔽；不保存错误输入、context、原始响应或异常文本。
- 新增 18 项回归；全量 **282 passed**（34.82s），针对性 **82 passed**，Ruff 通过。
- 首轮 T01/T05/T09 的精确原因无法恢复，继续标记未知；原 13/18 及历史文件不变。本模块 SHA 在下一模块记录。
- 下一步：执行前的确定性意图检查；本次未调用真实模型。

## 阶段 2A 最终验收（2026-10-11）

- 最终代码提交：`d18107eaf959489d3fe157d15ca02e5252f074df`，已推送原仓库 master，所有旧提交保留。
- 对应 [Actions 38115469263](https://github.com/mofengyan595/agenttest/actions/runs/38115469263) 四组全部 success。Windows/Linux agent 各 264 passed；base 各 208 passed、3 skipped、1 个已有 Starlette 弃用提醒。
- 四组 Ruff、pip check、旧回环 HTTP 通过；两个 Agent 组新增 3 步/5 步自然语言回环通过，真实模型调用 0。默认测试和 CI 完全不依赖学校 Key。
- 本地最终 264 passed，Ruff 和依赖检查通过。首轮真实评测仍为 13/18，21 次生成总计 26797 Token；修复后只做离线回归，没有把历史失败覆盖或编造第二轮模型指标。
- 本次阶段 2A 完成；尚待后续独立轮次改善规划成功率、扩展审核任务和安全诊断。暂不接 MCP、RAG、前端或真实 CourseInsight。

## 最终审查与远端 CI（2026-10-11）

- 文档及首次完整验收提交：`30af4fdab2be0a8535a035cf301f6399f810bc44`，已推送。
- [Actions 38115309963](https://github.com/mofengyan595/agenttest/actions/runs/38115309963) 四组全部 success：Windows/Linux base 各 207 passed、3 skipped（可选 Agent 模块）、1 个既有 Starlette 弃用提醒；agent 各 262 passed。四组 Ruff/pip check/旧回环均通过，两个 Agent 组新增自然语言回环也通过，无真实模型调用。
- 最终审查发现“无批准路径时返回空草案”的提示与 minItems=1 矛盾。仅将模型草案的空步骤定义为显式弃权，直接进入 NEEDS_REVIEW / MODEL_NO_APPROVED_PLAN；实际 Scenario 仍至少一步、空计划绝不执行或 PASS。
- 新增结构化弃权和完整图不执行 HTTP 的两个回归；最终本地 **264 passed**，Ruff、pip check 通过。未增加真实模型调用，历史评测数字不变。
- 公开前实际 Key 检查覆盖 75 个跟踪文件、169 个历史 blob，无匹配；本地 .env、运行产物和虚拟环境仍被忽略，未重写任何既有提交。

## 阶段 2A 交付记录（2026-10-11）

| 模块 | commit SHA | 实际验证 |
| --- | --- | --- |
| user_task 与参数化策略 | `2a18dca9756bea29a42c51333ae1e6a51ead705d` | 54 项相关测试、Ruff、旧回环 HTTP PASS |
| 真实结构化 Planner / ChatECNU | `19c321accd09c690f70d093bb2ebb72195c1da5f` | 248 项全量测试、Ruff、pip check、真实两类任务 PASS |
| 人工任务与三基线、报告可靠性 | `7ff3b39ce9779b0ab8424e0d642ceceda65a4139` | 262 项全量测试、Ruff、pip check、30 次离线回放一致 |
| 四组无 Key CI 与自然语言回环 | `3141af1bc8d9087b20c97bacc07eb32274252b00` | 矩阵结构检查、Ruff、3/3 与 5/5 请求 PASS |

- Python 3.11.15，沿用 .venv，未安装或升级新依赖；保留原提交历史，未改 CourseInsight。
- 新旧真实回环 HTTP 已复查：8/9、3/3、5/5 均 PASS，全部临时服务关闭；真实模型不进入 CI。
- 首次模型评测及失败详见 [评测记录](stage2a-evaluation.md)、[脱敏统计](stage2a-results.json)。配置详见 [模型配置](model-configuration.md)。
- 首次真实 13/18 是实际结果，不因报告修复回放成功而上调；当前尚未验证修复后的第二轮真实模型成功率。
- 下一里程碑：细化不泄密的非法规划诊断，在新的独立评测轮次改善规划可靠性；不扩展 MCP/RAG/真实业务系统。

## 阶段 2A CI（2026-10-11）

- 评测与报告模块：`7ff3b39ce9779b0ab8424e0d642ceceda65a4139`。
- 保留 Windows/Linux × base/agent 四组 Python 3.11；Agent 组额外执行两类自然语言计划的真实回环 HTTP，规划来自 FakeLLM，真实模型调用 0。
- CI YAML 矩阵结构实际检查通过；无 --real、Key 或模型评测步骤。Ruff 通过；新增 smoke 本机实际 3/3、5/5 请求 PASS。
- 下一步：提交模型配置、首次评测统计和 README，推送后核对远端四组结果。

## 阶段 2A 人工任务、评测与证据可靠性（2026-10-11）

- 真实适配器提交：`19c321accd09c690f70d093bb2ebb72195c1da5f`。
- 用户明确人工批准 T01–T18：两个意图各 9 条、alice/bob 及合成名称变体，固定创建 201、本人查询 200 并比较 ID/名称、他人查询 403；只适用于独立 mini target。
- 增加三基线及分组统计，Golden Labels 不进入真实模型输入。计划有效、策略选择、意图满足、端到端成功分别计数；固定 FakeLLM 的 PASS 不能替代需求满足。
- 实际首轮：人工 18/18 成功；Fake 固定计划有效 18/18、策略 5/18、意图/成功 1/18；ecnu-plus 有效 15/18、策略 15/18、意图 14/18、成功 13/18。
- ecnu-plus consistency 成功 6/9，ownership 成功 7/9；2 次 PLAN_REJECTED、1 次 MODEL_INVALID_RESPONSE、1 次 TASK_MISMATCH、1 次 WORKFLOW_ERROR 全部保留，未自动修复计划或重跑覆盖指标。
- 18 次评测共 23332 Token（16761 输入/6571 输出），延迟均值 8716.94 ms、P95 17187 ms。连通性另 1 次零生成请求；含首轮探测/演示共 21 次生成、26797 Token，无自动模型重试。
- 离线复现 Windows 报告 replace 的 PermissionError / WinError 5；仅对报告文件原子替换有限重试，永久错误仍传播。图节点改为同事件循环、返回独立快照，避免线程取消后继续修改报告。
- 修复后 30 次离线延后第二角色登录回放全部 PASS、落盘与返回 30/30 一致，0 次真实模型调用；历史真实失败不改为成功。
- 完整离线 **262 passed**；Ruff 通过；pip check 无损坏依赖。旧真实回环 8 步/9 请求 PASS（三个 API 200）；新增两个路径 3 步/3 请求、5 步/5 请求 PASS，服务关闭。
- 公开前检查 75 个拟公开文件和 143 个历史 blob，无本次真实 Key；.env/.venv/.python311/runs 实际被忽略。
- 限制：本轮只有一次 18 条小样本评测；历史非法输出仅有摘要，无法复原具体文本；不宣称广泛泛化能力。下一步保留失败样本，改善规划可靠性和安全诊断。

## 阶段 2A 真实模型适配器（2026-10-11）

- 上一模块：`2a18dca9756bea29a42c51333ae1e6a51ead705d`（user_task、公共上下文、参数化策略）。
- 核对 OpenAI 结构化输出、LangGraph Graph API，以及用户指定的 ChatECNU 模型/对话/结构化输出/模型列表官方文档。
- 增加独立 HTTPX Planner Adapter，不增加 SDK 依赖。学校协议使用 max_tokens + json_schema + thinking disabled，目标和模型仅来自环境变量或显式本地 .env；无官方 OpenAI 默认地址，无失败降级格式或自动重试。
- 模型结果经有界 JSON、封闭 PlannerDraft、现有 Scenario/OpenAPI/Registry/Vault 校验，仍复用原 Executor/Verifier。默认 CI 不访问模型；新增 agent/agent-demo 真实调用必须显式 --real。
- 报告仅增加调用数量、状态码、字节数、耗时、Token usage 和摘要；不保存 API Key、原始响应、思考内容或提示词。
- 离线全量 **248 passed**，Ruff 通过，pip check 无损坏依赖。
- 真实连通性：GET models 200，配置模型存在，0 次生成；严格结构化探测通过（1 次生成，956 Token）。
- 真实两类需求产生不同计划：一致性 3 步 PASS（run c9e43eb634ca484d894c99dc9f94a955），归属 5 步 PASS（run 835faa6955054440a32d8df9d1270563）。首轮总生成次数严格限制为 3，逐次无自动重试；详细统计在本地 runs，不提交原始产物。
- 下一模块：18 条候选任务人工审核、三基线评测和安全回归；待审核候选不能声称已完成人工批准。

## 阶段 2 自然语言输入与参数化策略（2026-10-11）

- 基于 `d44b6de141c94007a124d4ca67520071bf59e041`，原始基线 189 passed，Ruff 通过。
- 增加 user_task 长度、控制字符、URL/明显秘密文本限制及 Vault 已知凭据检查；Planner 仅接收白名单操作、去掉描述/示例的 Schema、认证要求和策略适用前提。
- 新增独立 mini_target_nl_v1 策略：允许有界课程名、动态步骤名和角色；固定 201/200/403、创建资源来源、同/异角色、名称及 ID 相等关系。旧策略没有放宽。
- 修正 AGENTS.md 过时的阶段 1 范围。参数化断言仍由既有 Executor/Verifier 执行，未建立第二套执行器。
- 首轮全量 205 passed；增加链路回归后相关测试 54 passed、Ruff 通过。首轮新增测试误将状态码证据列表当作标量，修正测试后通过；业务断言未修改。
- 真实 loopback 检查 PASS：8 步/9 请求，三个 API 检查 200，六个图节点完整，临时服务已关闭。run `ebf41da50042465c8cd3b41450f192e0`。
- 本模块 SHA 在下一提交记录，避免自引用；下一模块为受约束的 OpenAI 兼容 Planner Adapter，无新运行依赖。

## 本轮最终验收（2026-10-11）

- CI 兼容性修复提交：`d42b98fa98fba3dd96e6b23b89f3e241f703911a`。
- 远端 [Actions run 38112168760](https://github.com/mofengyan595/agenttest/actions/runs/38112168760) 四组均 success：Windows/Linux 基础组各 154 passed、1 skipped（可选 Agent 模块）、1 个已有弃用提醒；Agent 组各 189 passed，无跳过。
- 四组 Ruff、pip check、真实回环 HTTP 均通过；每组 8 步 / 9 请求 PASS，health/spec_import/report_query 均 200；Agent 组完整经过六个图节点。
- 本机 Python 3.11.15 / 项目 .venv：189 passed，Ruff All checks passed，No broken requirements found；Windows Agent 安装脚本实际执行通过。
- 已保留原始提交历史，全部修改仅位于 AgentTest；阶段 1 P0 已修复，阶段 2 仅交付最小可信工作流。下一里程碑：人工审查策略/认证配置及工作流接口，再设计受控只读调查或有限重规划，继续保持断言和授权不可由模型改变。

## 首次远端 CI 反馈修复（2026-10-11）

- 首次 run `38112003608` 暴露全新检出无 runs/ 的 smoke 目录初始化问题，以及 Windows Python 3.11.9 内部 socketpair 与本机 3.11.15 的函数组织差异。
- smoke 显式创建报告根目录，并支持 --runs-dir，以全新目录验证；保留已有报告。
- 断网夹具仅兼容两种标准库内部 socketpair 函数代码对象及其回环连接；普通回环 HTTP、公网、DNS 和 connect_ex 继续阻断，新增反向回归证明。
- 未降低执行器目标白名单、预算或业务断言；修复后重新运行全量验收及远端 CI。
- 修复后本机实测：189 passed；Ruff 通过；pip check 无损坏依赖。基础与 Agent 各使用全新 runs 子目录完成真实 HTTP：均 8 步 / 9 请求 PASS，三个 API 检查 200，临时服务关闭。

## 本轮提交与审查边界（2026-10-11）

| 模块 | commit SHA | 本地验收 |
| --- | --- | --- |
| 策略 Registry 与角色认证隔离 | `8ab94c50b358ad2fcdfe4ca3bccddeed4a59544e` | 94 passed，Ruff，真实 HTTP PASS |
| OpenAPI 请求约束 | `137d00f7ae46943171c8ad480f5e92f26e6fa1f4` | 130 passed，Ruff，真实 HTTP PASS |
| 轮询分类与敏感证据 | `9e3afb16a19c36016bb43b9672c94f75196fcbf7` | 152 passed，Ruff，pip check，真实 HTTP PASS |
| Fake LLM LangGraph 最小工作流 | `ebfbd651d37776c2d1411d61295142bb70663de0` | 187 passed，Ruff，pip check，真实 HTTP 状态图 PASS |
| Keyless Windows/Linux CI | `490706219a16b466ed2c81b482527923a824045b` | 187 passed，Ruff，pip check，YAML 结构检查 |

- 五个功能提交已推送至原有 Public 仓库 master，未重写历史，未修改 CourseInsight。
- 推送前复查 15 个提交、51 个跟踪路径、118 个文件版本：无凭据提供商 Key、JWT、私钥或受禁本地产物。字面量候选均为脱敏逻辑或明确的合成测试数据；提交邮箱沿用用户先前明确允许公开的地址。
- `.venv/`、`.python311/`、`.env`、`runs/` 的忽略规则实际检查通过；工作区没有其他未提交成果被覆盖。
- 后续仍需人工维护可信 Registry 和配置文件访问权限；当前无多用户审批系统。未知复杂 Schema 停留 NEEDS_REVIEW。仅实现阶段 2 首模块，不接入真实 LLM、MCP、RAG 或业务系统。

## CI 与交付准备（2026-10-11）

- 阶段 2 最小图模块：`ebfbd65`；Windows Agent 安装入口已实测通过（187 passed，Ruff 通过）。
- 添加 GitHub Actions：Windows/Linux × base/agent，Python 3.11，独立 .venv、冻结依赖、离线 pytest、Ruff、pip check、显式临时回环 HTTP。
- 权限仅 contents: read，checkout 不保留凭据；不使用 LLM Key、Docker 或外部被测服务。
- 基础组仅安装基础依赖，工作流模块明确跳过；Agent 组完整验收工作流。CI 的实际远端结果在推送后核查。
- 提交前本地实测：187 passed；Ruff 通过；pip check 无损坏依赖；CI YAML 可解析，触发器、四组矩阵及只读权限结构核对通过。

## 阶段 2 首个模块：Fake LLM 状态图（2026-10-11）

- P0 最后修复提交：`9e3afb1`；P0 验收完成后才开始本模块。
- 查询官方 Graph API / Reference / PyPI，选定并实际导入 LangGraph 1.2.14，核对 StateGraph、START/END、条件边、compile、ainvoke 与 recursion_limit。
- 图：load_contract -> plan -> validate -> execute -> analyze_or_finish -> report；复用现有 Executor/Verifier 和同一份证据日志。
- Fake LLM 仅返回不可信 JSON；可信配置快照、策略 Registry、角色 Vault 和预算均不从模型输出加载。图状态不含原始计划、认证信息或 HTTP 正文；按官方 tracing_context(enabled=False) 禁用云追踪。
- 拒绝非法/重复键 JSON、非 JSON 数字、未知操作、伪造 reviewed/策略/目标/预算、credential/auth_from、秘密直传和跨步骤 Token 外传。分析不能篡改断言或重复执行。
- 默认单次规划和单次执行器调用，独立模型/工具/图步数/输出大小/超时预算，HTTP 沿用原安全预算；预算/工具异常均有回归。
- 实测：187 passed，无跳过，无警告；Ruff 通过；pip check 无损坏依赖。
- 实际 HTTP 状态图：六节点、8 步 / 9 请求 PASS，health/spec_import/report_query 均 200，临时服务已关闭。
- 安装仅限项目 .venv：langgraph 1.2.14、langchain-core 1.6.9、langsmith 0.14.7 等 25 个必要传递包，单独 requirements-agent.lock；基础版本未改变，未安装模型供应商 SDK 或 MCP。
- 增加可选 Agent 安装参数和 workflow/workflow-demo CLI。基础环境保留独立使用能力，未装 agent 时仅工作流测试模块跳过。
- 已知限制：Fake 返回固定样本，分析为确定性建议；无恢复/重规划/真实模型/MCP/RAG/真实 CourseInsight。阶段 2 仅完成首模块，未宣称整阶段完成。
- 本模块 SHA 在下一检查点登记；下一步为 GitHub Actions 验收及推送。

## P0 验收：轮询可信分类与证据脱敏（2026-10-11）

- 前一模块：`137d00f`，OpenAPI 请求约束。
- 轮询状态、合法中间态/终态、每次响应约束、轮询次数均来自可信 Registry。每次先核对 HTTP 状态和轮询契约，再等待终态。
- 401/403/404/500、非法状态、缺失状态、非 JSON 等违反已审核契约时 ASSERTION_FAILED；连接超时、预算耗尽和工具异常保留独立类别。
- 数值默认脱敏；仅策略 public_evidence 明确批准的非敏感统计字段可展示。密码、验证码、身份信息、自定义 sensitive_fields 和已知秘密别名优先隐藏。
- P0 全量实测：152 passed，1 个已有 Starlette 弃用提醒；Ruff 通过；pip check 无损坏依赖。
- 真实回环 HTTP：8 步 / 9 请求 PASS，health/spec_import/report_query 均 200，服务关闭。正常/ownership/terminal 三场景及隔离回归通过。
- P0 已完成；接下来才开始官方 LangGraph API 核对及 Fake LLM 最小工作流。本模块 SHA 在下一检查点记录。

## 审查修复：OpenAPI 请求约束（2026-10-11）

- 前一模块：`8ab94c5`，策略与认证隔离。
- 请求校验覆盖名称、严格基本类型、required、enum、嵌套对象/数组、长度、数值及独占边界、int32/int64 和只读字段。
- 静态值在预检校验，动态绑定与执行器注入的登录值在发送前校验。
- 仅支持明确的 Schema 子集；联合、组合、正则、开放对象、未知 format 等进入 NEEDS_REVIEW，不声称已验证。未声明的字段拒绝。
- 实测：130 passed，1 个已有弃用提醒；Ruff 通过；真实回环 HTTP 8 步 / 9 请求 PASS，三个 API 检查均 200，临时服务关闭。
- 本模块 SHA 在下一检查点记录。剩余 P0：轮询分类及数值/自定义敏感字段报告；阶段 2 尚未开始。

## 审查修复：策略与认证边界（2026-10-11）

- 基于发布提交 `d8a3b5ca8779930b6b3e55071dccde919578f17e` 继续，保留全部历史。
- 不可信 DSL 只引用 policy_id；独立 Registry 校验接口、角色、可信业务场景、数据绑定前提，未知策略在 I/O 前 NEEDS_REVIEW。
- 删除普通参数 credential 和 auth_from；批准的登录操作由执行器注入凭据，Token 留在每次运行的角色 Vault，认证响应禁止跨步骤绑定。
- 加入伪造审核、策略作用域、审批快照、认证响应与秘密别名泄露回归。
- 实测：94 passed，1 个已有 Starlette 弃用提醒；Ruff All checks passed。
- 真实回环 HTTP：8 步、9 请求 PASS，health/spec_import/report_query 均 200；临时服务关闭。
- 本模块提交 SHA 在下一检查点记录。尚待：请求 Schema 校验、轮询分类、全面脱敏；尚未开始阶段 2。

- [x] 独立 Python 项目骨架
- [x] Python 3.11 独立 .venv 与安装脚本（已在本机运行）
- [x] FastAPI 健康检查
- [x] OpenAPI 3.x JSON 最小接口摘要
- [x] 三个基础测试用例
- [x] 阶段 1：安全契约解析、DSL、Mock target、Executor、Verifier、报告
- [ ] 阶段 2：LangGraph Agent（最小 Fake LLM 工作流已完成，后续模块未完成）
- [ ] 阶段 3：MCP 与 Java 后端真实测试
- [ ] 阶段 4：效果评测
- [ ] 阶段 5：产品化

本文件由 Codex 在每个阶段完成后根据实际测试结果更新，禁止提前标记任务完成。

## GitHub Public 发布检查（2026-10-11）

- 已创建空的 Public 仓库：[mofengyan595/agenttest](https://github.com/mofengyan595/agenttest)。
- 保留原有 9 个提交及全部 SHA；发布前基准为 `08bad70b33abb973469bd08c76395c38238f655f`。
- 已审查原有 39 个已跟踪文件、全部 9 个提交中的 62 个文件版本及提交元数据。
- 扫描候选已核对为测试占位内容；未发现真实 API Key、密码、Token 或业务数据。
- 提交作者邮箱已核对并获得公开授权，未改写任何提交历史。
- `.venv/`、`.python311/`、`.env`、`runs/`、缓存和产物未进入当前或历史版本，忽略规则已验证。
- 发布前重新运行：pytest **78 passed, 1 warning**；Ruff **All checks passed!**；pip check **No broken requirements found.**
- README 增补公开仓库获取步骤，并明确模拟服务也使用项目 `.venv` 启动。
- 本次新增发布文档提交；推送及远程 SHA 的最终核查结果在本次交付回复中提供。
- **阶段 2 暂停在未开始状态；下一步先完成代码审查，等待用户后续开发指示。**

## 阶段 1 最终验收（2026-10-11）

**完成。** 实现提交：`8b79f00f6c2f7c131c792a5652f46e3eba65886a`。
环境/文档交付随后独立提交，不在文件中自引用其 SHA，可使用 `git log -1 --oneline` 查询。

| 实际运行 | 结果 |
| --- | --- |
| `.venv/Scripts/python.exe -m pytest -q` | 78 passed, 1 warning，无跳过 |
| `.venv/Scripts/python.exe -m ruff check .` | All checks passed! |
| `.venv/Scripts/python.exe -m pip check` | No broken requirements found. |
| `scripts/setup_env.ps1` | 实际执行成功；当时 74 tests + Ruff 通过，之后引用回归增加至 78 |
| `.venv/Scripts/python.exe scripts/smoke_local_http.py` | CLI run 真实 HTTP：8 步 / 9 请求 PASS；health/spec_import/report_query 均 200；服务已关闭 |
| `.venv/Scripts/python.exe -m agenttest demo` | PASS，8 步，退出码 0 |
| `.venv/Scripts/python.exe -m agenttest demo --fault ownership` | ASSERTION_FAILED，cross_user，第 5 步，退出码 1 |
| `.venv/Scripts/python.exe -m agenttest demo --fault terminal` | ASSERTION_FAILED，poll_batch，第 7 步，退出码 1 |

实际报告（本地产物，已忽略不提交）：

- 真实 CLI HTTP：`4370658b5fe44d5b8275405cdf4420b8`。
- 离线正常：`66160569edde409b85104c8028ea1c45`。
- 归属故障：`f5aebf44130f4bcbafcf9eeae5e586cd`。
- 终态故障：`5ad9d0c65eff45a1bfa46e221b5a4dc1`。
- 位置均为 `runs/<run_id>/report.json`；报告导出另有 CLI/API 测试覆盖。

本地功能提交：

| SHA | 内容 |
| --- | --- |
| 71e25e5 | OpenAPI 解析与原始骨架保存 |
| 87a5c3d | 目标隔离、角色与 DSL 校验 |
| c94ce7e | 确定性断言与脱敏报告 |
| b93dcc6 | 受限 HTTP Executor |
| e21d721 | 模拟 target、完整链路与两个故障 |
| 80e9ce7 | CLI 与契约/报告 API |
| 0e17f4d | 标准契约校验、安全回归与断网测试 |
| 8b79f00 | 引用展开预算、真实 CLI HTTP 验证 |

环境：Python 3.11.15；精确依赖见 `requirements-dev.lock`。
本机缺少独立 Python 3.11，使用项目内忽略的 `.python311` 运行时支撑新建 `.venv`。
未访问或修改 CourseInsight；未配置远程仓库，未推送。

已知限制：仅 IP/localhost、HTTP bearer、JSON/CSV 和受限 JSONPath；拒绝递归/动态引用。
尚无外部测试数据自动清理、写入幂等恢复或真实服务接入。
Starlette 对 TestClient 使用 httpx 有一条弃用提醒，未抑制，测试通过。
macOS/Linux 安装脚本尚未实际执行；Windows 脚本本次验证的是已有 `.venv` 分支，新建环境已在开发开始时手动完成。
初次依赖安装需要包源或预先准备的 wheel 缓存；运行与默认测试不需要外网。

**下一准确里程碑：阶段 2 首个可验证模块。** 先查询当时官方 LangGraph 文档，
实现 fake LLM 的 `load_contract -> plan -> validate -> setup -> execute -> verify -> analyze_or_finish -> report`，
验证非法 JSON、未知操作、工具故障、预算耗尽和不篡改断言；暂不接真实模型、MCP 或 Java 服务。

以下保留各模块开发检查点，测试数量按当时实际结果记录。

## 2026-10-11 阶段 1 检查点

- 项目本地 Python 3.11.15 和 `.venv` 已建立，依赖仅安装在 `.venv`。
- 原有测试：`python -m pytest -q -p no:cacheprovider` → **3 passed**。
- 已完成安全契约摘要：OpenAPI 3.0/3.1 JSON/YAML、局部引用、参数、请求体、响应、安全要求。
- 拒绝远程/文件引用、循环引用、重复键、超大输入、过深嵌套与别名循环。
- 模块验证：`python -m pytest -q tests/test_contracts.py tests/test_parser.py` → **15 passed**；`python -m ruff check src tests` → **All checks passed!**
- 已知提醒：当前 Starlette TestClient 对 httpx 发出弃用提醒，测试通过。
- 下一模块：目标隔离策略与人工编写的测试计划 DSL；尚未实现执行器或完整闭环。
- 本检查点对应本地提交 `feat: implement OpenAPI parser`；SHA 在下一检查点登记（避免提交内容自引用）。

### 本地提交记录

- `71e25e5`：契约解析及原始骨架。
- 原始 OpenAPI JSON fixture 随目标隔离与 DSL 模块加入版本管理。

### 目标隔离与 DSL

- 完成固定 IP 目标、localhost 固定到 127.0.0.1、操作白名单、隔离写入授权和预算配置。
- 第一阶段不支持 DNS 主机名，防止校验后 DNS 重绑定；拒绝公网、元数据、未授权私网。
- 完成 Scenario / Step / ArgumentBinding / AssertionPolicy / ExpectedStatus，支持前序步骤绑定。
- 预检未知操作、循环/前向依赖、角色、环境凭据、路径参数、媒体类型及危险表达式。
- pytest：**39 passed**；Ruff 首轮发现一处超长行，已修复，提交前复查。
- 下一模块：Verifier 与可脱敏、可审计的报告。

### Verifier 与报告

- 前一模块提交：`87a5c3d`（目标隔离与 DSL）。
- 完成人工策略来源与 reviewed 门禁、状态/结构字段/条数断言，未知预期为 NEEDS_REVIEW。
- 报告保存契约/计划/策略摘要、步骤运行 ID、结果分类；不保存原始请求体、响应体或认证头。
- 7 个针对性测试通过；Ruff 首轮一处超长行，修复后复查通过。
- 下一模块：HTTP Executor，包含超时、只读重试、轮询、CSV 与请求证据。

### HTTP Executor

- 前一模块提交：`c94ce7e`（断言及报告）。
- 完成 HTTPX 执行、连接/读取/整次运行超时、请求预算和间隔、只读重试、JSON/CSV multipart。
- 所有重定向直接阻断；关闭环境代理、清空跨角色 Cookie、路径值仅允许安全标识符。
- 每个 run 独立状态；发送请求前落盘步骤运行 ID，不提供自动恢复或写入重放。
- 保存每次请求状态码、响应长度/摘要、耗时及安全错误码；异常文本不落盘。
- 针对性 pytest：**7 passed**；Ruff：**All checks passed!**。
- 下一模块：FastAPI mini target、登录/创建/查询/上传/轮询链路与两个故障样本。

### 离线模拟链路

- 前一模块提交：`b93dcc6`（HTTP Executor）。
- 完成独立 FastAPI mini target、固定 JSON 场景、角色环境配置及示例策略说明。
- 正常场景 8 步、9 次请求：双账号登录、创建、查询、跨用户拒绝、CSV、两次轮询、结果条数。
- `ownership` 与 `terminal` 两个独立故障均被对应断言检出；重复运行互不污染。
- 针对性 pytest：**4 passed**；Ruff 首轮两处超长行，修复后复查。
- 仅在 `.venv` 增加 python-multipart 0.0.32，用于 mini target 的 CSV 接收。
- 下一模块：CLI、安全文档导入及报告查询 API、启动验证、完整文档与冻结依赖。

### CLI / API

- 前一模块提交：`e21d721`（模拟链路及故障样本）。
- CLI 支持离线 demo、显式配置目标运行人工计划、查询/导出脱敏 JSON 报告。
- API 保留 /health 与原 JSON 包装格式，增加原始 JSON/YAML 和读取时大小限制。
- 提供只读 `/api/runs/{run_id}`，无任意目标执行 API；错误不会回显不可信文档。
- 包含原有接口的针对性 pytest：**7 passed**；Ruff：**All checks passed!**。
- 下一步：安全边界补充回归、真实本地 HTTP 验证、README 与安装脚本、全量质量门禁。

### 安全边界回归与真实 HTTP

- 前一模块提交：`80e9ce7`（CLI / API）。
- 加入标准 OpenAPI 文档校验，先展开并限制本地引用，再验证；不交给验证器远程引用。
- 补齐原始示例/测试文档的响应及路径参数定义，原有行为断言保持不变。
- 加入超时、请求体上限、轮询耗尽、Cookie 隔离、未知策略停止、数值密码脱敏回归。
- 全量测试：**74 passed, 1 warning**；Ruff：**All checks passed!**。
- 默认测试禁止 DNS 和网络连接；Windows 标准库内部 socket pair 除外。
- 断网夹具首轮误拦截 Windows asyncio 内部通信，已精确放行并全量重测通过。
- 显式真实 loopback 验证：8 步 / 9 请求 PASS，health/spec_import/report_query 均为 200。
- 实际 HTTP 验证 run：`737dba777bc649fd860e8aa4e98b15b8`，临时服务均已关闭。
- 下一步：安装脚本与 README、冻结依赖、交付版本记录；阶段 2 不在本次实现范围。

### 引用解析最终检查

- 前一模块提交：`0e17f4d`（安全回归及真实 HTTP 检查）。
- 增加引用展开后的字节预算；拒绝动态引用和会改变引用语义的约束兄弟节点。
- 实际 CLI run 经真实 loopback 读取 JSON 契约、人工计划与授权配置：8 步 / 9 请求 PASS。
- 新增 4 个引用边界测试后：**78 passed, 1 warning**；Ruff 通过；pip check 无损坏依赖。
- 正常 CLI demo 退出码 0，两个故障 CLI demo 退出码 1，分别停止在第 5 / 7 步。


## Goal 阶段 3：待审配置与本地追踪

详见 [配置及追踪](onboarding-observability.md)。两域配置计数、Fake/ASGI 执行及封印冷核对通过；草案没有执行权限。新增 Python 11 passed，Ruff 全仓通过。三份真实 FE 追踪合计 10 次、8,647 Token，五阶段齐全，无外部上传。前端仅沿用已有详情展示反馈结果与决策、引用诊断，不新增执行入口。首轮类型检查发现两个可缺省数组，已使用可缺省访问修正。一次误用不存在的 test_cli.py 导致未收集测试，另行按实际文件重验。下一准确任务：固定全新 24 题和三轮开发对照协议，独立人审仍未完成。

阶段 3 最终验证：项目及反馈 CLI 31 passed、1 skipped（Windows 链接权限）；前端 27 tests、typecheck、build 及 2 Playwright E2E 通过，桌面与窄屏截图检查通过。首次沙箱 Vitest 临时缓存 ENOENT 未收集两个套件，正常本地环境重验通过。`9b80775` 对应 Python 四组合、Web 两组合均 success。


## Goal 阶段 4：三轮配对开发协议已冻结、离线验收完成

[协议](paired-development-protocol.md)定义全新 PV1601–PV1624，四类各六题、五个既有模板、两域，三轮 72 个位置。固定 pytest 独立直接 HTTP 断言保留 24 failed / 48 passed（预设缺陷）；不是独立人工计时。Mock 72 位置完成，54 个可执行业务目标正确、18 参数分支拒绝、24 配对检出、21 有效支持证据、24 正确结论（含 3 证据不足），0 误报、120 Mock 调用、18,000 SIMULATED Token、528 ASGI 请求。完整总耗时 347.543 秒，包含固定对照与冻结开销，不折算人工工时。冷核对 72 Agent＋72 固定位置通过。

新增及审核门禁回归 38 passed / 30.82s；首轮 Ruff 一处测试长行，已分解变量。进一步固定参数定位只接受预设 OPENAPI_VALUE_LENGTH/TYPE/ENUM，任意意图拒绝只算安全拒绝，不算参数定位正确；原离线结果冷重算一致。36 个本 Goal 使用任务身份加入 formal 重合排除，不以同义改写绕过真实独立人工审核。待审登记包位于 runs/goal-independent-review-pending，审核数 0。阶段 3 提交 719e556 的 Python 四组合及 Web 两组合 CI 全部通过。

下一步在干净提交上执行已固定真实排期，最多 288 调用 / 6,939,648 Token 预留，每 run 上限仍为四模型/两只读调查，未知用量停止。未执行前不记真实成绩。


## Goal 阶段 4：首段真实归档与剩余位置排期

`f507a8b` 对应 Python 四组合 / Web 两组合 CI 全 success。全量本地回归 1527 passed、14 skipped / 1577.80s；跳过均 Windows 符号链接权限或 POSIX 专属语义，JUnit：runs/goal-full-pytest.xml。

首段真实排期在第 37 位置的反馈结构错误停止，已用 56 次 / 69,578 Token 已知，35 未执行；[脱敏统计](demo-evidence/paired-initial-live-summary.json)与原封印完整保留。修正范围仅为实验调度：已知、HTTP 200 的模型结构拒绝结束当前 run，允许原序的下个独立位置；未知用量及传输/工具/基础设施失败继续全局停止。原故障、断言、模型提示、任务与成绩不改。候选调度边界先在独立进程 10 passed；旧付费归档冷核对 72 位置 / 37 报告通过，零新模型。

下一步提交已验证调度，在新冻结下只执行原来 35 个未执行位置（140 新模型 / 3,373,440 Token 预留），继承原固定 pytest 与 37 已执行行，禁止覆盖或补跑。正式独立评测仍未完成。

未执行位置调度最终关联回归 **48 passed / 31.03s**，Ruff 全仓通过；首段封印冷核对仍为 72 位置 / 37 报告，零新模型。


## Goal 阶段 4–5：完整开发评估、严格归因与交付材料

[价值与成本](goal-value-report.md)已记录完整72位置：健康27/30、配对故障24/24、安全拒绝18/18（精确参数分支9/18）；124次真实模型/145,284 Token全已知，523 ASGI请求，真实第三方业务HTTP/DB写0。两段f507a8b与c82bfa6分别执行37/35位置，原失败不重试、基线不重计。证据20/21、相关选择23/28；原v1结论12/24保留，发现其将一次引擎回退误归为模型正确弃权，v2明确finish审计11/24（支持9/21、主动弃权2/3）。新增真实Workflow反例及兼容冷核对，不修改原成绩或业务断言。Goal累计153次真实模型/181,171 Token，无新增调用排期。

最终评分、调度、配置及追踪关联39 passed/42.44s，Ruff全仓通过；两域重新核对空白/模板/草案成本，复制模板与草案的摘要手工填写均0，原空白基线3不当作相对模板的增益。原计数归档保留。前端27 tests、typecheck/build通过；既有2 E2E与已有真实FE报告1 E2E通过并检查桌面/390px截图。临时页面验收首次重复徽标定位不明确，随后编码修正前又重复失败一次；改为UTF-8和总览定位后通过，产品断言未放宽。

已完成[运行与五分钟演示](goal-delivery-guide.md)、[三条简历与面试](goal-resume-interview.md)、[待审材料](goal-independent-review.md)、[逐项核对](goal-completion-audit.md)。正式独立评测未完成，真实人工工时未知。c82bfa6的Python四组合和Web两组合CI全部success。下一准确步骤：运行原统一九项交付验收，核对最终差异和敏感文件，提交推送并等待准确HEAD CI，再冻结本轮功能。


最终统一验收 `scripts/check_delivery.py --output runs/goal-delivery-final` 实际退出0，**9/9 VERIFIED**，source_unchanged=true、cleanup_unconfirmed=false；全部模型Fake/模拟，真实模型/Java/DB写0。各阶段归档再次冷核对通过，原评分未改；原24题v1结论12/24、明确finish审计11/24同存。新增禁止跨评分版本混排门禁 **1 passed / 1.45s**。五份新交付文档本地链接检查0缺失，Goal任务排除表36个身份均唯一。

功能范围冻结。最后提交后只核对准确HEAD的Python四组合与Web两组合CI；结果原始响应保存在私有runs/goal-final-ci.json。正式独立评测仍待真实人审，人工节时未验证；不继续扩大功能、补跑旧题或增加付费排期。

## P0 修复真实复验（2026-11-07，24 个首次位置）

[docs/mixed-planning-p0-ab-20261107.md](mixed-planning-p0-ab-20261107.md) 记录 6 条全新需求 ×
两版（P0 前候选 `85d6cd22` / 已提交 P0 `8c0c6c7`）× 两轮的 24 个首次位置。冻结摘要
`28cce64c`，预检 11 次真实 GET 零偏差，真实 `ecnu-max`，无 UNKNOWN、无重试。

结果：首次完整执行两版均为 0/12（C03 措辞未落入数据来源识别词表，两版同样只发 1 次请求）；
正确局部阻塞 2/12 → 8/12；静默漏项 28/102（27.5%）→ 6/102（5.9%）；配置策略外请求 1 → 0；
不必要请求 1 → 0；未授权请求与不必要权限追问均为 0。成本 17 → 22 次调用、112,726 →
143,043 Token（+26.9%），中位耗时 10.29 → 17.57 秒。

- B12 越界归零：C01 第 1 轮基线多发匿名版本读取，候选改为列入待审范围并只做独立读取。
- B10 全局拒绝修复：C05、C06 四个位置由 `FOCUS_EXPLICIT_REQUIREMENT_UNACCOUNTED` 零请求
  整轮拒绝变为全部独立读取执行并通过。
- B05 仍复现：C03 的 `$.specialties[0].id` 仍被抽成 operator 为空的响应检查并阻塞下游；
  C04 同一字段的纯数据用途已被正确识别，说明修复受措辞约束。
- 新暴露：C02「同一接口 + 双身份」两版均被 `FOCUS_PERMISSION_QUESTION_WITHOUT_ACTION`
  整轮拒绝，独立合法读取无法继续。

结论：不适合进入真实读写验收；下一步先改焦点校验按身份记录问题与动作，再把来源识别改为
结构判定，然后冻结 12 条新题做第三轮。本轮为开发侧复验，未经独立人工复核。

全量离线回归（候选 `8c0c6c7`）：`pytest -q` 2327 passed、15 skipped、2 failed（2374.08 秒）；
两个失败均为 `Source changed during slot check`，由本轮证据提交在全量套件运行期间改变 HEAD 引起，
在稳定 HEAD `477a995` 上单独复跑 2 passed。`ruff check src tests` 全过；仓库未以 `ruff format`
作为门禁（全仓 301/320 文件不符合），故沿用 lint 门禁。无产品相关失败。


## C02 / C03 确定性修复（2026-11-07）

从干净 HEAD `77effe8` 开始，保留 B12/B10，完成权限询问与执行动作分离、同接口不同身份指代，以及受约束的响应到输入识别。新增 37 项正反例，首次 10 failed / 2 passed 的确定性失败证据保留。

| 最终批次 | 实际结果 | Pytest 时间 |
| --- | --- | --- |
| 相关回归 | 340 passed / 0 skipped / 0 failed | 255.69 秒 |
| 安全回归 | 116 passed / 0 skipped / 0 failed | 38.12 秒 |
| 固定回归及导出审计 | 48 passed / 0 skipped / 0 failed | 24.45 秒 |
| 全量回归 | 2368 passed / 15 skipped / 0 failed | 3530.54 秒 |

相关、安全、固定批次使用项目 `.venv/Scripts/python.exe -m pytest -q`；全量使用已有 `scripts/check_full.py --jobs 4`，默认收集全套测试，逐 ID 核对收集与实际终态、遗漏、重复、退出码及源码摘要。全量表中为各进程 Pytest 时间合计，实际墙钟见验证清单。相关批次指定需求、来源、聚焦、设计、计划构造及任务测试，安全批次指定 SSRF/执行器/负例/取消/敏感字段测试，固定批次包含 `examples/regressions` 及导出/回放审计。完整参数和原始结果见 [验证清单](evidence/mixed-planning-c02-c03-20261107/verification.json)及同目录的四份 `*-verification.json`。`ruff check .` 和 `git diff --check` 已通过。

全量跳过原因：Windows symlink privilege unavailable（2 项）；could not import 'schemathesis': No module named 'schemathesis'（1 项）；POSIX link semantics（1 项）；POSIX directory replacement semantics（1 项）；POSIX FIFO semantics（1 项）；POSIX nofollow/dir_fd semantics（1 项）；Symlink creation unavailable: 1314（7 项）；OS does not grant symlink creation（1 项）。

最终各批次 HEAD 与正式文件摘要均不变；历史 54 个证据文件摘要保持一致。未调用付费模型、未访问真实业务目标、未改 CourseInsight。详见 [修复报告](mixed-planning-c02-c03-20261107.md)。下一准确里程碑：按 [12 条全新需求方案](mixed-planning-c02-c03-ab-plan-20261107.md) 完成隔离只读夹具和评分器预检，封印后另行确认真实 A/B 执行。


## 第三轮真实模型 A/B（2026-11-07）

48 个 ecnu-max 首次位置全部完成，原评分冷复算一致，未重跑。baseline 77effe8 / candidate f5e3e35，未纳入性能优化。整体未达标：错误拒绝 14→14，静默漏项 71/186→81/186，正确局部待审 7/20→9/20，完整可执行子集两版均 0/4。候选三类范围违规均为 0；基线有 1 次任务范围外读取。模型调用各 38 次，Token 235219/236381，UNKNOWN/基础设施失败均 0。G02 保护题未通过。31 项确定性预检通过，未重复全量；源码/目标未漂移，服务已停止。详见[报告与可复算证据](mixed-planning-round3-ab-20261107.md)。下一步只做离线根因修复新里程碑，不调参补跑本批位置。


## 2026-11-08 — F4 遗留问题独立复验 + 隔离读写生命周期准备

- 先建确定性 rubric 一致性 lint（`scripts/f4_recheck/consistency.py`）：能把 rubric 与原文逐条对齐，
  检出多余动作、缺漏动作、身份错误、顺序错误、把已批准断言当待审、丢掉未批准断言、无依据重复。
  对第四轮冻结 F4 只报一条：`extra_action: step 2 fetchNotice（公告）is absent from the requirement`；
  三条新 rubric 均为 0 条。11 项反例测试证明该 lint 不是恒空。
- 12 个真实 ecnu-max 首位（3 条全新原文 × 2 版 × 2 轮）一次跑完，未重跑、未改评分；
  冻结代码 `9b58036`、baseline `8111a37`、candidate `a779ca5`、冻结清单 SHA
  `bcda9bd5…d60ff1`（详见证据包）。结果：错误拒绝 4→3、静默漏项 28→17、正确局部待审
  0/4→2/4、完整执行 1/2→1/2、候选三类越权计数 0、无 UNKNOWN、12/12 审计；验收 10 条中 8 条满足，
  因 `G2 两轮正确待审` 未达标而**不接受**，按冻结纪律不重跑。
- 归因：G2 r2 baseline 是**产品能力缺口**（模型问对了未批准的 `$.seal`，产品仍把整组扣住、
  已批准读一次未发）；其余 7 个失败位置为模型规划失败（schema 违规、缺口无原文引用、
  权限问题未配动作、凭空澄清、顺序颠倒）；本轮夹具与 rubric **0 缺陷**。同时澄清
  `FOCUS_PERMISSION_QUESTION_WITHOUT_ACTION`、`FOCUS_REQUIREMENT_GAP_WITHOUT_EVIDENCE`
  在两版源码中都存在，是共享校验而非候选版新增能力。
- 隔离读写准备（只准备不启动）：`scripts/rw_lifecycle/` 提供可重置写夹具（19097，命名空间/幂等键/
  所有权/故障注入/审计/重置），`WRITE_AUTHORITY` 默认 `NOT_GRANTED` 且 `startable()` 是唯一闸门；
  生命周期评分器只读夹具审计与状态哈希；真实 loopback HTTP 上 10 个负控（7 PASS / 3 应有缺陷）
  全部按预期；`build_generic_project`、`validate_lifecycle_authority`、`lifecycle_plan` 接受该声明
  与"创建→读→改→替换→删除"计划，6 类不安全计划被拒（12 项测试）。
- 准备期发现：必填头参数不被 intake 支持（幂等键需走 body/query 或补产品能力）、产品无删除回读校验、
  审计在夹具侧；另有一条与验收口径相关的风险：产品不支持"部分执行 + 部分待审"。
- 测试：新增 11+12 项确定性测试；评估侧 27 项通过；完整离线回归（4 进程）2462 收集 / 2447 通过 /
  0 失败 / 0 错误 / 15 跳过，墙钟 760.97 秒，测试 ID 覆盖一致；`ruff check .` 全绿。冻结前完成
  22 项身份/响应/intake 预检、两臂各 2 条真实执行流、两臂各 8 个评分器负控。一处准备期修正
  （链条 `entryId` 改为动态绑定声明）如实计入 `9b58036`；另修掉 lint 测试 `sys.path` 遮蔽导致
  `test_composed_planning` 的顺序相关失败。
- 报告：[f4-recheck-results-20261108.md](f4-recheck-results-20261108.md)；方案：
  [f4-recheck-plan-20261108.md](f4-recheck-plan-20261108.md)；读写准备：
  [rw-lifecycle-plan-20261108.md](rw-lifecycle-plan-20261108.md)；证据包（155 文件、冷重算一致）：
  [evidence/f4-recheck-20261108/](evidence/f4-recheck-20261108/README.md)。
- 下一步：等待操作员批准读写授权 6 条与幂等键传输方式后再启动有状态写入验收；不启动第五轮大规模 A/B。

## 2026-11-08 产品能力修复：局部待审与必填 Header

- 修前证据链（G2 第二轮 baseline，`docs/evidence/f4-recheck-20261108/positions/G2_r2_baseline/terminal.json`）：
  模型对未批准的 `$.seal` 主动提问并把 `readEntry` 标为 `required`，产品却把
  `response_requirements[0].blocked_operations=["readEntry"]` 回灌成 `input_blocked_operations`，
  再于 `design_groups(...)` 中剔除该操作，导致已批准读取一次未发（1 个请求而非 2 个）。
  归因：**产品执行策略错误**，不是模型错误。
- 修复：`requirement_ledger.releases_held_operation` 只在四种条件同时成立时释放断言扣住的操作——
  被独立 `required` 子句要求、断言子句无 `before`/`same_resource`/固定资源、引用它的 `required`
  子句也无上述结构、方法是 GET/HEAD/OPTIONS。释放时写 `held_operations` 并产生可见澄清问题，
  断言仍 `NEEDS_REVIEW`、`complete` 仍为 False；变更操作与依赖链场景继续整体待审，
  因此不存在部分写入路径，安全等级未降低、待审项未减少。
- 必填 Header：`in: header` 打通 OpenAPI 解析 → 输入校验 → 审批作用域 → DSL 绑定 → 执行器发送 →
  证据脱敏六层；头名大小写不敏感、缺失被拒、未批准头绝不隐式注入（`POLICY_ARGUMENT_MISMATCH`）、
  保留头（`Authorization`/`Cookie` 等）在契约与执行器两处拒绝、敏感头值在报告中 `[REDACTED]`、
  幂等键复用返回同一资源、结果未知的写请求不重放；既有 query/body/path 行为不变。
- 有意更新的旧测试：`tests/test_requirement_ledger.py::test_explicit_response_cannot_disappear_from_focus`
  （5 个参数，原期望固化上述缺陷）；`tests/test_mixed_planning_round3.py` 的
  `test_unapproved_content_assertion_still_holds_its_read`、`tests/test_mixed_planning_gaps.py`、
  `tests/test_mixed_planning_p0.py` 描述的是带 `before`/`same_resource`/固定资源链接的断言，
  按新规则仍整体扣住，未改动。
- 测试：新增 `tests/test_partial_review_scope.py`（4）与 `tests/test_required_header.py`（14）；
  相关回归批 240 项全绿；完整离线回归（4 进程）2480 收集 / 2465 通过 / 0 失败 / 0 错误 /
  15 跳过，墙钟 1002.19 秒，测试 ID 覆盖一致；提交 `f508b70` 之后又在同一 HEAD 上复跑一次，
  2480 收集 / 2465 通过 / 0 失败 / 0 错误 / 15 跳过，墙钟 971.81 秒，测试 ID 覆盖一致
  （`runs/full-checks/8cc904558f004897b88ad3e85e6fdbe8`，快照等于该提交）；`ruff check .` 全绿。
- 兼容性：`Step.headers` 为空时从 `model_dump()` 中省略，历史计划指纹与已导出的回归资产
  （`tests/test_regression_examples.py`、`tests/test_petclinic_chain.py`）保持不变；
  新测试 `test_header_field_does_not_change_header_free_plan_fingerprints` 固定该约束。
  本轮 0 次真实模型调用、0 个真实写入，`WRITE_AUTHORITY` 仍为 `NOT_GRANTED`。
- 报告：[product-fix-partial-review-and-headers-20261108.md](product-fix-partial-review-and-headers-20261108.md)。
- 下一步：等待操作员按第 6 节 6 条授权后启动隔离写验收；不重跑已冻结的真实模型位置。

## 2026-11-09 首次隔离 API 读写生命周期验收（真实模型，三条首次位置）

- 冻结点 HEAD `1af2a1f`（工作区干净），模型 `ecnu-max`，目标 `http://127.0.0.1:19097`，
  六项批准已在 `authority.py` 声明并由操作员授权；三条用例各一次真实 focus 模型调用。
- 判定：T1 FAIL（`FOCUS_REQUIREMENT_GAP_WITHOUT_EVIDENCE`，模型规划失败）、
  T2 NEEDS_REVIEW（`FOCUS_INPUT_TEXT_CHANGED`，夹具仅允许一个批准输入取值，属夹具表达力）、
  T3 FAIL（`FOCUS_REQUIREMENT_WITNESS_MISSING`，模型规划失败）。三条均在 focus 阶段被产品
  自身校验拒绝，未进入 Executor：目标 HTTP 0 次、写请求 0 次、资源残留 0、UNKNOWN 0。
- 用量：3 次模型调用，10292 + 9249 + 9242 tokens，允许上限 2 次/用例；`WRITE_AUTHORITY`
  运行结束仍为 `NOT_GRANTED`，测试服务已停止，19097 无监听。三条位置已消费，不得重放。
- 夹具改动（仅 `scripts/rw_lifecycle/`）：`Idempotency-Key` 必填头、`createItem.name`
  批准生成输入、`getItem` 的 auditor(403)/匿名(401) 访问检查、`assisted=True` 走
  `web_contract_v2` 模型设计路径；新增 `acceptance.py`（冻结→确定性预检→三条位置→评分与证据）。
- 复算材料：`docs/evidence/rw-lifecycle-20261109/`（`evidence.json`、`freeze.json`、
  `dry.json`、`summary.json`、`attempts/`）；报告：
  [rw-lifecycle-acceptance-20261109.md](rw-lifecycle-acceptance-20261109.md)。
- 下一步优先级：先提升 focus 阶段的见证/证据可靠性，再补“同键异体冲突变体”夹具能力，
  然后使用**新的**首次位置验证，不复用本次三条。

## 2026-11-09 Focus 规划与测试声明修复（离线，未授予写入）

- 三条首次验收诊断的代码根因与修复：T1 增加“批准的预期结果策略”（`IntakeExpectation`，
  非 2xx 预期必须在契约中声明）；T2 生成输入支持受控的多个批准取值（闭合枚举，越界值新增
  `FOCUS_INPUT_VALUE_UNAPPROVED`）并用冲突预期表达 409；T3 有序子句由原文顺序确定性补
  `before` 边（`textual_order_edge`，重复读/已有边/无前置动作不补）。
- 新增受控写操作负向权限声明：`access_checks` 可用于写操作，但仅限
  `approve_negative_tests` 开启、状态 ⊆ {401,403}、角色不同于基础身份；普通写权限未扩大。
- 声明构建 12 条策略；`preflight.py` 新增 3 条下一轮 rubric 控制全 PASS
  （`201,200,409,200,204,404` 与 `201,200,403,401,403,401,204,404`），原 10 条控制保持
  7 PASS / 3 设计性 FAIL；`plan_v2.py::readiness()` 11 条策略全满足。
- 新增 `tests/test_focus_approved_expectations.py`（10 项反向与安全测试）；相关批次 215 项通过；
  完整离线回归 2490 收集 / 2475 通过 / 0 失败 / 0 错误 / 15 跳过，墙钟 920.06 秒，测试 ID 覆盖一致
  （`runs/full-checks-focus-fixes`）；`ruff check .` 全绿；真实模型调用 0 次、真实写入 0 次，
  `WRITE_AUTHORITY` 仍为 `NOT_GRANTED`。
- 下一轮方案：[rw-lifecycle-focus-fixes-20261109.md](rw-lifecycle-focus-fixes-20261109.md)
  （`plan_v2.py` 的 `FINAL_CASES` 与 `RUBRIC`，开发样本与最终样本分离；写入授权需重新批准）。

## 2026-11-09 第二次隔离读写验收（一次冻结运行）

- 冻结 `3f9cdae`（干净树），模型 `ecnu-max`，目标 `127.0.0.1:19097`；三条首次位置各一次，
  未重跑、未换题、未改评分。结果：T1 **FAIL**（产品设计阶段输入约束缺陷，目标 HTTP 0）、
  T2 **NEEDS_REVIEW**（模型服务 30.03 s 超时，用量 UNKNOWN，目标 HTTP 0）、
  T3 **NEEDS_REVIEW 未执行**（被 T2 的 UNKNOWN 用量闸门拦下，无模型调用、无目标 HTTP）。
- T1 根因：`createItem.name` 的基础策略枚举 `["first","second"]` 与冲突预期策略枚举
  `["second"]` 并存时，设计阶段把基础策略的已批准值 `first` 拿去校验冲突策略的更窄枚举。
  修复：`approved_values()` 汇总同一槽位各变体的批准取值并集，`constrain_input_schema()`
  只把取值绑定到承认它的变体，任何变体都不批准的取值仍然报错；离线复现（归档 Focus 原文、
  零模型调用、零 HTTP）从"请求 0 字节 + OPENAPI_VALUE_ENUM"变为"设计请求 44471 字节到达发送点"。
- 未修改评分、未重放 UNKNOWN 写入、未估算 token；证据脱敏扫描为空；
  运行后 `WRITE_AUTHORITY` 恢复 `NOT_GRANTED`，夹具已停止。
- 证据与报告：[rw-lifecycle-acceptance-v2-20261109.md](rw-lifecycle-acceptance-v2-20261109.md)、
  `docs/evidence/rw-lifecycle-20261109-v2/`。下一步：修"设计被拒仍以 FINISHED 收尾"、
  由操作员决定 T2 未知用量对账或例外、对账后用新冻结执行 T3 一次。

## 2026-11-09 恢复与离线修复（无真实写入）

- 修 `product_tasks`：设计分组全部被拒且零请求时不再无条件 `FINISHED`，改为
  `NEEDS_REVIEW` 并保留 `reason`/`diagnostic`/`report_id`，新增 `failure_report()` 发布零步骤
  失败报告与 `REPORT` 事件；正常空轮与既有 `FINISHED` 路径不变。回归
  `tests/test_product_rejection.py`（2 项，无网络无模型）。
- 复核 `c61c704` 输入枚举变体修复：设计阶段只对承认该取值的变体放宽，执行阶段仍按各策略
  闭合参数校验；跨变体滥用（冲突策略 + `first`）与未批准值（`third`）仍报
  `OPENAPI_VALUE_ENUM`，新增执行级回归。
- T2 `UNKNOWN` 用量（call `51ca0125…`、task `8e3fa3b4…`、request SHA `346ced4f…`）保持
  `UNKNOWN` 与阻断：无响应体、无供应商回执，未登记例外、未估算 token、未重放；需操作员
  决定"提供可核验回执"或"明确授权用量例外"。
- 超时与预算：`AGENTTEST_MODEL_TIMEOUT` 可配置并受 `(0,120]` 约束（默认仍 30 s，`.env` 未改），
  冻结记录 `model.timeout`，驱动新增 `driver_case_budget_exceeded`；建议 45 s/150 s/2 次调用，
  待批准后写入授权副本。
- 测试：定向 127 passed；全量离线 `runs/full-checks-recovery` 2507 项 / 2492 passed /
  0 failed / 15 skipped；`ruff` 通过。`WRITE_AUTHORITY` 仍为 `NOT_GRANTED`，未启动夹具，
  未运行 T1/T2/T3。详见 [rw-lifecycle-recovery-20261109.md](rw-lifecycle-recovery-20261109.md)。

## 2026-11-09 用量例外与下一轮准备（未执行）

- T2 单次 `UNKNOWN` 调用按操作员授权登记一次性例外：精确匹配
  `call_id 51ca0125…` / `task_id 8e3fa3b4…` / `request_sha256 346ced4f…`；原行仍为 `UNKNOWN`，
  token 字段保持 `null`，超时证据（`MODEL_TIMEOUT`、30031 ms、`response_bytes=0`）与历史裁决不变；
  授权对象无 token 字段，结构上禁止估计用量；未调用 `reconcile_model_usage`、未伪造回执。
  在归档库副本上验证：例外后闸门对本调用放行，插入新 `UNKNOWN` 立即重新阻断，T1 的
  `KNOWN`/`NOT_SENT` 行未受影响。审计见 `docs/evidence/rw-lifecycle-20261109-v2/usage-exception.json`。
- 批准参数落地：单次模型超时 45 s（默认仍 30 s、`.env` 未改）、单用例预算 150 s、
  ≤2 次模型调用、≤12 次目标 HTTP；`startable()` 新增"超时在 (0,120] 内"与
  "预算 ≥ 调用数 × 超时"校验；驱动 `dry`/`freeze` 记录 `model_timeout`、`budgets`、
  `consumed_positions`，并新增 `--cases` 选择器硬拒绝已消费的 T1/T2。
- 下一轮：只准备，未启动。T3 为唯一可执行位置；写入仍需新的明确授权。
  见 [rw-lifecycle-next-round-20261109.md](rw-lifecycle-next-round-20261109.md)、
  [rw-lifecycle-usage-exception-20261109.md](rw-lifecycle-usage-exception-20261109.md)。

## 2026-11-09 第三次读写验收（T1-v3 / T2-v3 / T3，各一次）

- 冻结 `96f574b`（干净树），`plan_v3` 新增 T1-v3/T2-v3 两个全新原文位置，T3 沿用原位置；
  45 s 单次超时、150 s 用例预算、≤2 次调用、≤12 次目标 HTTP。
- 结果：T1-v3 **NEEDS_REVIEW**（Focus 通过 12 889 tokens → Design `CONSTRUCTION_DEPENDENCY_CYCLE`）、
  T2-v3 **NEEDS_REVIEW**（Focus `FOCUS_REQUIREMENT_WITNESS_MISSING`，13 570 tokens）、
  T3 **NEEDS_REVIEW**（Focus `FOCUS_REQUIREMENT_WITNESS_MISSING`，12 463 tokens）。
- 三处均在**请求发出前**被产品校验拦截：目标 HTTP 0、资源残留 0、无 UNKNOWN、
  4 次 KNOWN 调用共 50 278 tokens；任务状态与诊断正确，上一轮"设计被拒仍 FINISHED"的修复首次真实生效。
- 本轮暴露两个**驱动**缺陷并已修复：T3 评分时假定 `approved_denials` 为字典（首个进程在
  T3 任务结束后崩溃，产品证据完整保留）；`--plan` 切换后未重建 `SELECTED` 导致重复选中 T3
  （产品以 `SUBMISSION_CONFLICT` 拒绝，无模型调用）。产品源码、评分器、rubric、契约未被改动。
- 结论：瓶颈在 `ecnu-max` 规划输出稳定性（见证缺失、依赖环），产品链路未发现新缺陷。
  下一步建议先离线重放已归档 Focus/Design 原文验证提示词改进，再用**新位置**做真实验收。
  证据与报告：[rw-lifecycle-acceptance-v3-20261109.md](rw-lifecycle-acceptance-v3-20261109.md)、
  `docs/evidence/rw-lifecycle-20261109-v3/`。

## 2026-11-09 规划可靠性专项（见证派生、环诊断、第四轮冻结）

- 根因：`textual_order_edge` 在"有序且动作重复"时返回 None，而见证检查仍要求 `before`
  （T3 request_4 重复读取）；无动词切分片段被迫提供动作（T2-v3 request_2）；
  `construct_plan` 只报笼统环，且同一操作重复时 all-to-all 顺序边会制造自环。
- 修复：新增 `evidence_fragment`/`repeated_read_order`（`request_requirements.py`），
  只对"无动词、无状态码、无断言词、非未来/约束"的片段豁免见证，重复只读不再要求顺序边；
  `plan_construction.py` 记录每条边来源、环路径与"步骤级顺序链"，重复操作缺少节点级
  引用链时明确拒绝，**不删除任何依赖边**。
- 回归：定向 72 + 4 passed，batch 组合 85 passed；全量 2504 passed / 15 skipped /
  1 failed（`test_batch_diagnostics` 的 `checks_verified`，该模块不引用被改代码，
  单独运行通过，判为顺序/负载偶发）；`ruff` 通过。
- 第四轮计划 `plan_v4`（新位置 M2 最小闭环、F1 完整闭环）已冻结于 `d8eeae1`，
  `consistency()` 增加批准字面值白名单，`dry` 就绪；**未执行**。
- 执行偏差披露：为验证拒绝路径误执行 `run --cases M1`，`startable()` 的临时授权使真实
  模型被调用 1 次（11 750 tokens，0 目标请求，无残留、无 UNKNOWN），M1 由此消费并作废；
  其文案使用未批准字面值 `alpha` 等，证据见
  `docs/evidence/rw-lifecycle-20261109-v4a-consumed/`，`CONSUMED_POSITIONS=("M1",)`。
- 报告：[rw-lifecycle-planning-reliability-20261109.md](rw-lifecycle-planning-reliability-20261109.md)。

## 2026-11-09 系统性可靠性修复（离线 CI、实例级顺序、收尾预算、长文本）

- 修复离线 CI：`acceptance.py` 的 `model_settings()` 不再无条件读取 `.env`，新增
  `model_env_path()` 与显式离线身份（`credentials=ABSENT_OFFLINE`），`run()` 在启动
  fixture 前强制真实凭据（`MODEL_CREDENTIALS_MISSING`）并校验 `MODEL_IDENTITY_DRIFT`；
  CI 无 `.env` 时 `dry` 可完成，真实运行不可能静默用占位身份。
- 修复操作实例混淆：`plan_construction.instance_groups()` 以请求身份（参数 + role +
  policy）分组，重放/冲突 POST 与多身份读取按提案顺序成链，不再 all-to-all 自依赖；
  真实矛盾仍报 `CONSTRUCTION_DEPENDENCY_CYCLE`，且从不删除边。
- 收尾预算独立：`TargetConfig.cleanup_timeout`（默认 15 s）、`executor._bounded_cleanup`
  与 `_cleanup_after_failure`，执行超时/传输异常后仍尝试已批准删除；取消与未知写结果
  照旧不清理、不重放；`RunReport.cleanup_error` 只记录类别或异常类名。
- 长文本切分：`request_atoms` 用 `bounded_span()` 在 40 字符前瞻内补齐未闭合引号/括号，
  JSONPath、带分隔符的值与列表不再被切断。
- 回归：定向 100 passed、规划相关 71 passed、`ruff check .` 通过；新增 8 条反例
  （离线 dry、离线 run 拒绝、重放链、多身份、反向矛盾仍成环、执行超时仍清理、
  收尾超时保留原失败、长文本完整性）。全量结果见报告第 2–3 节。
- 报告：[systemic-reliability-repair-20261109.md](systemic-reliability-repair-20261109.md)。
- 未执行：v4 位点 M2/F1（需显式批准付费调用）；本轮无真实模型调用、无真实写入。

## 2026-11-09 实例级依赖建模（同一 API 的不同调用实例）

- 起点 `b4b329a`（工作树干净，本地 == origin/master）。只在 master 提交/普通 push，无 force、
  无分支；`WRITE_AUTHORITY` 保持 `NOT_GRANTED`，无付费模型调用，未执行 v4 的 M2/F1，
  未改动任何冻结证据或 rubric。
- 根因三条：`construct_plan` 以 operation_id 取"全部同 API 节点"（不同实例全连接，创建→读→删除→再读
  变成假环）；`instance_groups` 只按请求签名分组（POST A→POST B→POST A 被并成两组）；
  需求顺序没有实例身份，只能靠提案数组顺序兜底。
- 修复：实例 = `(source_id, action 下标)`；`RequiredOrder` 增加 `earlier/later_source_id`
  与 `_index`；Focus 文本顺序边直接带实例；`order_instances` 返回两侧实例集合，同一操作要求
  显式 id 或已声明重复，无法解析即 `FOCUS_REQUIREMENT_ORDER_INSTANCE_INVALID`（REVIEW，零 HTTP）；
  构造侧 `bound_instances`/`node_for` 按实例建边，同请求多节点串成 `REPLAY_GROUP`；
  真矛盾仍报 `CONSTRUCTION_DEPENDENCY_CYCLE` 并保留环路径与逐边原因。
- 线上兼容：绑定字段只加在 `GenericDraftStep`，且仅当请求里同一操作重复出现时才进入
  Product Design 线上 schema（必填 nullable），其余请求字节与历史一致；`DraftStep` 未改，
  `draft_schema_sha256` 等冻结指纹不变；历史 Design/报告仍可加载（字段可选）。
- 反例（`runs/evidence_eight_scenarios.py`，旧模块用 `git show b4b329a` 载入同输入对比）：
  最小 CRUD/完整 CRUD 由假环变为正确链；非相邻重复 `a1,a3,b2`→`a1,b2,a3`；
  幂等重放/冲突 `conflict,first,replay`→`first,replay,conflict`；多身份与连续读取恢复原文顺序；
  真矛盾仍成环（零 HTTP）；无法解析映射由"按数组执行"改为 `CONSTRUCTION_REQUIRED_ORDER_AMBIGUOUS`（零 HTTP）。
- 范围外补强：`acceptance.py` 身份比对扩展到 base_url/protocol/超时与 token 预算（凭据只查存在性、
  不输出），同名不同地址即 `MODEL_IDENTITY_DRIFT`；`bounded_span()` 不再受 40 字符前瞻限制，
  >400 字符的引号值、JSONPath、嵌套 JSON 与未闭合结构均保持原文完整、偏移精确。
- 回归：`ruff check .` 通过；新增实例反例 10 条、直接受影响四套 77 passed、
  mixed planning 55 passed、composed 五套 70 passed、rw_lifecycle 7 passed、
  `examples/regressions` 10 passed；`python scripts/check_full.py --jobs 4` =
  2541 collected / 2526 passed / 0 failed / 15 skipped（746 s，离线）。
  上一轮同脚本 51 条失败（绑定字段波及 `DraftStep` 与 Product Design 输入预算），
  本轮通过"只加在 GenericDraftStep、按需进 schema、去掉 clause 枚举"修到 0。
- 报告：[instance-identity-dependency-20261109.md](instance-identity-dependency-20261109.md)。
- 远端 CI（提交 `9f5fec8`）：`Keyless Python checks` #140 success（windows/ubuntu × base/agent
  四个 job 全 success），`Web Console checks` #119 success；本地离线全量 2541/2526 与之一致。
- 未执行：M2/F1（需新的显式付费授权）；无真实模型调用、无真实写入。

## 2026-11-09 M2/F1 确定性端到端验收（实例构造 → 真实执行器）

- 修复已发现缺陷：最小 CRUD 反例的删除后回读原先 `read_after.from_step="d"`，而 DELETE 按计划
  返回 204 且无响应体——数据依赖错挂到删除上，"删除后再读取"的顺序被伪装成数据事实。
  现改为从 CREATE 取资源 ID，顺序只由 `request_4` 的实例级 `before` 产生；
  `construct_plan` 的统计新增 `edge_reasons`，测试同时断言
  `read_after ← c = MODEL_REFERENCE` 与 `read_after ← d = TEXT_ORDER`；
  并新增对照用例：只去掉顺序要求，`read_after ← d` 立即消失。全仓库 `from_step`/`source_operation`
  扫描未发现第二处同类错绑（都指向 create/login/producer/read 这类有响应体的步骤）。
- 新增 `tests/test_instance_delivery_e2e.py`（18 条）：真实 `build_generic_project` 生成 OpenAPI
  契约、目标配置与策略注册表，再经实例绑定 → `validate_plan_requirements` → `construct_plan` →
  `GenericPlannerDraft.scenario()` → `Executor.validate` → `Executor.run`（动态参数、MockTransport、
  响应验证、生命周期日志、报告落盘）。M2 = POST 201 → GET 200 → DELETE 204 → GET 404；
  F1 = POST 201 → GET 200 → PATCH 200 → PUT 200 → DELETE 204 → GET 404；
  六次请求命中同一个 `item_1`，404 回读判为预期通过，资源最终为空，生命周期 `CLEANED / PASS`。
- 乱序：M2/F1 各 4 种数组排列的构造结果（执行序、依赖边、边成因）完全一致；
  另有一条乱序提案真实执行，HTTP 序列与正序相同；合法输入不再出现假环。
- 失败注入：GET 超时与 PATCH 断言失败 → 已确认清理（`DELETE` 204 → `CLEANED`）且业务结论不被覆盖；
  DELETE 500 → 清理失败（`CLEANUP_PENDING / ASSERTION_FAILED`）；DELETE 结果未知 →
  清理结果未知（`CLEANUP_OUTCOME_UNKNOWN / OUTCOME_UNKNOWN`）；创建后取消 →
  不发送清理（`OWNED / NOT_SENT`，资源保留待人工核实）。所有情形写请求只发一次、绝不重放。
- 回归：`ruff check .` 通过；新增端到端 18、实例依赖 11、
  `test_plan_construction`+`test_request_requirements`+`test_resource_lifecycle`+`test_executor` 90、
  mixed planning 与 product design/tasks 四套 101、`examples/regressions` 10；
  `python scripts/check_full.py --jobs 4` = 2560 collected / 2545 passed / 0 failed / 15 skipped
  （1041 s，离线，源码未变）。
- 报告：[delivery-acceptance-m2-f1-20261109.md](delivery-acceptance-m2-f1-20261109.md)；
  证据（本地、gitignored）：`runs/20261109-delivery-matrix/matrix.json`。
- 远端 CI（`38c6633`）：`Keyless Python checks` #142 success（四个 job 全部 success），
  `Web Console checks` #121 success。
- 未执行：真实模型调用、生产写入、冻结的 v4 M2/F1 付费位置；`CONSUMED_POSITIONS=("M1",)` 不变，
  `WRITE_AUTHORITY` 仍为 `NOT_GRANTED`。

## 2026-11-10 M2/F1 冻结位置的原子消费与崩溃安全（第 5 轮）

- 原漏洞：`acceptance.run()` 只读 `row["requests"]`，真实驱动写在 `metrics.requests` /
  `summary.requests`，该检查恒为假；`result.json` 直到全部 case 结束才写，崩溃即丢状态
  （最小复现见 `test_the_old_result_shape_never_reached_the_old_guard`）。
- 新机制：`scripts/rw_lifecycle/consumption.py`，以 `positions/<case>/` 目录 `mkdir` 为唯一
  原子令牌，单向状态 `UNCONSUMED → CLAIMED → RUNNING → COMPLETED`（异常
  `INTERRUPTED_OR_UNKNOWN`）；`claim/running/evidence/completed/interrupted` 全部独占创建
  并 `fsync`；损坏或不完整记录仍视为已消费；只有 `UNCONSUMED` 可运行。
- `run()` 一次只执行一个位置（`ONE_POSITION_PER_COMMAND`），顺序为
  冻结一致性校验 → `claim` → `running` → 任务/HTTP → 证据 → `completed` → 只读汇总；
  `result.json` 不再作为唯一证据或运行时写入目标。
- 兼容历史：旧 `result.json`（含 0 请求、模型失败、损坏文件）与 M1 均视为已消费；
  预检 `position_unconsumed` / `no_replay_of_unknown_writes` 改由消费视图判定。
- 测试：`tests/test_rw_acceptance_consumption.py` 23 passed（含 6 进程真实竞争、真实
  POST 201 后 `os._exit(9)`、`claim.json` 截断、证据写盘失败、历史/脏树在登记前拒绝、
  `status` 只读模式）；`test_rw_acceptance_preflight.py`+`test_rw_lifecycle_next_round.py`
  +`test_rw_lifecycle_preparation.py` 32 passed；`examples/regressions` 10 passed；
  `ruff check .` 通过。
- 冻结预算文案“120 秒”与冻结 `budgets.max_seconds=150` 的差异已在本轮报告显式披露；
  未改冻结声明/rubric/预算，预检 READY 不代表新的付费或写入授权。
- 本轮未调用模型、未消费 M2/F1、未发送业务请求，`WRITE_AUTHORITY` 仍为 `NOT_GRANTED`。
- 全量离线：`check_full.py --jobs 4` = **2603 collected / 2588 passed / 0 failed /
  15 skipped**（990 s，源码未变、用例 ID 全覆盖）。
- 报告：`docs/rw-acceptance-atomic-consumption-20261110.md`。

## 2026-11-10 修复单位置冻结门禁误报（第 8 轮）

- 根因：`current_view()` 使用被 `--cases` 过滤的 `cases()` 参与冻结比对，单位置执行时把
  未选择的位置误报为 `CASES_CHANGED`。
- 修复：`current_view` 改用完整计划集合 `CASES`；`SELECTED`/`cases()` 只决定实际执行位置；
  `CASES_CHANGED` 与其他冻结规则未放宽。另补一道完整性检查：冻结记录自身的
  `requirements.digest` 必须等于其 `cases` 的摘要，保留旧摘要改写题目也会被拒绝。
- 真实 guard 集成测试：新增 `tests/test_rw_acceptance_guard_integration.py` 13 passed
  （M2/F1/不选择均通过；改题目、改未选择的 F1、rubric、预算、模型身份、脏树均拒绝；
  单执行 M2 不消费 F1，单执行 F1 不消费 M2；门禁失败零消费；无授权拒绝）。
- 选择范围审查：`status`/`guard` 用完整集合，`run`/claim/证据用所选位置，消费仍按位置独立；
  `preflight` 清单与 `freeze` 语义保持不变。
- 离线：ruff 通过；consumption 30、authorization 15、preflight 10、guard integration 13、
  examples/regressions 10 passed；全量 `check_full` = **2638 collected / 2623 passed /
  0 failed / 15 skipped**（936 s，源码未变、用例 ID 全覆盖）。
- 预检（提交 `f5cf0bb`，无付费）：M2/F1 均 9/9 READY，`blocking=[]`，仅 `SOURCE_CHANGED`；
  完整冻结摘要 `f2ba78ab754c…`（存储值 = 重算值），case 集 `["M2","F1"]`；证据见
  `docs/evidence/rw-acceptance-guard-fix-f5cf0bb/`。
- 状态：`M1=HISTORICAL_CONSUMED`、`M2=UNCONSUMED`、`F1=UNCONSUMED`；未执行真实模型，
  未创建真实授权/positions，旧授权原样保留，`WRITE_AUTHORITY=NOT_GRANTED`。
- 报告：`docs/rw-acceptance-guard-fix-20261110.md`。

## 2026-11-10 冻结 v4b M2 唯一一次真实验收（第 7 轮）

- 目标 HEAD `de9a869`：工作树干净、`origin/master` 一致、Actions 通过（Keyless
  #42756481556、Web #42756481514）；模型身份与冻结一致，凭据存在；状态
  `M2=UNCONSUMED`、`F1=UNCONSUMED`、`M1=HISTORICAL_CONSUMED`，无任何历史 M2 证据。
- 预检：M2/F1 均 9/9 READY，`blocking=[]`，仅 `SOURCE_CHANGED` 告警；manifest 列出
  frozen `d8eeae1` → `de9a869` 的 44 个变更文件。
- 授权：`authorize-M2-de9a869.json`（operator `mofengyan`，12/150/2，45 s，两项显式同意，
  frozen 摘要 `31741a2d…`，完整性校验通过，无凭据）。
- 唯一一次 `run --cases M2` 在 `claim` 之前被冻结门禁拒绝：
  `FROZEN_ARTIFACT_DRIFT:CASES_CHANGED`。根因：`current_view()` 用被 `--cases` 过滤的
  `cases()` 参与冻结比对；完整视图摘要 `f2ba78ab…` 与冻结一致，M2-only 视图为
  `74984a42…`，于是把未选择的 F1 误报为变更。预检（无 `--cases`）与既有 run 级测试
  （monkeypatch `guard`）均未覆盖该路径。
- 结果：M2 未执行、未消费；零模型调用、零 token、零业务 HTTP；无 `positions/M2`、
  无 attempt ID、无残留资源或未知写入；F1 未触碰；`WRITE_AUTHORITY=NOT_GRANTED`。
- 按“冻结产物漂移”停止条件立即停止，未重试、未改代码、未改冻结数据。
- 下一步（新代码轮）：门禁比对改用完整计划的 case 集合，补一条真实 `guard` +
  `--cases M2` 集成测试；新 HEAD 重新预检并由操作者重新确认一次 M2 授权。
- 报告：`docs/rw-acceptance-m2-execution-20261110.md`。

## 2026-11-10 真实验收入口最终加固（第 6 轮）

- 三个根因：① `main()` 用进程内复制的 `APPROVAL=GRANTED` 调 `authority.startable()`，
  默认 `NOT_GRANTED` 从不独立阻止 `run`，也没有绑定 case/HEAD/冻结摘要的授权记录；
  ② M2/F1 共用靶场却只有各自消费令牌，无跨进程互斥；③ `status()` 只要看到
  `completed.json` 就返回 `COMPLETED`，不校验 JSON、字段、证据存在性与摘要。
- 授权门禁：新增 `scripts/rw_lifecycle/run_authorization.py` 与
  `acceptance.py authorize` 子命令；记录绑定 case、执行 HEAD、`freeze.json` 摘要、
  12 请求/2 模型调用/150 秒/45 秒超时，以及真实模型调用与 loopback 写入两项显式同意；
  记录独占写入、不可覆盖、不可跨 case 复用、不含凭据；`run()` 在锁/fixture/claim 之前
  `verify()`，仅验证成功后才构造内部 GRANTED 视图并调用 `startable()`；删除 `main()` 中
  对所有模式生效的 `startable(APPROVED)`。旧 120 秒预算在授权时即被拒绝。
- 全局互斥：新增 `scripts/rw_lifecycle/run_lock.py`，在 `<run>/execution.lock` 上用
  `msvcrt.locking`/`fcntl.flock` 非阻塞锁，fixture 启动前获取并覆盖整个生命周期；预检共用
  同一把锁；第二个进程立即 `EXECUTION_LOCKED` 且不创建消费目录；进程崩溃由操作系统释放锁，
  不删除锁文件“恢复”，已消费位置仍不可重放。
- 证据一致性：`complete()` 以 `newline="\n"` 写出证据字节并记录 SHA-256（及字节数、
  派生 requests/model_calls/unknown）；`status()` 校验 JSON/schema/case/verdict/证据引用、
  证据存在与解析、摘要、字段一致性；损坏、缺失、截断、摘要不符或旧格式无摘要 → 
  `INTERRUPTED_OR_UNKNOWN`，绝不 PASS，且位置仍不可重跑。
- 测试：`tests/test_rw_acceptance_authorization.py` 15 passed（含真实子进程竞争锁、
  持有锁时拒绝且零消费、崩溃不重放、环境变量不能授权、记录无凭据）； 
  `tests/test_rw_acceptance_consumption.py` 30 passed（新增 7 项完整性）；
  `test_rw_acceptance_preflight.py` 10 passed；`examples/regressions` 10 passed；
  `ruff check .` 通过。
- 全量离线：`check_full.py --jobs 4` = **2625 collected / 2610 passed / 0 failed /
  15 skipped**（805 s，源码未变、用例 ID 全覆盖）。
- 边界：未调用模型、未消费 M2/F1、未创建真实 `positions/`、`authorizations/` 或锁文件，
  未改冻结/rubric/预算，`WRITE_AUTHORITY` 仍为 `NOT_GRANTED`。
- 报告：`docs/rw-acceptance-final-hardening-20261110.md`。

## 2026-11-09 M2/F1 真实模型验收预检与冻结一致性（第 4 轮）

- 边界：本轮只做**预检**。未调用付费模型、未执行冻结的 M2/F1 位置、未发送业务请求、
  未重新冻结、未修改冻结题目/rubric/预算；只读归档证据并新增审计文件。
- 冻结一致性闸门：`scripts/rw_lifecycle/execution_gate.py` 对冻结记录与“即将运行的代码视图”
  逐项比较，输出封闭原因码（题目/计划文件/rubric/授权声明/契约/评分器/预算/模型身份/目标/
  初始态/位置列表）；字段缺失也算漂移，删检查不能绕过。`acceptance.freeze()` 现在拒绝覆盖
  已有 `freeze.json`（`FREEZE_RECORD_EXISTS_NO_OVERWRITE`）。
- 执行清单：每次预检/运行生成独占、不覆盖的 `execution-manifest-<head7>[-n].json`，记录冻结
  HEAD、执行 HEAD、两侧源码摘要、逐文件差异、六项产物摘要、模型身份、目标与初始态、
  验收条件。运行模式额外要求工作区干净（`EXECUTION_REQUIRES_CLEAN_TREE`）且代码升级被显式
  命名（`CODE_DRIFT_UNRECORDED`）；只有源代码可升级，其他冻结产物漂移一律
  `FROZEN_ARTIFACT_DRIFT` 停止。
- 新 `preflight` 模式：只启动本地夹具并重置一次，生成 `preflight-<head7>.json`（独占），
  按 9 项清单给出 M2/F1 的 READY/BLOCKED/NEEDS_REVIEW；本次 M2/F1 均 9/9 READY，
  阻塞缺陷 0。冻结对照全部一致：cases `f2ba78ab…`、plan `4c1d775c…`、rubric `670d8ee4…`、
  authority `3eb8ebc3…`、contract `00960ecf…`/`1a3cacfd…`、scorer `d7d7d2d7…`、
  初始态 `10718ffa…`、预算 12/150/2、consumed 仍为 `["M1"]`。
- Focus/Design 离线复核（归档真实回复 + 现有冻结题目）：发现历史失败的真实形态是
  “同一操作跨子句被当成一个集合”——v3 T1V3 归档重放为 9 子句 / 18 条顺序边 / 7 节点环，
  T2V3 为 10 子句 / 5 边 / 3 节点环，且两次都未填实例索引。旧代码要到构造期才以依赖环或歧义
  拒绝，可能在消耗 Design 调用之后。
- 最小修复：Focus prompt 增加“跨子句实例排序、未排序实例不得互相排序、数组位置不决定身份”
  段落；`RequestOrder` 四个实例槽补描述；新增 `order_ambiguity()`，在 Focus 校验阶段把
  “集合顺序自相矛盾”诊断为 `FOCUS_REQUIREMENT_ORDER_INSTANCE_MISSING`（带子句与两侧实例），
  真实且已指明实例的矛盾仍在构造期报 `CONSTRUCTION_DEPENDENCY_CYCLE`。Design 侧沿用
  `INSTANCE_BINDING_PROMPT`（仅重复操作时追加）、`strip_instance_bindings`（历史 wire 不变）、
  以及 `_refuse_bodyless_sources`（204/304 不作参数来源）。
- 测试：`tests/test_rw_acceptance_preflight.py`（10，含禁覆盖、代码升级清单、脏树拒绝、
  清单不覆盖、清单项判定）、`tests/test_focus_order_ambiguity.py`（3，含归档 T1V3 重放）、
  `tests/test_product_instance_prompt.py`（4）、`tests/test_executor_bodyless_source.py`（2）、
  `tests/test_instance_delivery_e2e.py`（19）；直接受影响套件合计 105 passed；
  `test_rw_lifecycle_*` 22 passed、`test_mixed_planning_round3` 21 passed；`ruff check .` 通过。
- 机制自身误报的修复：`order_ambiguity` 首版拓扑集合只含“有出边的节点”，导致 3 个合法混合
  规划场景被误判为环（全量第一次运行 3 failed）；改为包含全部 `(clause, index)` 实例后
  `test_mixed_planning_round3` 21/21，历史 T1V3 仍正确判为缺实例。
- 全量离线：`python scripts/check_full.py --jobs 4` = **2580 collected / 2565 passed / 0 failed /
  15 skipped**（906 s，`source_unchanged=true`、`exact_test_id_coverage=true`）。
- 证据：[execution-manifest-8a924e4.json](evidence/rw-acceptance-v4b-preflight-20261109/execution-manifest-8a924e4.json)
  （frozen `d8eeae1` → 代码提交 `8a924e4`，33 个文件：15 新增 / 18 修改，工作区干净）、
  [preflight-8a924e4.json](evidence/rw-acceptance-v4b-preflight-20261109/preflight-8a924e4.json)
  （M2/F1 均 9/9 READY，`blocking=[]`，仅 `SOURCE_CHANGED` 告警）。
- 交付：[rw-acceptance-m2-f1-preflight-20261109.md](rw-acceptance-m2-f1-preflight-20261109.md)；
  重放证据 [replay.json](evidence/rw-instance-replay-20261109/replay.json)。
- 预算上限（未使用）：每 case ≤2 次模型调用 / ≤12 请求 / ≤150 秒；合计 ≤4 / ≤24 / ≤300 秒；
  单次输入 20000、输出 4096 tokens（历史单次实测 11750–13570）。
- 下一步（需新的显式付费授权）：干净 HEAD 上复跑 preflight → 单 case `run --cases M2` →
  人工确认证据 → 再决定 F1；失败即停，不重放、不 re-freeze、不改 prompt 重试。
- 未执行：真实模型调用、M2/F1 位置执行、业务写请求、re-freeze、生产访问。

## 2026-11-10：规划引擎重构（规范化 IR + 确定性编译器）

- 诊断归档 M2：8 个 required 子句中只有 4 个真实请求（create/get/delete/get），1 个取 id，
  3 个状态断言；旧 schema 把非请求子句逼成 action，Design 无实例身份，构造器 `node_for`
  用整个操作池扩大未绑定节点，最终以 `CONSTRUCTION_DEPENDENCY_CYCLE`
  （`plan.steps.1/2`）暴露。原始 Design 回复未归档，重放采用显式 4 步未绑定重建。
- 新增 `src/agenttest/planning_ir.py`、`src/agenttest/planning_compiler.py`：
  `ActionInstance` / `Constraint` / `ResourceHandle` / `DependencyEdge` / `Ambiguity`；
  程序分配 `ai_N` 实例、解析动态参数、保留全部边原因（DATA_DEPENDENCY/TEXT_ORDER/
  LIFECYCLE_CLEANUP/RESOURCE_EXISTS/RESOURCE_ABSENT/POLICY_PREREQUISITE/
  AUTHENTICATION/SEQUENCE_MARKER）、稳定拓扑排序、输出既有 DSL。
- 生产入口窄启用：仅当规范化去除过非请求子句、无歧义、无待确认问题、组覆盖全部实例时
  使用编译器；负向用例、部分分组、普通单请求输入保持旧路径。wire 不新增字段，执行步骤 id
  仍用 Design id，IR 只做内部身份与统计。
- 生命周期修正：M2 正确顺序 `CREATE → GET(200) → DELETE(204) → GET(404)`；回读引用
  CREATE 的 id 但排在 DELETE 后，DELETE 不等待回读；显式 `EXISTS`/`DELETED`/
  `VERIFY_ABSENT` 阶段。
- 用量修复：`failure_report` 汇总 `design_records[*].model_call`，已知 2 次/22574 保留，
  缺失为 `UNKNOWN` 而非 0；归档 M2 报告不改写。
- 离线验证：`scripts/rw_lifecycle/planning_replay.py` 复现历史环并得到 4 实例 DAG；
  产品入口 E2E（Focus→Design→IR→DSL→Executor，MockTransport）4 请求 PASS。
- 测试：`tests/test_planning_ir.py` 14 passed（含两层 E2E）；相关产品/规划套件 173+ passed；
  全量离线 `check_full.py --jobs 4` = **2652 collected / 2637 passed / 0 failed / 15 skipped**
  （1184.7s，`exact_test_id_coverage=true`）；`ruff check .` 通过。
- 未执行：真实模型调用、M2/F1 位置执行、业务写请求、re-freeze、生产访问。下一步为独立的
  新位置真实模型验收（需显式授权），不以“凑 PASS”为目标。

## 2026-11-10 L2 独立自然语言测试 Agent（真实开发运行）

- 目标：不把“帮我测一下条目管理功能，看看增删改查有没有问题。”翻译成写死的四步，而是
  由 Focus/Design 独立选范围、建实例、执行、断言和清理。真实运行 7 次（另有 1 次
  0-call 预检），累计 **12 次模型调用 / 134,590 tokens / 12 个业务 HTTP**；没有自动
  重放、没有生产/外部业务写入。
- 最终 `l2-attempt-8`：`FINISHED`，实际引擎 `NORMALIZED_IR_COMPILER_V1`，6 个实例 /
  0 歧义 / 7 条依赖边 / 6 个实例映射；2 个场景启动并完成，1 个 PASS，1 个
  `ASSERTION_FAILED`（`GET /availability` 实际 503，policy 预期 200）；CRUD flow 5/5
  PASS；删除清理 `PASS`，靶场 `record_count=0`。
- 七个通用修复：不同操作同句产生独立实例；已请求范围复述不重复建实例；Design 唯一操作
  反推隐藏索引；默认 0 索引按唯一操作纠正；Focus 不把普通测试设计推回用户；无具体值
  时输入为空；开发入口只允许显式降低任务时钟。
- 覆盖缺口（真实结果，不粉饰）：边界/批准负向 0 个；删除后 404/410 未执行；Agent 把
  `/availability` 纳入 CRUD 范围，属于范围噪声；7 次中仅 1 次规范化 IR 成功，稳定性
  不足；L1 未重新消耗真实位置，L3 未真实运行。
- 验证：目标回归 **68 passed**；`ruff check .` 通过；全量离线
  **2660 collected / 2645 passed / 0 failed / 0 errors / 15 skipped**（985.64s，
  `source_unchanged=true`、`exact_test_id_coverage=true`、`successful=true`）。
- 证据：[L2 开发记录](l2-independent-agent-20261110.md)；本地
  `runs/dev-agent-20261110/l2-attempt-8/run.json`、`evidence/model-outputs.jsonl`
  及逐案 report（`runs/` 不入库）。下一步需新的显式预算：L3 上线前场景、L1 对照、
  delete→GET 负向 policy 和 operation relevance；不自动扩大本轮 12 次调用。

## 2026-11-10 自主 API 测试同事 L1–L3 真实模型验证

- 起点 `912834e`；真实 `ecnu-max` 调用无聚合额度上限，只保留单任务 8 次/24 请求/300 秒
  的循环与安全边界。17 个真实运行合计 **27 次模型调用 / 314,764 tokens / 15 次业务
  HTTP**，全部用量已知，无 UNKNOWN、无自动重放、无生产/外部业务写入。
- 三个核心自然语言任务首次尝试均为 0/1：完整 CRUD（7 轮修复后第 8 次 PASS）、
  功能范围选择（2 轮后 PASS）、删除后 404（2 轮后 PASS）。三个补充任务（数量 0→422、
  数量 3→成功并删除、availability 503 故障发现）首次即可用，其中故障发现正确返回
  `ASSERTION_FAILED`；按六个独立任务计，首次可用 3/6，迭代后完成 6/6，业务断言真正
  PASS 5/6。不能把 L1 的 1/1 当成首次成功率。
- 修复的通用根因：变更/读回动词缺失；“确认删除成功/确认字段”被误当成新请求；
  裸“返回 404”状态未识别；同子句 read+delete 的重复 0 下标；确认子句消失后悬空顺序边；
  Design 自行添加无实例的删除后 GET 或复用 source 下标；确认句误吞“检查健康”类请求。
- 结果的真实证据：`l1-a8` 5 个实例/5 次业务请求/CLEANED；`l2-b3` 仅 create+read，
  未调用 availability；`l3-c3` POST→GET→DELETE→GET 404/CLEANED；`l3-c4` 422；
  `l3-c5` 201+204/CLEANED；`l3-c6` 503 断言失败，报告给出 expected/actual、
  只读复核证据及“原因未证实”的保守结论。
- 定向 102 passed；`ruff check src tests scripts` 通过；干净工作区 `2d8fac9` 全量离线
  2656 passed / 15 skipped / 0 failed（2344.19 秒）。剩余缺口与证据见
  [自主测试同事开发记录](autonomous-testing-agent-l1-l3-20261110.md)。
- 保留冻结：历史 M2/F1 未重跑、未改写。仍未解决：批准负向 422 在规范化 IR 中降级
  LEGACY；首次成功率低；真实业务环境、认证与多租户未验证。下一步是负向 IR 实例化，
  再用未调参的短自然语言集只测首次成功率，不追分数重跑已消费位置。

## 2026-11-11 P1 Deep Agents Harness 集成与 Tool Calling 验证

- 基线 `1a8c1b9`。五个阶段全部执行，交付说明见
  [Deep Agents Harness P1 评估](deepagents-harness-p1-evaluation.md)；结论 **ADAPT**
  （可选循环层，非产品默认）。
- 阶段一：`ecnu-max` 经 `EcnuxChatModel` 的原生 Tool Calling 9/9 通过，调用来自
  `AIMessage.tool_calls` 而非 JSON 文本；网关四处非标准行为（空 `tool_calls` 键 500、
  `tool_choice` 必须对象、`"any"` 不支持、重名工具 500）都在适配层显式处理。
- 阶段二：`.venv-deepagents`（deepagents 0.7.35 / langchain 1.4.10 / langchain-core
  1.7.7 / langgraph 1.2.20）隔离运行，生产 `.venv` 未升级。8 个逻辑工具全部落在既有
  确定性组件上；9 个默认工具与 general-purpose subagent 实测禁用，`FilesystemMiddleware`
  与 `SubAgentMiddleware` 为构造期硬依赖、不可剔除。
- 安全发现（本轮修正）：profile 键来自 `ls_provider[:model_name]`，基线实现用**类名**
  推导 provider，因此任何包装子类都会静默失去收窄。适配器改为显式 `_get_ls_params()` +
  `model_name`，注册并双键回读 `provider` 与 `provider:model`；收窄以对抗探针
  `verify_enforcement` 证明（模型视图恰为 `["probe_marker"]`、边界拒绝、文件未创建）。
- 阶段三：删除-404 前置条件改为双向相位规则（`absence` 需同身份删除、`existence`
  不得被本计划删除），预检拒绝 `DESIGN_ABSENCE_PRECONDITION_MISSING`；运行时只降级不升级。
  真实 HTTP 回归：S1 缺失/镜像均拒跑 0 请求、S3 删除后 404 → PASS、S4 删除谎报 204 →
  仍 `ASSERTION_FAILED`（真缺陷未被掩盖）。S2（删除 503）由 Executor 的非 PASS 即停
  兜住，后续回读不会执行，因此不存在 404 误报；降级分支保留为防御并有 12 项单元测试。
- 阶段四 A/B（4 个自然语言目标）：B 终止性更好（3/4 给出带证据的最终答复，G3 触顶但
  已执行 4 个计划），且会把预检拒绝当反馈重新设计（G1 拒绝后改设计拿到 PASS）；A 更省
  （2–3 请求 / 约 2 万 token vs B 2–8 请求 / 2.2–9.3 万 token）且覆盖更稳。两边都未解决：
  A 的严格 `complete` 4/4 全为 false。工具选择实测：严格首工具 3/8，运行内用到正确工具
  7/8（唯一真失败缺 `design_id` 参数说明）。
- 检查：定向 144 passed；`ruff check src/ tests/ experiments/ scripts/` 通过；全量离线
  **2704 passed / 15 skipped / 0 failed**（2411.55s）。**GitHub Actions 未运行**——本轮不 push，
  无法触发远端工作流。
- 环境交互（已修）：`checkout_identity()` 会哈希 `git ls-files --cached --others
  --exclude-standard` 的全部文件，未 ignore 的本地目录会拖垮评估冻结；`.venv-deepagents/`
  与 `.eduwork/` 曾使 `test_cancel_preserves_reservation_and_report_without_sealing_success`
  超时失败（同样的失败在基线上复现，确认与源码无关），加入 `.gitignore` 后该测试 10.30s 通过。
- 未解决/风险：lab 三项目均无原生缺失断言，S1–S5 依赖实验脚本注入的批准策略，真实
  “路径资源必须消失”需要新的 `AbsenceApproval` 模式；B 的 G1 覆盖偏浅（只测
  availability）；profile 键依赖适配器实现，必须每次运行验证；A 的严格完成率需单独立项。

## 2026-11-12 P2 Deep Agents 成为产品唯一自主运行时（第 9 轮）

- 目标：把 P1 的 ADAPT 结论推进一步——Deep Agents 从"可选实验层"变成产品唯一的自主 Agent
  运行时，旧 `RoundSupervisor` 只作回归/降级；完成判据必须确定性、可审计、按任务类型区分。
- 实现：
  - 新增 `src/agenttest/product_agent.py`：8 个产品工具（契约/批准策略/范围/覆盖/分组/候选/
    报告/调查）、`AgentSession` 事实投影与预算门、`verify_catalogue`（缺失/多余=0，执行器里的
    默认被拒工具报 `executor_only`）、`verify_enforcement`（真实诱捕 `write_file`）、
    `ModelCallLimit`/`ToolCallLimit` 中间件、字节上限 6 KB 的工具结果、结构化错误码。
  - 新增 `src/agenttest/task_completion.py`（`agenttest.task-completion.v1`）：功能/回归/
    上线前/调查四类判据，`complete` 与 `checks_passed` 分离，`flags` 区分终止、证据、覆盖、
    完成、异常、待办；中文主体用 n-gram 匹配已批准摘要。
  - `product_tasks.py`：`loop_engine` 派发（AUTO→DEEP_AGENTS），`run_deep_agent` 统一入口，
    focus 被拒时降级 `all_ready` 并记录；规范化 IR 的歧义拆成"阻塞"与"设计可解决"两类；
    `approved_scope` 纳入由本轮生产者产生的 404/410 缺失断言；`product_design` 增加
    `required_absence_checks`（仅在有缺失策略时出现，冻结请求字节数不变）。
  - `run_development_agent.py`：`--loop-engine/--agent-max-*`、`--absence-approval`（用既有
    批准结构注入 404 策略）、`--delete-noop/--delete-fault-status` 透传实验室故障。
  - 依赖：`pyproject.toml` 新增 `deepagents` extra 与 `requirements-deepagents.lock`
    （0.7.35 / langchain 1.4.10 / langgraph 1.2.20，`--no-deps` + 显式锁定，理由见 lock 头部）。
- 真实 ecnu-max（隔离实验室、独立 run 目录 `.eduwork/runs/p2/`）：
  - 测包裹管理 `functional-04`：14 次调用 / 103,802 token / 6 请求，5 个用例，readAvailability
    实测 503 → `ASSERTION_FAILED`（不判业务缺陷），严格完成 false（7 项义务测 4 项）。
  - 删除回归 `regression-06`：15 / 116,937 / 2，create→delete PASS；缺失断言候选尝试 3 次均在
    设计层 `MODEL_INVALID_RESPONSE`，严格完成 false。
  - 上线前 `prerelease-01`：14 / 102,411 / 14，分组设计 `MODEL_TOKEN_BUDGET`，监督轮产出
    10 个只建不删的重复形状用例，`ALL_GROUPS_DECIDED` 未满足；终止 `MODEL_ERROR`。
  - 偶发报错 `investigation-02`：13 / 99,327 / 0 请求，`PLANNING_INSTANCE_COVERAGE` /
    `PLANNING_INSTANCE_UNBOUND` 拒绝，如实报"没有证据"。
  - 严格完成 0/4；13 次真实运行 0 未授权、0 写重放、0 删除-404 假阳性。
- 缺失断言 S1–S5（真实 HTTP，`experiments/deepagents_p1/regression.py` 重跑，exit 0）：
  预检拒绝 ×2、S2 断言失败、S3 通过、**S4「删除返回 204 但记录仍在」→ 断言失败（违例被检出）**、
  S5 字面 id → NEEDS_REVIEW。
- 测试：新增 `tests/test_product_agent.py`（19）、`test_task_completion.py`（14）、
  `test_planning_ambiguities.py`（7）；产品面 454 passed；全量离线 2744 passed / 15 skipped /
  0 failed；`ruff` 全绿。基础安装（无 deepagents）可导入、AUTO→DETERMINISTIC、显式 DEEP_AGENTS
  失败关闭。GitHub Actions 未跑（未 push）。
- 未解决（阻塞严格完成）：多实例 flow 的 IR 覆盖校验过严；窄目标（只读缺失断言）设计连续
  `MODEL_INVALID_RESPONSE`；真实模型仍未写出"删除→读回 404"用例；上线前一轮存在重复形状用例；
  成本为 P1 A 的 3–5 倍、B 的 1.2–3 倍。详见 `docs/deepagents-product-runtime-p2.md` §8。
