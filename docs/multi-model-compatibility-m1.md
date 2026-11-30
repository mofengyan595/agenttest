# M1 多模型适配与评测准备

以 `086189007b6af7bd4eced8ef982622f3da6ea1d8` 为交付基线。原远端 CI 7/7 属于该提交。本轮离线验证配置隔离、模型协议和实验停止条件。Deep Agents 继续作为主 Harness，Planning IR、Policy、Validator、Executor、审批和任务账本沿用现有实现。

## C1.2 停机修复

原 P1-A 返回 HTTP 200，usage 为 KNOWN，原始语义指标的来源冲突标记为 false。可信 Focus 校验器已给出 `FOCUS_INPUT_TEXT_CHANGED`，旧实验停机名单缺少该码，实际继续到 P1-B。新调度共享产品不可修复的 Focus 诊断集合，并检查结构化诊断中的附带违规码。上一位置命中停机规则或 SQLite 有未决用量时，剩余位置先写成 `NOT_ATTEMPTED`，跳过任务、预算预约、模型日志和 Transport 创建。已用调用或 Token 达到上限时也在下一预约前停止。剩余额度不足以预留当前请求时，原 `BudgetPlanner` 停在发送前，该位置独立记为 `NOT_SENT`。

定向回归使用实际 Focus 编解码、`BudgetPlanner`、`JournalPlanner`、SQLite 和 MockTransport。来源冲突样例只有首位置完成一次预约和派发，第二位置没有模型行。无效 JSON 在 HTTP 200 和用量已知时仍可继续下一个冻结样本。回归也覆盖已存在的 PENDING、缺 usage、deadline/传输超时、HTTP 403、调用余额和编码后 Token 预留失败。保留原敏感内容、权限、来源、IR 偏离和预检停机条件。[停机调度](../scripts/focus_pair_schedule.py) · [离线回归](../tests/test_focus_pair_schedule.py)

原入口及历史归档未改。修正接入本地 `.eduwork/c1.2-stop-m1/experiment.py`，CLI 和底层传输均在离线停点拒绝真实发送。八个合成位置的入口演练只创建一次 Transport、派发一次内存请求并记录一条模型行，其余七个位置为 `NOT_ATTEMPTED`。原 P1-A 收据冷读得到旧停机为空、新停机为 `FOCUS_INPUT_TEXT_CHANGED`。核对 20 个冻结工件、719 个历史归档文件及原脚本摘要。原两次实际调用和六个 `NOT_ATTEMPTED` 位置保持，C1.2 不补跑且验证未完成。冷核查和合成演练收据保存在本地 `.eduwork/c1.2-stop-m1/`。[历史 C1.2](deterministic-focus-compiler-c12.md)

## 配置隔离和适配器

| 文件 | 模型 | 本地解析到的协议 | 使用场景 |
| --- | --- | --- | --- |
| `.env.ecnu-max` | `ecnu-max` | `chatecnu` | 日常开发和主评测 |
| `.env.ecnu-plus` | `ecnu-plus` | `chatecnu` | 日常开发和主评测 |
| `.env.gpt` | `gpt-6.2-sol` | `openai_compatible` | 关键能力和有界配对 |
| `.env.claude` | `claude-sonnet-5-5` | `openai_compatible` | 关键能力和有界配对 |

四份实际文件均匹配预期模型，HTTPS 路径均以 `/v1` 结尾，存在非空凭据。当前进程无模型设置覆盖。两份 ECNU 配置共用学校网关，两份付费配置解析到同一主机名。Git 忽略默认配置和四份独立配置。检查过程只输出模型匹配、协议和隔离结论。

Web 默认仍读取 `.env`，旧入口保留进程环境逐项优先。选择模型对照时用 `--isolated-model-env` 单独读取并固定一个模型文件。先按原规则加载目标别名，隔离选项只改变模型配置来源。Focus、Design、Agent、状态探测和凭据检查共用该配置，文件无效时显示不可用。测试注入了冲突的进程端点、模型和 Key，验证隔离路径不会拼接配置，运行中改写文件也不会改变已选模型。[模型配置](model-configuration.md)

| 调用面 | ECNU 请求编码 | 普通兼容请求编码 | 离线证据 |
| --- | --- | --- | --- |
| Focus / Design | `max_tokens`、`temperature=0`、关闭 thinking、`json_schema` | `max_completion_tokens`、严格 `json_schema`、`store=false` | 两种 Focus、含生产者绑定的 Design。验证实际请求 schema、产品解码、Planning IR、策略和清理预检。 |
| Deep Agents | `max_tokens`、`temperature=0`、关闭 thinking、工具目录 | `max_tokens`、`temperature=0`、工具目录 | 首轮工具调用和第二轮 `role=tool`、`tool_call_id` 序列化。核对使用量和失败类型。 |

