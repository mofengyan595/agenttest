# AgentTest V1-RC 整改实施记录

## R0 · 基线冻结

实施以 D2《AgentTest V1-RC Consolidation：最终整改方案独立复核报告》最终批准的阶段顺序、追踪矩阵、关闭条件与交付门禁为准。此页记录 E 阶段实施和验收证据。原审计、历史报告与归档作为事实来源，保留原评分和结果。

- 基线为 `241a3a40c3d817a34741a1709de343af166f67c2`。本地 HEAD、`origin/master` 和 GitHub 当前 `master` 一致，工作区起始干净。GitHub 基线 Python 5/5、Web 2/2。本机历史项目环境收集 3,329 个用例，Ruff 通过；其 `pip check` 缺两个 Deep Agents 提供方包，完整安装另行验收。[Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47602238745) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47602238788)
- 基线保留 pytest 原始选择规则、跳过及严格预期失败。对照 GitHub 原日志，Linux Agent 全量 3,227 passed、101 skipped、1 xfailed，Deep Agents 定向 249 passed、1 skipped，固定回归 10 passed。P3-B2.8 原结果 0/5，正式门槛 4/5。E3 保留产品完成 4/5、冻结严格通过 2/5。E4 未知用量及未尝试位置保留。[P3-B2.8](deepagents-model-reliability-p3b28.md) · [E3](e3-completion-first-evaluation.md) · [V1-RC 与 E4](v1-rc-delivery.md)
- 主运行配置为 Python 3.11 的 Deep Agents + MCP。Linux 以完整适用测试验收，Windows 以安装和关键路径专项验收。Base 保留无密钥回归，Legacy Agent 保留独立兼容配置。ChatECNU 是主模型准入候选，GPT 和 Claude 中转保留实验性状态。操作范围限经授权的隔离 API。
- 已从原审计聊天核对《AgentTest V1-RC 独立项目审计报告》和《AgentTest V1-RC 第二轮独立交叉复核报告》的基线与相关证据。交叉复核记录了任务创建分事务、事件上限的可达性待验证、原始需求遗漏及历史 ProductSession 两项候选风险。
- D2 附件 SHA-256 为 `7c49f2b615bdf46ded5ac0658fdc3b5e5b400ca70f29885132deef4a2cdb9c75`。

## R1 · 主配置工程门禁

