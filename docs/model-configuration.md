# 模型配置与调用边界

## V1-RC 支持范围

正常 Web 工作区使用 `.[deepagents]` 扩展运行自主测试。ChatECNU `ecnu-max` 已验证生命周期、审批恢复和缺陷调查，`ecnu-plus` 已验证真实只读流程。GPT `gpt-6.2-sol` 与 Claude `claude-sonnet-5-5` 的已测 Chat Completions 中转配置为**实验性**。已有往返与拒绝证据，两条配置的真实 Design 通过仍未验证。离线演示使用模拟规划器，固定回归直接执行原计划和断言。[安装](../README.md#快速开始) · [V1-RC 审查](v1-rc-delivery.md) · [E4 原结果](e4-multi-model-and-product-validation.md)

日常开发及研发批次按项目的长期授权、用量证据与任务预算执行。历史未决调用仅在能核对结束状态时按原 ID 单独核销或登记例外，原记录保留。网关共享门禁仍约束后续生成，切换模型名称不会解除阻塞。[项目授权](../AGENTS.md)

## M1 配置隔离与协议

原 `.env` 仍是网页默认配置。默认和 `--model-env` 路径按原规则逐项使用进程环境覆盖文件。进行多模型对照时，启动独立工作区并挑选一份本地模型文件。

| 本地模型文件 | 模型 | 协议 |
| --- | --- | --- |
| `.env.ecnu-max` | `ecnu-max` | ECNU |
| `.env.ecnu-plus` | `ecnu-plus` | ECNU |
| `.env.gpt` | `gpt-6.2-sol` | 普通 Chat Completions 兼容 |
| `.env.claude` | `claude-sonnet-5-5` | 普通 Chat Completions 兼容 |

```powershell
.\.venv\Scripts\python.exe scripts/serve_web_workspace.py --isolated-model-env .env.ecnu-max --data runs/m1-ecnu-max --port 18012
```

`--isolated-model-env` 固定服务启动时读到的模型、Base URL、Key 和可选协议设置。模型设置忽略进程覆盖，独立文件缺字段或无效时服务显示不可用。工作区的目标账号仍按既有规则读取默认 `.env` 和进程变量。切换模型须重新启动并选择另一文件。脚本内的隔离等价入口为 `ModelSettings.from_env_file(path, environ={})`。Git 忽略默认和分模型文件，请保留密钥于本地。协议按配置的 Base URL 识别，模型文件可使用 `OPENAI_API_KEY`、`OPENAI_BASE_URL`、`AGENTTEST_MODEL`、`AGENTTEST_MODEL_TIMEOUT` 和下节 E4 的两个选项。

实际发送取决于后续启动任务。ECNU 用于日常开发和主验收，任务预算、超时及 UNKNOWN 门禁均生效。表中的 GPT 和 Claude 网关为已测 Chat Completions 兼容配置，其行为证据按模型和调用阶段记录。[M1 证据与冻结方案](multi-model-compatibility-m1.md)

## M3 严格 Schema 与用量恢复

普通兼容协议的 Focus/Design 请求补全严格 Schema 中只允许空数组的 `items`，业务约束与本地解码规则保持一致。ECNU 仍使用原非严格包络。本地传输扣留正文前已观测的 HTTP 状态可留在脱敏遥测中。没有可信用量时维持 UNKNOWN，停止续轮及重试。标准兼容请求、结构化语义和两轮工具消息均有离线回归。修复后尚未向真实网关发出验证请求。[M3 证据](multi-model-compatibility-m3.md)

产品工作区内的未决 UNKNOWN/PENDING 在停机重启后继续生效。已终结任务的 UNKNOWN 由操作员按原调用 ID、任务 ID 和请求摘要附核验回执，或在明确授权下走单条例外。原 UNKNOWN 不改写，后续仍重新预留预算。更换配置、重建账本或估算用量均不可替代核销。M2 冻结实验使用独立归档，ECNU 和 Claude 的两条历史 UNKNOWN 仍未处理。[人工例外证据](rw-lifecycle-usage-exception-20261109.md) · [M3 恢复审查](multi-model-compatibility-m3.md#unknown-用量与恢复)

## E4 Chat Completions 兼容配置

独立模型文件还可设置 `AGENTTEST_STRUCTURED_OUTPUT=tool_auto`。只给已验证支持标准工具声明和 `tool_choice: auto` 的兼容中转启用。默认 `json_schema` 沿用原结构化包络，学校原生协议继续使用原配置。

该配置要求响应携带恰好一次同名函数提案，再由原结构化解码器和产品校验器验证。函数仅传递规划参数，产品中的原生工具派发和回执仍走原入口。现有 Focus 有界纠错只在用量已知时重发格式错误，并重新验证整份提案。[E4 报告](e4-multi-model-and-product-validation.md)

兼容中转拒绝自定义采样温度时，可在对应模型文件使用 `AGENTTEST_AGENT_TEMPERATURE=provider_default`，Agent 工具回合会省略 `temperature`，交给提供方默认值。常用设置仍为 `zero`。两个选项分别配置，结构化提案只读单个匹配函数的参数，同一消息中的额外正文不参与验证或执行。[E4 报告](e4-multi-model-and-product-validation.md)

## 当前网页产品入口（2026-10-28）

本节及下文 2A/4A/4B 记录历史命令与评测边界，结果保持原样。该阶段网页用
`scripts/serve_web_workspace.py`或`scripts/start_colleague_lab.py`启动时读取本机`.env`，
进程环境优先，不读取目标账号到模型设置。本轮本机配置现为同一服务上的`ecnu-max`；
`ecnu-plus`的超时、失败和未知用量全部保留。两模型开发任务不同，不能据此宣称受控性能提升。
服务或结构化输出不可用时明确失败，不自动切换模型或模拟。

网页范围理解每次90秒，设计每次120秒；每任务600秒、最多9次模型调用、500,000 Token，
HTTP及步骤上限以项目确认预算为准。输入字节预算只用于调用前保守检查，实际用量按服务
返回记录；未返回保持UNKNOWN/null。一般产品任务在未知用量后停止后续调用；本Goal的
操作员另行明确允许未知后继续，例外逐条链接授权，原调用不重试、不估算或改写用量。
模型可设计受支持的嵌套对象、数组和受控异常输入，仍由独立校验与原确定性执行器约束。

## 历史2A/4A/4B说明

模型仅生成不可信规划，不持有 Executor、CredentialVault、目标地址或测试授权。
本模块使用现有 HTTPX 0.28.1 REST 客户端，无 OpenAI SDK 或 LangChain-OpenAI 新依赖；LangGraph 继续固定 1.2.14。

## 本地设置

从 .env.example 复制 .env，在本机填写三个变量：OPENAI_API_KEY、OPENAI_BASE_URL、AGENTTEST_MODEL。
不得将值发到聊天、文档或 Git。仅 `--model-env .env` 显式读取；不自动加载。
环境文件支持 UTF-8/BOM、注释、可选 export 和成对引号；不支持变量展开或可执行语法。
只读取这三个变量，已有进程环境优先。目标登录账号不从此入口读取。

学校服务的公开 Base URL 为 `https://chat.ecnu.edu.cn/open/api/v1`，当前用户配置使用 ecnu-plus；代码不以它们作为默认值。以本机配置及学校模型列表实际结果为准。
学校端点会选择 chatecnu 协议：POST BaseURL/chat/completions，Bearer 认证，max_tokens、json_schema、thinking disabled。
第二轮固定 temperature=0（学校官方参数支持）；与首轮未显式指定温度的配置不同，不宣称严格受控的单因素实验。模型 ID 固定不等于学校后端权重版本可冻结。
其他显式配置的 HTTPS 兼容端点使用 max_completion_tokens、strict json_schema、store false；不支持时明确失败，不自动降级为自由文本或 JSON mode。

## 调用与预算

1. `python scripts/probe_model.py --model-env .env` 只请求 GET models，不产生模型生成 Token。认证失败、模型不存在时先核对配置及密钥来源，禁止反复试错。
2. `python -m agenttest agent-demo --real --model-env .env --user-task '...'` 每次最多一次生成，默认 30 秒、2048 输出 Token、12000 总 Token。可显式设置 --model-timeout、--max-output-tokens、--max-total-tokens；Pydantic 校验上限。
3. 2A 评测必须有已人工批准任务集及 --max-live-calls / --max-total-tokens 两个正预算。顺序调用，下一请求前预留输入上限和输出上限；用真实 usage 记账。usage 缺失停止后续调用，401/403/404 停止整组。
4. 2A 真实评测要求干净且已提交的 Git 工作区；开始前独占写入 `.freeze.json`，记录完整 commit/tree、Prompt/Schema/任务集摘要、非秘密模型配置和独立预算。每条任务前以及结束时检查漂移，变化则停止，不继续调用。
5. 2A 每条任务追加脱敏 `.journal.jsonl`；最终 JSON 和冻结文件均禁止覆盖。中断不自动恢复或重跑，用新的路径记录新轮次；先核对日志中的实际调用及未知用量。首次 `runs/evaluation/real.json` 保留，第二轮使用 `runs/evaluation/round2/real.json`。

输入 Token 采用 UTF-8 字节数加固定包络余量的保守上界；不把它当作精确 tokenizer 结果。学校 usage 自身是估计值，统计按其返回值记录。超时后可能无法得知服务端实际用量，必须标为未知，不能记成 0 或继续消耗后续预算。
关闭环境代理和 HTTP 重定向，保持 TLS 证书校验。只向操作员选择的模型服务发送公共规划上下文；被测 HTTP 目标仍受原有固定 IP、隔离写入和白名单限制。

## 输出与失败

严格 PlannerDraft 使用封闭对象、枚举、标量参数和显式引用，再转换为现有 Scenario，继续经过 Vault、OpenAPI、Policy Registry 和预算预检。
没有已批准路径时允许模型返回空草案，直接归为 NEEDS_REVIEW / MODEL_NO_APPROVED_PLAN；不会转成可执行空 Scenario，更不会 PASS。实际 DSL 仍要求至少一个步骤。
保留 FakeLLM；默认 pytest 主动阻断 DNS/网络，CI 四组无需 Key，不运行真实评测。
当前真实模型格式不支持 CSV、嵌套对象、轮询或多次调查；不通过临时放宽 DSL 或策略来假装支持。

报告仅保存模型名称、调用数、HTTP 状态、Token usage、耗时、字节数、哈希和审核后结构；不保存 API Key、端点配置、原始 prompt、响应文本或 reasoning_content。
新增固定安全诊断及请求摘要；字段路径遮蔽未知键。受控意图验证和限制见 [规划可靠性](planning-reliability.md)。
错误分为 MODEL_API_ERROR、MODEL_SERVICE_ERROR、MODEL_TIMEOUT、MODEL_CONNECTION_ERROR、MODEL_INVALID_RESPONSE、MODEL_OUTPUT_TRUNCATED、MODEL_TOKEN_BUDGET、MODEL_RESPONSE_LIMIT、MODEL_REFUSAL 等；后续执行沿用现有五类 Outcome。
保留模型输出摘要可以关联失败，但无法逐字回放历史非法输出。若需要原文审计，应另行设计人工批准的脱敏留存机制，不能直接开启 SDK debug 日志。

## 官方依据（2026-10-11 核对）

- [学校模型与 Base URL](https://developer.ecnu.edu.cn/vitepress/llm/model.html)
- [学校 Chat Completions](https://developer.ecnu.edu.cn/vitepress/llm/api/completions.html)
- [学校结构化输出](https://developer.ecnu.edu.cn/vitepress/llm/api/structuredoutput.html)
- [学校模型列表](https://developer.ecnu.edu.cn/vitepress/llm/api/models.html)
- [OpenAI strict 结构化输出](https://developers.openai.com/api/docs/guides/structured-outputs?api-mode=chat)
- [OpenAI Chat Completions 参数](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)
- [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)

## 阶段 4 的专用入口

- Java AI：`scripts/run_courseinsight_ai.py`。先 `--prepare` 生成课程名/教师/唯一代码 fixture 供操作员审阅，再只读预检；只有批准新增真实数据库记录后才 `--real --execute`。Java 独立提示词、原 3A 断言语义和确定性意图检查；最多 1 次学校调用，60 秒、2048 输出、22048 总 Token，零自动重试。操作员 claim 持久化后不恢复重放；模型不持有隔离授权。
- 独立缺陷评测：`scripts/evaluate_defects.py --baseline real --real --output <新目录>`，只在新建进程内 mini target 执行，无 Java 请求。冻结代码/Prompt/新任务/非秘密配置；每次调用前检查漂移，默认最多四次串行、总预算 90000，每次保留 22048。usage 不明或认证/模型配置错误停止后续调用。
- 新 B01–B04 是开发者构造的受控机制样本，未冒称逐条人工审核。只使用现有批准策略，不新增业务预期；旧 2A 人工审核任务及其流程独立保留。
- 结果目录独占创建，逐条安全事件追加；原模型输出仅在内存用于正常/故障对照，不持久化。不能用故障注入结果替代 Java 实测，也不能用固定异步计划证明模型会规划异步流程。
- 本轮已完成 4A 一次和 4B 四次，合计 7290 Token；原始统计见 [阶段 4 方法与结果](stage4-evaluation.md)。不需要再调用学校 API 来运行最终演示或 CI。
