---
name: api-regression-testing
description: Verify a recently changed API or a reported regression, especially delete and read-back with the original resource identity.
---

# 回归测试

1. 用 `get_test_scope` 找到包含变更接口和必要前置条件的已批准分组。优先执行该分组。
2. 对删除回归，缺少回读授权事实时，用 `get_approved_policies` 核对。需要补充约束时使用 `design_note`，说明如何绑定同一获批资源和身份。沿用政策批准的角色和状态断言。
3. 只有删除成功还不足以证明资源消失。若回读没有批准的断言或缺少前置条件，报告相应的缺口。
4. 用动作回执的 `action_state`、用例和 `run_id` 判断结果。从 `next_actions` 选择后续检查。需要逐步清理凭据时读取已有报告。
