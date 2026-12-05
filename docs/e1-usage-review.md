# E1 历史用量处置审核单

2026-12-03。实际记录 **32 UNKNOWN、1 PENDING**。本轮只读，无核销、例外或真实派发。读取项目内 `runs/`、`.eduwork/` 的产品与实验 SQLite 账本，排除已确认的测试、预演及两条 Mock 502 记录。通过现有模型摘要关联供应商，凭据是否相同只在本地内存比较。报告只保存组关系、调用与请求摘要及原归档身份。

| 记录 | 调用与当前状态 | 阻断范围 |
| --- | --- | --- |
| 早期产品工作区 | 29 条 `ecnu-max` UNKNOWN。含 21 条原任务 `FINISHED`、6 条 `NEEDS_REVIEW`、2 条 `INTERRUPTED` | 两个 ECNU 配置 |
| C1.2 P1-B | `a886d70b3afc42ab81e6499e5aee07fe`，截止前无响应头，用量 UNKNOWN。原实验位置已停止，旧任务行仍显示 `RUNNING` | 两个 ECNU 配置 |
| M2.1 D1 | `ac12c98ea41845b0b45f053d64dd0c93`，请求截止，用量 UNKNOWN | 两个 ECNU 配置 |
| M2.2 Claude T1 | `6c158e127ffd40f4a17e2fe0ac64d534`，独立传输收据为 HTTP 502，原模型账本状态未记录，用量 UNKNOWN | GPT 与 Claude 共用中转站，凭据各自不同 |
| P3-A.3 早期停留项 | `9f3a2d58178d499ea2edb578aaae8893`，PENDING。原任务行 `RUNNING`，缺请求摘要、已派发确认和终止证据。归属尚未确认 | 四模型均暂缓 |

全部 33 行的完整调用 ID、原请求 SHA-256、供应商、归档摘要、位置或任务状态及预算风险，见本地 `.eduwork/e1-usage-review-dec03.json` 和签核材料 `.eduwork/e1-usage-authorization-dec03.md`。摘要缺失保留空值。UNKNOWN 可能消耗供应商额度或费用，无法使用本地预算反推实际用量。PENDING 的归档有该任务较早的模型与业务事件，未匹配到目标调用 ID。本机检查时无相符进程。原调用是否已派发仍待核对，资格判定保持 PENDING。

## 集中审核与核销方式

- 产品任务继续走既有 M3 核销或逐调用显式人工例外。核销需要经人工核验的供应商记录及一致的输入、输出和合计，只有确认供应商未收到才可认定零用量。例外保留 UNKNOWN。
- 2026-12-05 增加固定清单集中审核。入口重新读取原账本，与 E1.0 清单逐行匹配，并把审批绑定到清单及 E1 冻结清单的摘要。操作者分别决定 ECNU 31 条、Claude 1 条和遗留预约。批准的 UNKNOWN 例外按调用展开，每条有原身份、原记录、证据、适用范围和独立摘要。引用原始回复摘要，单次发布完整旁账，已有旁账拒绝覆盖。
- 历史实验使用原位置 ID。证据字段沿用 M3 校验，原请求摘要和位置身份独立对照。单调用供应商核销材料仍可用 `--call-id` 与 `--review-decision` 预核验。真实 token 和费用只来自核实过的供应商数据。
- 旁账仅供本轮 E1 开发评测核验。生成该旁账不会自动授权真实调用，也不会改变产品任务的用量、预算、审批或未知业务写入门禁。新任务仍按冻结上限预约，其实际余额检查仍是启动条件；新批次 UNKNOWN 或 PENDING 重新触发停止。

## 遗留 PENDING 复核

2026-11-14 的 `frozen/A/investigation-fixed-r1` 归档保留了原任务 `ef27c7519f01436e8508e467c6fc479c`。账本内同任务较早的 16 条调用均为 `ecnu-max`，有 HTTP 200 和请求摘要。待审核行排在其后，状态为 PENDING，原始字段为 `{}`，账本无 WAL。该轮位置日志为空，终止清单无对应记录。本机核查时未发现与该位置匹配的进程。同名正式轮次属于另一归档，不能用于证明早期轮次退出。

复核旧 Codex 终端后确认原批次在北京时间 2026-11-14 23:48:26 收到 Ctrl+C，启动进程 87948 退出码为 1，只输出前 12 个已结束位置。第 13 个位置对应该预约。复核时原进程、原靶场 PID 15120 和归档路径均无相符活进程。当时的代码在调用前用 `{}` 写 PENDING，只有调用返回才补齐用量行，因此可确认本机实验终止，仍无法判明预约是否发到网关。供应商及实际用量保留未知。终止取证位于本地 `.eduwork/e1-p3a3-pending-evidence-dec05.json`。

操作者先批准两组共 32 条 UNKNOWN 逐调用例外，并明确继续阻断 PENDING。终止证据取得后另行批准该条 PENDING 的 E1 例外。两份旁账分别保留各自的授权摘要，无须重复签核前 32 条。重新计算后本次 E1 已无历史用量阻断。原 UNKNOWN、PENDING、空请求摘要及历史账本均保留，零核销。

## 本地入口

E1.0 原始清单 `.eduwork/e1-usage-review-dec03.json`、冻结 `.eduwork/e1-final-dec03/manifest.json` 及本次提案 `.eduwork/e1-usage-proposal-dec05.json` 均为本地归档。提案摘要 `a4d314215a4309025e20bc5a0473484591a660b333c03a48405b389cfd6349db`。保留全部原始状态，本次生成提案时处置 0 条。

用项目解释器运行 `scripts/e1_usage_review.py <新输出> --frozen-usage <原用量清单> --experiment-manifest <E1 清单>` 重验提案。只有收到明确签核才提供 `--approval <本地审批文件>` 发布旁账。审批文件包含提案摘要、原授权摘要、每组选择与遗留调用终止凭证。用一个或多个 `--existing-dispositions <旁账>` 复算各配置剩余阻断，拒绝同一调用的重复处置。本次旁账存于本地 `.eduwork/e1-usage-dispositions-dec05.json` 和 `.eduwork/e1-p3a3-pending-disposition-dec05.json`。详见 [M3 方案](multi-model-compatibility-m3.md#unknown-用量与恢复) 和 [审核入口](../scripts/e1_usage_review.py)。
