# W1 Web 人工审批与任务恢复

A2 已独立交付，基线提交为 `1c08e8def1e19922f634a453167b53bae91897b3`。交付复验 72 项通过，远端 Python 和 Web 作业均成功，共 7 项。[Python CI](https://github.com/mofengyan595/agenttest/actions/runs/46412471571) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/46412471607)

## 产品操作

任务面板读取现有 `/reviews` 返回的脱敏操作顺序、身份别名、策略、计划摘要、版本和决策历史。提交只包含服务端允许的决定和当前审批版本。批准后单独点击“恢复原任务”，面板显示服务端队列、执行进度及原报告。重复操作在提交期间禁用，冲突会刷新任务和审批记录，会话过期可重新连接后重新选择动作。

项目策略审阅保留原入口。任务执行审批、未知写入复核和未决模型用量分别显示。只读核实记录实际 HTTP 状态和独立报告；原写入的账本阶段及未知结论保留。归档使用现有服务端动作。

离线反例发现，共用和分离目录两种配置都可经通用详情读取任务报告，共用目录还会列出这些报告。Web 的任务证据入口现统一使用已有会话所有权接口，核实报告按同一任务下的服务端审查记录授权。通用报告接口仅保留独立存放的离线报告。[用户操作](product-intake-guide.md#查看审批和恢复原任务) · [独立准入协议](architecture-and-roadmap-review.md#建议为-p3-b3-另设安全准入协议)

## 无密钥浏览器验收

使用构建后的 React 工作台、正常任务 API、脚本化 Deep Agents、原 SQLite Checkpoint 和本机隔离包裹服务。故障注入位于已有步骤账本边界，结果使用真实本机请求与 SQLite 行对账。

| 场景 | 实际证据 |
| --- | --- |
| 待批、批准、恢复、报告 | 批准前、仅批准后均零派发。恢复原任务后，POST 201 已获可信回执时注入中断。再次点击恢复，只派发 DELETE 204 和 GET 404。三步账本均为 `EVIDENCE_COMMITTED`，原任务、计划摘要、创建步回执与 `run_id` 保持，原报告 `PASS`。 |
| 拒绝原计划 | 服务端记录 `REJECTED`，任务进入 `NEEDS_REVIEW`，无恢复入口，账本和实际请求均为零。 |
| 未知写入 | DELETE 在合成目标生效后、写入回执前中断。原步骤保留 `DISPATCHED`，恢复请求被拒。授权核实只发送同资源一次 GET 404，观察步骤 `PASS`，独立报告仍为 `NEEDS_REVIEW / RECOVERY_OBSERVATION_ONLY`，原 DELETE 继续未知，随后归档零派发。 |
| 所有权、CSRF、版本和并发 | 其他会话读及审批均返回 404，缺 CSRF 返回 403，旧版本及审批前恢复返回 409。同决定重提只保留一条历史。并发的批准和拒绝仅一个可改变记录，另一个返回 409。部署标识漂移拒绝审批和恢复，新增派发均为零。 |

两条正向链路合计六次隔离回环 HTTP。真实模型与外部业务 HTTP 为零。桌面和 390 px 移动端截图、脱敏账本保存在本地 `.eduwork/w1-approval-recovery-20261203/final/`。[浏览器用例](../web/e2e/task-review.spec.ts) · [本机夹具](../scripts/serve_review_e2e.py)

从仓库根目录构建，使用已安装的 Deep Agents 扩展及本机浏览器。下面的 `CONSOLE_BASE_URL` 关闭默认 Playwright 服务启动，W1 用例自行选取回环端口并使用独立数据目录。

```powershell
npm.cmd --prefix web run build
$env:AGENTTEST_W1_E2E = '1'
$env:CONSOLE_BASE_URL = 'http://127.0.0.1:18065'
Push-Location web
npm.cmd run test:e2e -- e2e/task-review.spec.ts
Pop-Location
```

Python 定向 API 与报告回归 **45 passed、2 skipped**，两项跳过均因本机 Windows 无符号链接权限。原进程边界的回执及未知写入用例 **4 passed**。Web 单测 **90 passed**，W1 浏览器流程 **1 passed**，原控制台、反馈和重启持久化用例 **10 passed**。TypeScript、Web 构建、Ruff 和 `git diff --check` 通过。

Linux Web CI 使用独立的现有 Deep Agents 锁定环境，运行 W1 浏览器流程及报告所有权、文件与目录符号链接四个定向用例。首次作业的两个符号链接用例通过，两个所有权用例在安装版环境中找不到仓库示例。切换到现有 Web 流程使用的可编辑安装，使仓库夹具按原路径加载。Windows 保留原有 Web 流程，只有确认为系统缺少符号链接权限才跳过对应测试。[首次 Linux 作业](https://github.com/mofengyan595/agenttest/actions/runs/47027029873/job/143982354004)

本次证据限于合成项目和本机授权流程。C1.1、C2 默认关闭，A2 的必做只读范围保持。P3-B2.8 保持 **0/5、NO-GO**，原门槛 **4/5**。下一阶段可用独立授权的陌生契约检查非匿名身份和工作台长任务体验。
