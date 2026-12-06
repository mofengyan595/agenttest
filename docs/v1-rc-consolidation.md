# AgentTest V1-RC 整改实施记录

## R0 · 基线冻结

实施以 D2《AgentTest V1-RC Consolidation：最终整改方案独立复核报告》最终批准的阶段顺序、追踪矩阵、关闭条件与交付门禁为准。此页记录 E 阶段实施和验收证据。原审计、历史报告与归档作为事实来源，保留原评分和结果。

- 基线为 `241a3a40c3d817a34741a1709de343af166f67c2`。本地 HEAD、`origin/master` 和 GitHub 当前 `master` 一致，工作区起始干净。GitHub 基线 Python 5/5、Web 2/2。本机历史项目环境收集 3,329 个用例，Ruff 通过；其 `pip check` 缺两个 Deep Agents 提供方包，完整安装另行验收。[Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47602238745) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47602238788)
- 基线保留 pytest 原始选择规则、跳过及严格预期失败。D2 记录的 3,227 项 Linux Agent 全量、249 项 Deep Agents 定向、7 个 Python/Web 作业、10 个固定回归均属于历史证据。P3-B2.8 原结果 0/5，正式门槛 4/5；E3 保留产品完成 4/5、冻结严格通过 2/5；E4 未知用量及未尝试位置保留。[P3-B2.8](deepagents-model-reliability-p3b28.md) · [E3](e3-completion-first-evaluation.md) · [V1-RC 与 E4](v1-rc-delivery.md)
- 主运行配置为 Python 3.11 的 Deep Agents + MCP。Linux 以完整适用测试验收，Windows 以安装和关键路径专项验收。Base 保留无密钥回归，Legacy Agent 保留独立兼容配置。ChatECNU 是主模型准入候选，GPT 和 Claude 中转保留实验性状态。操作范围限经授权的隔离 API。
- D2 引用的原始审计附件未随本次消息附入。相关事项以 D2 摘要定位，并以实际代码、验收报告及冻结结果复核。
- D2 附件 SHA-256 为 `7c49f2b615bdf46ded5ac0658fdc3b5e5b400ca70f29885132deef4a2cdb9c75`。

## R1 · 主配置工程门禁

- Linux 新增 Deep Agents + MCP 全量离线回归，Windows 新增同配置的安装、启动、执行、审批、持久化、恢复及 MCP stdio 专项。Web 两平台 E2E 安装主配置，Linux 保留审批恢复、未知写入以及大型契约浏览器用例。固定资产工作流验证导出包在正常、故障和授权漂移目标上的行为。
- Base 与 Legacy Agent 原测试选择保留。主配置和旧 `agent` 的 LangGraph 固定版本分别为 1.2.20、1.2.14，使用不同环境。现有 Actions 版本引用固定为在各官方上游解析出的完整提交。当前候选的 Linux CI 与 Windows 专项结果仍待验收。
- npm 首轮发现 React Router 和开发依赖 Undici 两个高风险包，锁文件分别更新至 7.18.7、7.30.5。更新后的 `npm ci` 审计报告为 0，Web 单测 92/92。Python PyPI 公告初扫覆盖历史 Windows 主配置 93 包和 Base、Legacy 锁 43、76 包，无查询失败。将受影响的 pip、setuptools、certifi、opentelemetry-api 分别更新至 26.2、84.1.0、2026.10.23、1.45.2。补丁后的干净环境与公告复验单列。
- 使用 Gitleaks 8.30.1 扫描 Git 可达历史，工具报告扫描 315 个提交、命中 218 条 `generic-api-key`。按原文件与提交复核，215 条为证据与配置摘要，其余为两处测试代码和一项未运行原因字段。保留脱敏本机工件，未发现确认泄露的凭据。

R1 本机审计与测试工件位于 `.eduwork/v1-rc-consolidation/`。

## 整改追踪矩阵

| 编号 | 阶段 | 初始状态 | 关闭证据 |
| --- | --- | --- | --- |
| AT-001 | R4–R6 | OPEN | 对应复杂能力真实验收达原冻结门槛 |
| AT-002 | R4–R6 | OPEN | 支持的模型、端点及能力组合分别准入 |
| AT-003 | R4、R6 | CONFIRMED | 独立审核、冻结、实际执行及独立评分 |
| AT-004 | R1 | CONFIRMED | 主配置干净安装、CI 与关键 E2E 通过 |
| AT-005 | R4、R6 | OPEN | 真实实验记录可追溯，脱敏工件通过独立核验 |
| AT-006 | R5.3 | INVESTIGATING | 状态所有权明确，已确认冲突消除，恢复无退化 |
| AT-007 | R2.3–2.4 | INVESTIGATING | 交付容量满足要求，未决任务得到保留 |
| AT-008 | R3、R5.4 | INVESTIGATING | 正式和历史调用边界及保留或退役证据 |
| AT-009 | R1 | CONFIRMED | 推荐安装组合可解析，互斥组合明确 |
| AT-010 | R5.2 | INVESTIGATING | 合法协议语义等价，非法语义无执行资格 |
| AT-011 | R2.1 | CONFIRMED | 故障注入证明无半初始化及不安全重复派发 |
| AT-012 | R2.2 | INVESTIGATING | 显式截断与终态保留通过，或证明不可达 |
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
