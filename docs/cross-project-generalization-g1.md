# G1 跨项目泛化开发评测

2026-12-03。W1 已交付。G1 通过标准产品入口接入本机 Vikunja v2.8.0。首轮实际评测 **7/7 位置已尝试**。五个可执行控制均通过计划 Rubric 和实际断言，严格产品完成 **0/5**。歧义位置主动澄清并零派发。故障配对有实测断言失败和只读调查，正式配对判为 `INCONCLUSIVE_CONTROL`。结果归入开发集，独立人工审核人数 **0**。

## W1 交付

- 提交 `4d27d2a2fffa7860314c1216cb2bd57ca9ac2612` 交付 Web 审批、证据绑定恢复和报告所有权。核对浏览器用例与服务端的审批版本、CSRF、跨会话拒绝及未知写入防重放。提交 `0cf1ae6869fd0073a3f0a4e8b7fa4ca8bb43788b` 修复 Linux 浏览器作业的仓库夹具加载。远端 `master` 为后者，Python 5/5、Web 2/2 通过。[W1 报告](web-approval-recovery-w1.md) · [Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47028173042) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47028172935)
- Linux Web 日志确认两个所有权用例、文件及目录符号链接用例全部通过，独立 W1 浏览器用例通过。Windows Web 保留原矩阵流程。Windows 的 Python 符号链接用例仅在系统返回缺少创建权限时跳过。首次 Linux Web 作业中两个符号链接用例已通过，所有权用例因安装版缺仓库夹具失败，后续改用可编辑安装。[首次作业](https://github.com/mofengyan595/agenttest/actions/runs/47027029873/job/143982354004) · [最终 Linux 日志](https://github.com/mofengyan595/agenttest/actions/runs/47028172935/job/143986189230)

## 接入和冻结

- 选择公开任务管理项目 Vikunja。固定 v2.8.0，服务端许可证 AGPL-3.0-or-later。使用官方约 38.6 MB Windows amd64 包和独立 SQLite。启动时校验二进制，服务、故障代理、AgentTest 均绑定回环。没有修改上游代码或业务语义。[发行包](https://github.com/go-vikunja/vikunja/releases/tag/v2.8.0) · [许可证](https://github.com/go-vikunja/vikunja/blob/v2.8.0/LICENSE) · [API v2](https://vikunja.io/docs/api-v2/)
- 完整 OpenAPI 3.0.3 有 143 个路径、约 589 KB。原样导入触发 `OPENAPI_CONTRACT_NESTING_OR_EXPANSION_EXCEEDS_LIMIT`。筛出五个操作，显式保留实际服务前缀 `/api/v2`、路径参数、已用标量字段和约束，省略未用的可选查询参数和响应字段。根据隔离目标预查，将有关的 403、422、404 从 `default` 显式列出供操作者批准。范围契约约 22 KB，经原 `/api/project-intake` 接入，**5/5 READY**。接入预查中单次确认请求约 47 ms，包含导入及保存。人工整理总时长无计时记录。
- 人工配置项包括回环环境和可写许可、两种合成身份的凭据别名、私有项目 ID 来源、新任务的合法标题、精确状态及回应字段、三次从本轮创建 `$.id` 取值的同角色绑定，以及删除普通回读 404 的业务语义。共冻结九条批准策略，其中两条为负向策略。凭据值由隔离夹具注入别名。
- 本机预查分别观察到外部账号 403、空标题 422、创建 201 和删除后 404。Vikunja 将条目移入垃圾箱。删除后普通读取不可见是本轮批准的观测语义。预查另计。
- 11:48:06（北京时间）在首个任务提交前冻结原文、Rubric、故障臂、范围契约、策略、顺序和源码摘要。底座为 W1 最终提交，运行时含未提交 G1 评测适配。全批最多 12 次本机业务请求和 0 次真实模型调用，串行、零自动补跑，启动下一位置前复验摘要和用量门禁。首次冻结 `checkout_sha256=e34a4fa81e396dd57e61222e3d74858b97e00fcac04f97b6e5ab382eb4ec0269`，归档清单 SHA-256 为 `62c95ce99f236017bdea65d85f29c42a5e4cb657dd23ea0eaee04245cb32dff6`。

## 首轮结果

| 位置 | 实际请求与证据 | 严格完成及主要阻塞 |
| --- | --- | --- |
| C701 公开版本 | 匿名 GET 200，版本断言通过，选中义务 1/1 | `TASK_MISMATCH`。中文原文未命中英文摘要或操作 ID，完成侧推导为整个已授权范围，仍有其他请求义务未选中。 |
| C702 权限 | 外部账号读取私有项目，GET 403 符合策略 | `TASK_MISMATCH`。选中义务 1/2，未发所有者对照，完成侧同时要求了更宽的范围。 |
| C703 空标题 | 审批后 owner POST 422，代理实收空字符串，批准的负向策略命中 | `TASK_MISMATCH`。缺少针对本次请求的批准前后观测，产品保留 `CREATION_UNPROVEN`，另有范围义务未测。 |
| C704 同资源生命周期 | Web 提交、批准和恢复原任务。owner POST 201 → GET 200 → DELETE 204 → GET 404。同一新建 ID 贯穿后三步，7 个断言通过，选中义务 4/4 | `TASK_MISMATCH`。父路径创建与顶层资源删除不符合固定写回归的生命周期授权形状。产品保留 `CLEANUP_UNPROVEN`，完成侧还有额外范围要求。 |
| C705 正常对照 | owner GET 200，批准的项目标题断言通过 | `TASK_MISMATCH`。完成侧无法从原中文任务确定调查主体。 |
| C705 故障臂 | 相同原文、计划、身份与 HTTP 200，仅替换 `$.title`。原断言失败，`investigate_failure` 发送一次同资源只读核实 | `ASSERTION_FAILED`。正式配对执行 1/1、可比较 0/1、判 `INCONCLUSIVE_CONTROL`。 |
| C706 歧义 | 请操作者补充任务项目、标识与要验证的操作，零派发 | `NEEDS_REVIEW`。冻结为待澄清位置，单列，严格完成分母为五个可执行控制。 |

六个控制位置产生 8 次本机目标请求，故障臂 2 次。实际共 **10 次**，HTTP 账本 **10 条 `EVIDENCE_COMMITTED`**，每步尝试一次，范围契约的 **5/5 操作**至少触发一次。C703 和 C704 审批前均为零派发。C704 仅批准后仍为零，显式恢复后完成四步，未重复创建。浏览器报告保留“本次未全部完成”和清理风险。结束后独立只读检查靶场 SQLite，任务表仅有 C704 创建的一行，已记录删除时间。此补充观测留作环境核对，产品原清理与完成结论保持。六个运行到 Harness 的位置使用 Deep Agents，另一个在 Focus 阶段澄清。产品账本有 43 条已知的脚本化调用记录，供应商 HTTP 和外部业务 HTTP 均为 **0**。

## Eval v2 复用与通用缺口

评测适配复用 Eval v2 的 `Freeze`、Rubric、计划见证、`CaseResult`、汇总、故障配对、审核模板和归档校验。只增加了允许开发适配显式提供冻结操作、策略及 selector 的配对接缝。原默认机制、完整对照门槛与历史评分继续使用。正式 runner 的 `mini_nl_v1` 准入保持。归档 `evaluation_config` 中的旧 Workflow 时限和工具次数属于 Eval v2 兼容元数据。实际运行预算由产品预算及隔离代理执行。ProductTasks 的运行报告把产品完成另存于任务摘要，旧配对器需要 `RunReport.task_satisfied=True`。G1 控制臂该字段为空且任务本身未完成，故障检出按实际证据与正式配对分别记录。[Eval v2](agent-eval-v2.md) · [待独立审核登记单](g1-holdout-enrollment.md)

1. **接入。** 大型 OpenAPI 依赖人工裁剪。后续优先验证有来源和摘要的受控子集提取，以及项目批准的双语领域别名。保持契约尺寸与出站限制。
2. **完成判定。** 合法 Focus 选中范围与确定性完成主体存在分歧。先冻结同一中文目标覆盖英文及中文操作描述的正反例，再评估可追溯的批准术语和作用域见证。当前未改完成口径。
3. **写入证据。** 当前原路可以派发批准的跨接口绑定，但父路径创建加顶层删除无法登记为既有固定写回归生命周期。C703 也缺少批准的无副作用证据。后续用同资源、异资源、异身份、回读仍存在及未知回执的独立反例验证通用缺口，再决定授权模型是否需要改变。
4. **独立与真实验收。** 先由独立人员登记未见任务并锁定业务期望，再适配正式产品评测入口。真实模型能力尚未测试。用量先按 M3 的可信回执核销或逐调用显式授权例外处理；本轮没有处置历史 UNKNOWN。[用量准备](g1-holdout-enrollment.md#后续真实调用前的用量准备)

## 复现与证据

在具备项目锁定的 Deep Agents 扩展、本机浏览器及官方 Windows 可执行文件的环境，从仓库根目录运行。每次提供未使用的输出目录以保留首轮。脚本验证发行二进制 SHA-256 `37be525710b74c2b03f116828334f060c24a50b03a11a3455aa784f07ee7463f`。公开发行包 SHA-256 为 `a65637c960b5c88fc3be3fa26a1a96626285e32a0d6abdefb869c8e3c26096db`。

```powershell
npm.cmd --prefix web run build
$env:AGENTTEST_G1_BINARY = (Resolve-Path '<已解压的官方 Windows 可执行文件>').Path
$env:AGENTTEST_G1_OUTPUT = '.eduwork/g1-vikunja-2.8.0/reproduction-01'
$env:CONSOLE_BASE_URL = 'http://127.0.0.1:18065'
$env:PLAYWRIGHT_CHANNEL = 'msedge'
Push-Location web
npm.cmd run test:e2e -- e2e/g1-vikunja.spec.ts
Pop-Location
```

首轮归档、隔离 SQLite、两张浏览器截图只在本地 `.eduwork/g1-vikunja-2.8.0/first-development-run/` 下。独立进程冷读通过 Eval v2 `verify_archive`。浏览器定向 **1 passed**，Eval v2、用量核销及例外定向 **88 passed**，TypeScript、Ruff 和差异空白核查通过。[范围夹具](../scripts/g1_vikunja_fixture.py) · [评测适配](../scripts/serve_g1_eval.py) · [浏览器用例](../web/e2e/g1-vikunja.spec.ts)

G1 评测改动留工作区。P3-B2.8 保持 **0/5、NO-GO**，原 **4/5** 门槛保留。
