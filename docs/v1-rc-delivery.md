# AgentTest V1-RC 交付审查

2026-12-06 · 基线 `a5a91f1` · 面向已授权的隔离 API。

V1-RC 交付 OpenAPI 项目接入、Deep Agents 测试、Web 审批恢复、证据报告、缺陷调查和固定回归。主交付配置为 ChatECNU。对已测 GPT、Claude 中转配置保留实验性支持。[使用入口](../README.md) · [模型支持](model-configuration.md#v1-rc-支持范围)

## 生命周期主体与真实复验

E4 原任务要求「创建任务，读取这条任务，删除这条任务，再读取这条任务应返回 HTTP 404」。从 E4 已保存的项目配置核对，删除有批准术语，创建和读取没有。Focus 和执行已经取得原文逐句的流程证据。完成判定当时只接受逐句直接命中批准术语或接口名称，导致 `request_1`、`request_2`、`request_4` 被列为未解析，`APPROVED_SUBJECT_RESOLVED` 阻止整任务完成。[E4 原始结果](e4-multi-model-and-product-validation.md#vikunja-web-环境与生命周期修复)

现在，四句明确的创建、读取、删除和指定 `404/410` 的回读，可以由已批准的术语锚定同一条已批准生命周期。原文须前后一致，候选必须唯一，授权范围、身份、生产者、路径参数和选择器仍由已批准策略核对。正向读取与缺失回读继续各有义务和证据。独立设备与预约契约分别使用不同路径、角色、选择器以及 `404` 和 `410`，覆盖错资源指代、超范围子句、未授权读取、错误状态、假删除、未知删除及物理删除缺证据。

在新隔离 Vikunja 2.8.0 的临时 SQLite 和回环代理中，重用 E4 原文及只有删除术语的配置。ECNU `ecnu-max` 生成合法设计，已授权的验收脚本经 Web 批准并恢复原任务。批准和恢复前均零业务派发。`owner` 的四次请求返回 `201 → 200 → 204 → 404`，同一创建回执的资源 ID 贯穿后三步。四条批准义务全有执行证据，`complete=true`、`checks_passed=true`，用例 `PASS`，一项 `CREATED_AND_CLEANED`，无未决写入或重放。该回读证明同身份不可见，配置的删除语义为软删除。[审批截图](screenshots/v1-rc/vikunja-approval.png) · [完成报告截图](screenshots/v1-rc/vikunja-lifecycle-report.png)

真实任务 ID 为 `71a50ae4eb9a47fc873d1fdac58c621a`，报告 ID 为 `ea0851ab9106bea86a83114b0b6ad15d`。本机 `.eduwork/v1-rc-vikunja-live/` 保存配置清单、逐次传输、审批、目标观测和脱敏报告。冻结上限为 12 次生成、100,000 tokens、单次输出 8,192 和 900 秒，按峰时全部输出的保守上界估算 240 credits。实际生成 7 次，可信用量 25,075 输入、1,527 输出，共 26,602 tokens。模型传输累计 78.954 秒，已知用量估算 5.96802 credits，未核对账单金额。[ECNU 计费表](https://developer.ecnu.edu.cn/vitepress/llm/limit.html)

## E4 GPT 502 与付费 Design

原 502 的中转请求 ID、产品调用 ID、原任务 ID、请求摘要及响应摘要已在原账本与本地传输证据中对照。该请求在客户端收到 HTTP 502，响应携带 `invalid_function_parameters`，任务终态为 `NEEDS_REVIEW`，原记录为 `UNKNOWN`。用当前生成密钥只读访问供应商用量接口返回 401，浏览器也未取得账户明细。供应商上游的派发、终止和扣费没有按原 ID 核实，付费共享组继续停机。原账本及现有旁账保留。[E4 原 502 说明](e4-multi-model-and-product-validation.md#付费配置的真实停点) · [中转用量入口](https://codex.dakeai.cc/usage)

最后一次针对性 Design 选择已批准合法标题的 Vikunja 创建、回读、删除和缺失检查。标题是唯一待生成的业务输入，角色、操作、策略和资源绑定由现有 Planning IR 及校验器固定。取得原 502 的供应商终态及可接受的结算或例外证据后，可按每配置一次、同一输入槽和原严格结构化工具提案验证。V1-RC 中 GPT 和 Claude 均未派发该位置，结论为 `NOT_ATTEMPTED`。E4 的 GPT 拒绝、Claude Focus 和工具往返以及三次 Design 拒绝继续作为历史证据。

## 使用流程审查

| 流程 | 证据 |
| --- | --- |
| **安装与接入** | README 改用锁定约束和实际包含 Deep Agents 的安装命令。Windows 和 Linux 有各自的启动命令。G3 浏览器验证从全目录选择子契约；E4 复用 Vikunja 209 项原目录和版本断言。 |
| **测试助手与审批** | 本轮真实流程完成四步，并在真实 API 入口验证审批、原任务恢复与未决写入只读复核。审批停点提示改为查看审批状态和可用操作。 |
| **报告与缺陷调查** | 保留原文、覆盖、断言和清理证据。E4 用标题故障注入验证原断言及只读复查，外部角色 403 验证对照。报告中的原因仍以产品实际取得的证据为准。[E4 调查截图](screenshots/v1-rc/vikunja-investigation.png) |
| **资产与固定复跑** | E4 从真实版本通过报告保存资产并导出 pytest，禁用模型后复跑一次 GET，原版本断言通过。固定复跑的结果页只展示适用的回归结论，去掉自然语言整任务提示。[固定资产证据](e4-multi-model-and-product-validation.md#vikunja-web-环境与生命周期修复) |

生产路径审查覆盖 Web 启动、项目编译、模型适配、两种任务入口与固定资产。Web 包装脚本检查构建产物后调用统一服务。主自主运行时为 Deep Agents，确定性、旧 Supervisor 和导出资产入口仍有兼容调用和测试。`agent` 与 `deepagents` 是不同依赖配置，历史无网络精简安装有意省略 Deep Agents 的两个直连提供方包。本次保留这些入口和依赖边界，使用 CI 同款约束安装正常产品扩展。[安装入口](../scripts/serve_web_workspace.py) · [依赖声明](../pyproject.toml) · [Deep Agents 约束](../requirements-deepagents.lock)

## 验收与维护

- 本机 Python 审批、义务停止和生命周期定向 63 项通过。Web 单测 92 项通过，结果页最后一次定向 17 项通过，TypeScript 和生产构建通过。G3 大目录接入及 W1 审批恢复浏览器验收 2 项通过。离线 Demo 和 ECNU 正常入口均通过本机启动检查，首页、健康检查、会话后的项目接入均返回 200。
- Windows/Linux 的源码和产物检查由 Python 及 Web 工作流按提交记录，覆盖基础安装、Deep Agents 扩展、固定回归、Web 构建及浏览器测试。[Python CI](https://github.com/mofengyan595/agenttest/actions/workflows/ci.yml) · [Web CI](https://github.com/mofengyan595/agenttest/actions/workflows/web.yml)
- 技术栈为 Python 3.11、FastAPI、Pydantic、HTTPX、SQLite、Deep Agents、LangChain、LangGraph、React、TypeScript、Vite。测试采用 pytest、Ruff、Vitest 和 Playwright。MCP 为可选入口。
- 独立人工审核仍为 **0**。真实范围是已配置的目标、策略和已验证样本。E4 和更早冻结评分保持原记录。P3-B2.8 复杂自主发布仍为 **0/5、NO-GO**，原门槛 **4/5**。[历史发布门槛](deepagents-model-reliability-p3b28.md) · [人工审核流程](eval-v2-human-review.md)
- 后续维护优先处理能复现的安装、接入、报告和恢复问题。模型或依赖升级先执行无密钥回归和少量受控真实验证，再更新支持矩阵。将固定资产用于日常复测，继续保留原用量、失败、覆盖分母和清理证据。[开发检查](development-checks.md) · [路线图](ROADMAP.md)
