# AgentTest

**在隔离环境里，用自然语言设计、执行和复跑 API 测试。**

导入 OpenAPI、确认身份和业务规则，然后告诉测试助手要验证什么。Deep Agents 负责选择测试步骤、准备输入和调查异常。AgentTest 按已批准的范围执行 HTTP 请求，保存断言、覆盖、审批和清理证据。已验证的场景可以作为固定测试保存或导出为 pytest。

[![Python CI](https://github.com/mofengyan595/agenttest/actions/workflows/ci.yml/badge.svg)](https://github.com/mofengyan595/agenttest/actions/workflows/ci.yml)
[![Web CI](https://github.com/mofengyan595/agenttest/actions/workflows/web.yml/badge.svg)](https://github.com/mofengyan595/agenttest/actions/workflows/web.yml)

[快速开始](#快速开始) · [接入真实 API](#接入真实-api) · [Vikunja 演示](#vikunja-演示) · [模型支持](#模型支持) · [架构](#架构)

## 快速开始

需要 Python 3.11、Node.js 22.12+、npm 和 Git。先克隆仓库并进入 `agenttest`。首次安装需要联网，离线演示使用进程内的模拟目标，无需 Docker 或模型密钥。

以下命令使用主配置 `deepagents,mcp`。Linux CI 运行主配置的完整离线回归，Windows CI 覆盖安装、启动、执行、审批、持久化和恢复专项。开发基础配置使用 `dev`，历史兼容配置使用 `dev,agent,mcp`。`agent` 与 `deepagents` 固定的 LangGraph 版本不同，两者须使用独立虚拟环境。[开发检查](docs/development-checks.md)

**Windows PowerShell**

```powershell
git clone https://github.com/mofengyan595/agenttest.git
cd agenttest
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: pip==26.2 setuptools==84.1.0
.\.venv\Scripts\python.exe -m pip install -c requirements-deepagents.lock -e '.[dev,deepagents,mcp]'
npm --prefix web ci
npm --prefix web run build
.\scripts\start_web.ps1 -Demo
```

**Linux**

```bash
git clone https://github.com/mofengyan595/agenttest.git
cd agenttest
python3.11 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: pip==26.2 setuptools==84.1.0
.venv/bin/python -m pip install -c requirements-deepagents.lock -e '.[dev,deepagents,mcp]'
npm --prefix web ci
npm --prefix web run build
.venv/bin/python scripts/serve_web_workspace.py --demo
```

打开本地工作台，在「项目」上传工单 OpenAPI 并选择工单模拟配置。保存后到「当前测试」提交 `创建工单，关闭工单，查询工单，其他用户不能读取工单`。在结果中核对同一工单的调用和访客 `403`，再到「已保存测试」复跑。命令行也可以运行 `python -m agenttest showcase --case all`，其中 `python` 使用刚安装的虚拟环境。[本地工作台](http://127.0.0.1:18012/) · [工单契约](examples/trusted-testing/projects/tickets/openapi.json) · [演示步骤](docs/product-demo-and-delivery-baseline.md)

## 接入真实 API

1. 准备经授权的隔离 API 和 OpenAPI 3.0/3.1 JSON 或 YAML。大文档可先读取操作目录，按方法、路径或操作 ID 选择并确认本次要用的子契约。
2. 在本机 `.env` 配置模型 `OPENAI_API_KEY`、`OPENAI_BASE_URL`、`AGENTTEST_MODEL`。目标业务账号配置为单独的 `AGENTTEST_TARGET_*` 环境变量。工作台仅保存凭据变量名。[环境模板](.env.example) · [模型配置](docs/model-configuration.md)
3. 停止演示服务，用虚拟环境执行 `python scripts/serve_web_workspace.py`。需要审批和原任务恢复时，启动前在进程环境设置 `AGENTTEST_DURABLE_EXECUTION=1`、`AGENTTEST_HITL=1` 和该次隔离部署的稳定标识 `AGENTTEST_DURABLE_TARGET_EPOCH`。[审批和恢复配置](docs/product-intake-guide.md#查看审批和恢复原任务)
4. 在「项目」确认目标、操作白名单、角色、允许生成的输入、响应字段绑定、业务断言和写入清理规则。先提交一条已确认的只读检查，验证接入、身份和报告链路，再执行写入任务。[项目接入指南](docs/product-intake-guide.md)
5. 在「当前测试」查看计划和执行进度。需要审批时展开脱敏计划，批准后点击「恢复原任务」。结果页可以检查原文对应的步骤、响应和断言。已验证场景可以从结果页保存，在「已保存测试」进行单项或同项目批量复跑。[回归资产与 pytest 导出](docs/regression-export.md)

## Vikunja 演示

AgentTest 在隔离的 Vikunja 2.8.0 实例上通过 Web 实际验证了以下流程。浏览器操作、模型调用和业务 HTTP 分别留有证据。[V1-RC 交付审查](docs/v1-rc-delivery.md) · [E4 原始结果](docs/e4-multi-model-and-product-validation.md)

| 流程 | 可核对的结果 |
| --- | --- |
| **从 OpenAPI 接入** | 原目录含 209 个操作。选择 `GET /info` 后，真实匿名请求核对了 `$.version == "v2.8.0"`。 |
| **Deep Agents 编排及审批恢复** | 创建、读取、删除本次创建的任务，再回读。审批与恢复前均为零业务派发，执行顺序为 `201 → 200 → 204 → 404`。报告保存了同一身份、同一资源和清理回执。 |
| **调查断言失败** | 通过隔离代理注入标题差异。原 `$.title` 断言检出 HTTP 200 中的差异，只读复查复现，另一账号的 403 对照通过。 |
| **保存并固定复跑** | 从版本检查报告保存测试。禁用模型后复跑，原断言通过，真实 GET 一次，模型调用零次。 |

![Vikunja 生命周期在 Web 工作台等待审批](docs/screenshots/v1-rc/vikunja-approval.png)

[查看生命周期完成报告](docs/screenshots/v1-rc/vikunja-lifecycle-report.png) · [查看 E4 故障调查截图](docs/screenshots/v1-rc/vikunja-investigation.png)

## 模型支持

| 配置 | V1-RC 支持范围 |
| --- | --- |
| **ChatECNU `ecnu-max`** | 主交付配置。已验证真实 Deep Agents 生命周期、审批恢复和缺陷调查。 |
| **ChatECNU `ecnu-plus`** | 已验证真实只读规划、版本断言及回归资产的来源任务。 |
| **GPT 经已测 Chat Completions 中转** | 实验性。已有原生工具回执证据。结构化输出兼容和 Design 验证以交付报告为准。 |
| **Claude 经已测 Chat Completions 中转** | 实验性。已观测 Focus 及原生工具往返，产品继续按原结构和授权规则校验 Design。 |
| **离线 Demo / 固定回归** | Demo 使用模拟规划器。固定回归加载原计划和断言，可以对当前获授权的真实环境执行，模型调用为零。 |

[配置方式、协议与用量恢复](docs/model-configuration.md)

## 架构

```mermaid
flowchart LR
    W[Web 工作台 / CLI] --> T[任务服务]
    T --> H[Deep Agents / LangGraph]
    O[OpenAPI / 已批准的身份和策略] --> V[Planning IR / 计划校验]
    H -->|受限工具| V
    V --> A[审批 / 预算 / 恢复]
    A --> E[确定性 HTTP Executor]
    E --> S[已授权的隔离 API]
    E --> R[断言 / 回执 / 清理证据]
    R -->|观测与待测义务| H
    R --> F[报告 / 固定回归资产]
    F -->|版本和授权检查| E
```

执行器管理凭据、目标白名单、输入绑定和断言。审批绑定预检后的计划，回执未知的写入进入待核实状态。报告独立展示任务完成、义务覆盖、检查结果和清理。已完成的一轮调查可以保留真实的 `ASSERTION_FAILED`，环境或证据不足时则显示对应的错误或待审状态。[技术设计](docs/project-technical-summary.md) · [测试结果和证据](docs/product-intake-guide.md)

技术栈包括 Python、FastAPI、Pydantic、HTTPX、SQLite、Deep Agents、LangChain、LangGraph，以及 React、TypeScript、Vite。测试使用 pytest、Ruff、Vitest、Playwright 和 Windows/Linux GitHub Actions。MCP 是可选接口。[MCP 接入](docs/mcp-guide.md) · [开发检查](docs/development-checks.md)

## 交付边界

V1-RC 面向经授权的隔离环境。本次展示和实测属于开发证据，独立人工审核仍为 0。P3-B2.8 的复杂自主发布保持 **0/5、NO-GO**，原门槛 **4/5**。[交付审查](docs/v1-rc-delivery.md) · [开发进度](docs/progress.md) · [长期路线图](docs/ROADMAP.md) · [P3-B2.8 原报告](docs/deepagents-model-reliability-p3b28.md)