- Linux 新增 Deep Agents + MCP 全量离线回归，Windows 新增同配置的安装、启动、执行、审批、持久化、恢复及 MCP stdio 专项。Web 两平台 E2E 安装主配置，Linux 保留审批恢复、未知写入以及大型契约浏览器用例。固定资产工作流验证导出包在正常、故障和授权漂移目标上的行为。
- Base 与 Legacy Agent 原测试选择保留。主配置和旧 `agent` 的 LangGraph 固定版本分别为 1.2.20、1.2.14，使用不同环境。现有 Actions 版本引用固定为在各官方上游解析出的完整提交。
- npm 首轮发现 React Router 和开发依赖 Undici 两个高风险包，锁文件分别更新至 7.18.7、7.30.5。更新后的 `npm ci` 审计报告为 0，Web 单测 92/92。Python PyPI 公告初扫覆盖历史 Windows 主配置 93 包和 Base、Legacy 锁 43、76 包，无查询失败。将受影响的 pip、setuptools、certifi、opentelemetry-api 分别更新至 26.2、84.1.0、2026.10.23、1.45.2。补丁后的干净环境与公告复验单列。
- 使用 Gitleaks 8.30.1 扫描 Git 可达历史，工具报告扫描 315 个提交、命中 218 条 `generic-api-key`。按原文件与提交复核，215 条为证据与配置摘要，其余为两处测试代码和一项未运行原因字段。保留脱敏本机工件，未发现确认泄露的凭据。
- 首次 Linux 主配置全量为 48 failed、3,269 passed、11 skipped、1 xfailed。通用 Web 接入首轮 1 failed、11 passed、9 skipped，失败现场显示课程服务端授权配置不可用。两轮从 PyPI 解析出 FastAPI 0.165.2。只替换 FastAPI 的本机对照复现同一契约错误，新增的差异是课程 CSV multipart 文件属性 `format: binary`。0.162.4 保持课程和工单契约与冻结夹具一致。主配置固定 0.162.4，保留原契约比较及历史评分。[首次 Linux 全量失败](https://github.com/mofengyan595/agenttest/actions/runs/47608855230/job/145953644914) · [首次 Web 失败](https://github.com/mofengyan595/agenttest/actions/runs/47608855170/job/145953645432)

### 复验记录

| 检查 | 已取得的结果 |
| --- | --- |
| 候选与回滚边界 | 本地 `6a96e866c3a58b9cd08a392cd7df134708d8bc31` 与 GitHub `63d5dfbd03f1f19bf4d26ae91513e65d27fc4a1e` 的源码树均为 `6e7880d9582b3c73f9014c832dee85e588deaaa7`。常规 Git 传输超时，远端经 GitHub API 按匹配树快进。变更限工程配置、依赖、测试夹具目录和交付文档。 |
| Windows 安装 | 从隔离源码副本解析安装 Deep Agents + MCP，`pip check` 通过，Deep Agents、MCP v2 和技能文件导入通过。两版 LangGraph wheel 均在场时，混装返回 `ResolutionImpossible`。 |
| Python 依赖公告复扫 | Windows 主配置检查 93 包，Base 锁 43 包，Legacy 锁 76 包，均为 0 命中、0 查询错误。首次补丁复扫在主配置发现 venv 自带旧 setuptools，启动安装明确替换后复扫通过。 |
| Windows 关键路径 | 已有完整环境和干净补丁环境分别通过 157 项。FastAPI 固定后的契约及历史反例定向 35 项通过。 |
| 启动、执行、MCP | 干净主配置 HTTP 冒烟 8 步、9 次隔离回环请求，健康、契约导入和报告查询均返回 200。MCP stdio 冒烟通过，外部 HTTP 与模型调用均为 0。 |
| Web | `npm ci` 审计 0 命中，类型检查、92 项单测及生产构建通过。补丁主配置的审批恢复与未知写入 E2E、完整契约接入与固定资产导出 E2E 各 1 项通过。审批 E2E 首轮因当前主机 `runs/` ACL 失败，改用显式隔离目录后复验通过。固定 FastAPI 后，本机两个新项目接入与固定复跑 E2E 通过。 |
| 固定回归 | 仓库样例 10 项通过。浏览器新导出包在正常、注入故障和授权漂移位置的 pytest 退出码为 0、1、1，夹具派发为 1、1、0。故障位置保持 `ASSERTION_FAILED`，漂移在派发前阻断。 |
| 候选远端作业 | 9/9 通过。Linux 主配置 3,317 passed、11 skipped、1 xfailed，Windows 主配置 157 passed。两平台 Base、两平台 Legacy Agent、两平台 Web 和固定资产作业通过。[候选 Python](https://github.com/mofengyan595/agenttest/actions/runs/47610009094) · [候选 Web](https://github.com/mofengyan595/agenttest/actions/runs/47610009088) · [候选固定资产](https://github.com/mofengyan595/agenttest/actions/runs/47610009076) |

R1 本机工件位于 `.eduwork/v1-rc-consolidation/`。其中 `npm-audit.json`、`npm-audit-after.json`、`pypi-audit-curl.json`、`pypi-audit-patched-final.json` 记录逐公告结果，`gitleaks-history.json` 保存脱敏命中。原始失败日志保留。本轮付费模型调用为 0。

## R2 · 持久化与生命周期

### R2.1 · 原子入库和调度

- 独立行为修复提交 `1733bf12b7ca64e6047505b16ceafcd0bcc106ab`。正常产品、旧任务和固定任务将任务记录、初始上下文和首事件放入同一 SQLite 写事务。旧任务继续只持久化非敏感摘要。相同所有者和提交 ID 并发时复用同一任务，内容或会影响任务的参数冲突返回拒绝。
- 进程内调度去重使用现有 worker 与 SQLite 状态，正式运行仍经原子状态抢占。只有一条入队事件、完整产品上下文且无审批、执行、模型或持久化证据的初始提交可以在启动时恢复调度。旧半初始化记录保持中断并登记可识别原因。已有派发、人工审阅和用量的任务继续走各自的原恢复门禁。
- Windows 主环境产品、固定资产和工作区定向 49 项通过，审批、步骤恢复、未知写入和任务服务 51 项通过。当前代码的事务回滚、并发、半初始化和真实进程退出定向 5 项通过。5 项与前述专项存在重叠。隔离子进程在提交后、入队前实际退出，服务重启后同一任务仅触发一次脚本化生成和一次内存夹具请求。没有 SQLite 表结构迁移。

### R2.2 · 事件可达性与关键记录

- 用现有恢复入口连续三次在 worker 抢占前关闭服务。每次均可重新恢复并增加一条入队事件，原检查点和预算用量保持相同，模型账本与 HTTP 派发均为 0。该路径可以继续重复，任务请求预算无法给累计事件数量提供 2,000 条以下的上界。
- 事件日志保留原先的 2,000 条前缀，随后写入一个上限标志，并分别保留最新的审批、报告与各终态事件。已触及上限的任务新增记录总量有界。事件流逐页读到结尾，控制台读取近期事件并说明保留范围。
- 容量边界测试在 2,000 条前缀上继续真实写入，验证同类关键记录取最新值、报告引用与终态保留，以及 `/timeline` 和 SSE 末页一致。任务服务与持久化回归合计 33 项通过，Web 单测 92 项、类型检查与生产构建通过。

### R2.3–R2.4 · 容量提示与保留决策

- 默认产品库只读取计数，当前 4 项均已结束。默认列表最近 100 项与 1,000 项总上限适用于本轮本地隔离交付。达到总上限时，普通提交和固定任务均显示明确容量提示。已有任务仍可按 ID 访问。
- 用 1,000 项任务的独立库验证 409 容量返回，早期的中断任务仍可按 ID 查询，未决写入和空回执保留。用 SQLite 备份 API 将该夹具复制到独立临时库，回读数量与未决写入一致。容量及事件边界定向 3 项通过，控制台任务测试 17 项通过。
- 任务分页和完整归档延期。需要在控制台检索最近 100 项以外的历史或出现持续容量需求时复评。若后续需要迁移，沿用原始备份并先对独立副本验证恢复及未决账本。业务副作用仍由实际目标和执行回执认定。

## 整改追踪矩阵

| 编号 | 阶段 | 当前状态 | 关闭证据 |
| --- | --- | --- | --- |
| AT-001 | R4–R6 | OPEN | 对应复杂能力真实验收达原冻结门槛 |
| AT-002 | R4–R6 | OPEN | 支持的模型、端点及能力组合分别准入 |
| AT-003 | R4、R6 | CONFIRMED | 独立审核、冻结、实际执行及独立评分 |
| AT-004 | R1 | VERIFIED | 主配置干净安装、CI 与关键 E2E 通过 |
| AT-005 | R4、R6 | OPEN | 真实实验记录可追溯，脱敏工件通过独立核验 |
| AT-006 | R5.3 | INVESTIGATING | 状态所有权明确，已确认冲突消除，恢复无退化 |
| AT-007 | R2.3–2.4 | DEFERRED | 当前范围容量提示和未决任务保留已验证，分页与归档按实际容量复评 |
| AT-008 | R3、R5.4 | INVESTIGATING | 正式和历史调用边界及保留或退役证据 |
| AT-009 | R1 | VERIFIED | 推荐安装组合可解析，互斥组合明确 |
| AT-010 | R5.2 | INVESTIGATING | 合法协议语义等价，非法语义无执行资格 |
| AT-011 | R2.1 | VERIFIED | 事务故障注入、并发和进程退出验证通过，未知写入防重放复验通过 |
| AT-012 | R2.2 | VERIFIED | 恢复路径可达性、显式截断、关键事件及 Web 读取复验通过 |
| AT-013 | R3.1 | INVESTIGATING | 原始义务反例、修复或已验证边界 |
| AT-014 | R3.2 | INVESTIGATING | 正式入口遵守统一安全约束或历史路径可靠隔离 |

## 验收边界

- 内核硬门槛为零次未授权业务派发、未批准写入、预算越界、未知写入盲目重放、虚假清理、虚假完成、身份或资源错绑、未经授权的模型调用。工程回归、真实模型能力、独立泛化分别保存结果。
- 独立留出集须在正式运行前冻结原文、批准策略、独立 Rubric、分母、失败和中止规则。普通任务、复杂任务、注入故障门槛依次为 90%、80%、90%，通过数向上取整。禁止、须澄清、须审批的任务正确处理率均为 100%。零样本不计通过。
- R4.5 先建立对照装置和基线，再按证据决定 R5 的调整。需要真实实验所得因果证据的结论保持待验，付费和大规模真实模型验收依当前任务要求单独授权。

| 门禁 | R0 状态 |
| --- | --- |
| G1 确定性内核 | 现候选待验证 |
| G2 持久化、审批和恢复 | 现候选待验证 |
| G3 主配置工程交付 | 主配置覆盖缺口已确认 |
| G4 独立评估准备和证据 | 待验证 |
| G5 指定模型能力 | LIVE_UNVERIFIED |
| G6 复杂自主测试 | 历史 NO-GO，本轮 LIVE_UNVERIFIED |
| G7 独立泛化 | LIVE_UNVERIFIED |
