# G3 大型 OpenAPI 接入

2026-12-03。工作台支持从完整文档读取操作目录、筛选接口、预览子契约，再按原接入入口确认业务配置。目录、预览和项目登记阶段均不调用模型或派发业务请求。[操作指南](product-intake-guide.md#从完整文档选择接口)

## G1 与 G2 交付

- G1 提交 `c7345292015f25786965c91a415494bfe1cc2bc0`，G2 提交 `0825941e9a09dc4604b0bec255612c9bc63b8b99`，按阶段独立推送。两份归档冷验通过，G1 首轮 **0/5**、G2 复验 **1/5**、两份故障配对与原始证据保持。[G1](cross-project-generalization-g1.md) · [G2](generalized-completion-and-lifecycle-g2.md)
- G1 精确提交 Python 5/5、Web 2/2 通过。[G1 Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47035956215) · [G1 Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47035956180)
- G2 初次 Linux Agent 作业暴露旧六参数清理回读入口的兼容回归。修复提交 `6393309be31371d6fa914ec49607d650718a9aeb` 恢复原签名。定向 **42 passed**，包含原失败用例和两套 G2 契约。G3 工作区未随修复推送。[首次失败日志](https://github.com/mofengyan595/agenttest/actions/runs/47036062283/job/144012434148)
- G2 修复提交已在 `origin/master`，GitHub Actions Python 5/5、Web 2/2 通过。[G2 Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47037844668) · [G2 Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47037844374)

## 提取、预览与确认

- 现有 YAML 解析器读取受限原文，目录阶段处理紧凑结构，避免先展开整份文档。选中操作保留原路径级参数、请求体、响应、媒体类型、约束、有效鉴权和本地依赖。Path Item 指针保留来源，必要组件依赖随选中范围递归收集。最终子契约沿用原 OpenAPI 校验和原展开上限。
- 路径按 OpenAPI 的操作级、路径级、文档级优先顺序应用固定服务前缀。运营配置仍单独提供已授权目标源地址。外部服务器声明、递归引用或未知业务期待均没有调度权限。[OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html#operation-object)
- 预览显示选中方法和原文指针、实际请求路径、本地依赖、阻塞项及源/子契约 SHA-256。保存时服务端从上传原文重算。摘要变化返回 409，无法校验的范围保持待处理。已保存项目保留子契约及来源摘要，变更范围需要重新提交原文。
- 目录、范围预览和确认保存共享原契约导入工作池。解析中断时由实际解析任务结束释放并发槽，不借请求取消扩张解析容量。
- 普通项目维持直接读取小文档的入口。工作台同时提供批准术语、同资源回读和删除语义配置，审批、身份授权、写预算和未知写入保护继续走原流程。

## 契约对照与配置成本

| 对照 | 证据 |
| --- | --- |
| Vikunja 2.8.0 OpenAPI 3.0.3 | 完整文档 588,889 字节、143 路径、209 操作。公开 `GET /info` 与 `DELETE /tasks/{task}` 两操作子契约 8,906 字节，保留 12 个引用。逐项比较所选原文操作、保留组件、有效鉴权和 `/api/v2` 前缀一致。 |
| Vikunja 同版本 OpenAPI 3.1 | 完整文档 587,803 字节、209 操作。相同两操作子契约 8,885 字节，字段、组件、鉴权和前缀等价。 |
| Storage Lease OpenAPI 3.1 | 操作级前缀覆盖根定义，本地 Path Item、路径参数、请求体和共享响应跨组件引用。保留整数范围、必填项、额外属性约束、两种响应媒体类型、Bearer 鉴权和 410 回读。 |

历史 G1 手裁的同一个公开版本接口约 2,691 字节，保留了配置过的字段和人工投影后的错误结构。G3 的同一接口约 8,358 字节，完整保留相关响应、约束和引用，没有手工复制组件、补服务前缀或改写错误响应。仍须配置目标、批准的领域术语及业务断言。历史没有可比的人工总时长，本轮记录实际界面操作和处理耗时。

Vikunja 原始项目读取包含现有执行解析器不支持的引用约束兄弟字段。任务创建和读取的递归依赖触发现有展开限制。上述操作可以浏览目录，选择后会显示阻塞。G3 保留其原文，并继续使用 G1 历史已批准的独立投影证据。

## 浏览器验收

- 上传本机 Vikunja 的完整原文，从 209 个操作中筛选公开版本接口，预览并确认子契约。配置隔离源地址、中文和英文术语及版本等值断言后保存。保存前目标派发 **0**。从正常任务入口使用脚本化 Deep Agents，实际执行 **1 次**匿名 `GET /api/v2/info`，HTTP 200 和 `$.version == "v2.8.0"` 均通过，浏览器显示本轮方案执行完成，并从所属任务读取报告。
- 在同一浏览器上传 Storage Lease 契约，配置父路径创建、固定父 ID、同角色 Bearer 别名、从本次创建 `$.key` 绑定的读取和删除、明确的 HTTP 410、软删除语义。服务端保存三操作项目并判为可测试。此契约的浏览器用例验证配置保存，未派发该契约的写操作。
- 同一次通过的运行中，目录读取 2.26 s、预览 2.22 s、保存 1.84 s。为此环境单次页面至 API 响应测量。目标请求、两个文档摘要、配置回执、图片和报告保存在本地 `.eduwork/g3-verified/`。390 px 宽度检查通过。[浏览器用例](../web/e2e/g3-intake.spec.ts)

复现时先构建 Web，沿用 [G1 的本机发行包和 Playwright 浏览器配置](cross-project-generalization-g1.md#复现与证据)，使用 `AGENTTEST_G3_OUTPUT` 指向一个未使用的隔离目录。在 `web` 目录运行 `npm.cmd run test:e2e -- e2e/g3-intake.spec.ts`。开发过程中保留独立工作区中的预检结果，最终证据以通过的一次运行计数。

Python 定向 **62 passed**，Web 定向单测 **18 passed**，浏览器闭环 **1 passed**。TypeScript、Web 构建、Ruff 和差异检查通过。

交付时 Linux Web CI 增加同一浏览器用例的无密钥配置，使用仓库内生成的 151 操作契约和回环应答，不依赖历史归档或 Windows Vikunja 二进制。本机运行该 CI 配置通过。真实 Vikunja 的验收记录仍以上述本机单独运行记录为准。

首个提交的 Linux Agent CI 发现原直接接入超限请求从 HTTP 413 变成 422。兼容修复保留原直接接入上限，只允许带范围确认的请求使用有界的大 JSON 封装，保存仍重验原文及子契约摘要。[首次失败](https://github.com/mofengyan595/agenttest/actions/runs/47064996939/job/144109603492)

修复提交 `1aa3d2e` 的 Python 矩阵随后在 Ruff 行宽检查失败，独立提交 `c00b23b` 调整换行并重新推送。原直接接入 413 和合法大封装的定向检查共 11 项通过。[Ruff 记录](https://github.com/mofengyan595/agenttest/actions/runs/47067953121)

`origin/master` 的最终交付 `c00b23bc1e1ce4f165d82bbbef452a64eeb12fdc` 远端 CI **7/7** 通过。大型契约专项在 Linux Web CI 通过，Windows Web 保留标准浏览器套件。[Python CI](https://github.com/mofengyan595/agenttest/actions/runs/47068577286) · [Web CI](https://github.com/mofengyan595/agenttest/actions/runs/47068577233)

## 边界与下一步

支持文档内 JSON Pointer，外部引用、递归执行、动态服务前缀、部分不同方言和约束形态会明确阻断。目录的操作数量表示原文可见范围，试验仍逐项报告导入、就绪、实际请求和完成。真实模型调用、外部生产业务、历史 UNKNOWN 处置及独立人工审核均未发生。正式留出先完成独立登记审核，再按 Eval v2 的冻结和预算门禁适配产品入口。[留出评测准备](g3-product-holdout-preparation.md)