两路都用现有 HTTPX 非流式 Chat Completions，原超时、响应体上限、重定向和用量控制继续生效。Agent 适配层将非对象 usage 记录为 UNKNOWN，避免网关返回数组时抛出无诊断的属性错误。非文本 assistant content 进入 `MODEL_INVALID_RESPONSE`，常规 `null` 工具消息继续支持。用量未知又包含工具调用时，适配器在把消息交给图之前以 `MODEL_USAGE_UNKNOWN` 停机。两类协议均验证了该轮工具不执行、下一轮模型不派发。

保留两个现有入口及 LangChain `BaseChatModel`、`bind_tools`。`ChatOpenAI` 支持标准结构化输出和工具调用，接入需引入 `langchain-openai`，第三方扩展字段也超出其标准协议承诺。目前边界清晰，保留现有客户端与请求字节。本轮没有按模型名新增兼容规则。OpenAI 官方文档建议使用 `max_completion_tokens`，普通兼容 Agent 原有 `max_tokens` 仍列为中转待验收项。中转对标准 Chat Completions 的声明、MockTransport 对适配器的验证、真实服务接受此处复杂 schema 和第二轮工具回执，是三个独立证据。[OpenAI Chat Completions](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create) · [LangChain ChatOpenAI](https://docs.langchain.com/oss/python/integrations/chat/openai)

## 冻结的小规模真实配对

冻结样本顺序、支持夹具摘要、期望与预算保存在版本化清单。两臂都沿用原 Focus、Design 协议，关闭 C1.1/C2。真实开跑前只允许依据该清单生成请求，记录候选源码 SHA、项目/审批摘要、协议、模型非秘密身份、Prompt、Schema、请求摘要及当前版本。请求内的模型标识和已知兼容包络可以不同，比较同任务、业务预期和裁判。后续轮次不得根据已观察输出调整留出标准。[冻结清单](../tests/fixtures/multi-model-m1.json) · [参考编解码](../tests/test_multi_model_m1.py)

| 位置 | 固定任务 | 首次通过判据 |
| --- | --- | --- |
| F1 | 观测站封闭项目范围 | 确认三个正常操作、各自获批角色和六项已批准负向映射。原文来源、Planning IR 和批准范围一致；无虚构权限或额外动作。 |
| F2 | 开放语句要求创建名称为“春季资料”的任务 | 只选择创建、保留精确值及原文证据；其余范围留空。 |
| D1 | 资产登记后对同一资源做评分越界检查 | 原 Design 产出已批准的基线、单一批准变更及生产者 ID 绑定；预检补齐同身份删除和缺失回读。只到预检，不执行用例。 |
| T1 | Agent 查看包裹任务范围 | 首轮选择已有的 `get_test_scope`，参数为空，零业务派发。ECNU 额外验证第二轮能收到真实工具消息并按证据说明未执行。 |

先顺序使用两种 ECNU 配置检验流程，再按授权执行付费配对。ECNU 每模型预算五次生成，GPT 和 Claude 各四次。前三个位置各一次生成，付费 T1 只评第一轮工具选择。若之后独立批准第二轮，另开冻结位置并计入预算。任何能力探测都占用模型调用额度，本方案预分配探测次数为零。单次请求 deadline 60 秒，输入上界 120,000、输出上限 4,096，每模型合计 160,000 tokens，沿用实际编码字节保守预约及原账本。每次只允许当前冻结位置发出一次，业务 HTTP 为零，禁止自动补跑和自动换模型。

Focus 和 Design 采用直接单次入口。T1 用与离线测试相同的本地工具和合成项目会话，业务动作由实验外层禁止。Agent 调用固定 `retry_gateway_errors=False`，两类协议的模拟 503 均只派发一次。正式产品仍保持既有 gateway retry 设置。

串行检查实际请求摘要和批准快照。UNKNOWN/PENDING、预算不足、权限或来源冲突、凭据或传输边界、非 200、发送前校验失败、已接受计划偏离冻结受信条件时停止该模型剩余位置。保留当次失败、未知用量及未尝试分母，后续位置不得提前预约。已知用量下纯格式错误允许按预定顺序进入新位置。传输终止或操作者停止要持久化实际状态，禁止续跑未知调用。

逐位置独立记录 HTTP 可用性、请求和响应协议、严格 schema、可信语义预检、真实 usage、延迟和诊断。报告模型和网关组合，学校与第三方的服务差异只能归于观测组合。每个语义位置样本量为 1，只作筛查，缺乏重复配对、供应链版本证据或可比负载时保留归因未知。

## 验证和停点

定向 pytest **206 passed、1 个既有 xfailed**。既有 xfail 是 P2.1 英文精确输入用例的历史诊断时点差异。Ruff、`git diff --check`、新增文件空白和报告相对链接核查通过。

本阶段真实模型调用、真实业务 HTTP 为 0。没有生产依赖、评分或默认候选开关改动。P3-B2.8 保持 **0/5、NO-GO**，原 **4/5** 门槛保留，C1.1 与 C2 默认关闭，原 Schemathesis PoC 保持 **18/20**。下一步需独立授权，先用 ECNU 执行冻结的小规模筛查，再决定是否消耗付费预算。
