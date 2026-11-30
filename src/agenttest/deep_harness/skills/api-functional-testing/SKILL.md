---
name: api-functional-testing
description: Test a feature or prepare a service for release. Choose approved functional coverage and exercise complete resource lifecycles.
---

# 功能测试

1. 已有动作回执时，先使用其中的证据和 `next_actions`。首次没有回执时，用 `get_test_scope` 定位相关义务，使用分组或候选行的 `next_step`。
2. 功能测试优先选择含核心操作及已批准生命周期的分组。需要补充同资源关系或修复设计时，才填写 `design_note`。只有策略批准删除后回读时才加上该检查。
3. 上线前测试先覆盖各相关分组及不同类型的已批准义务。完成一条生命周期后，优先处理仍未执行的分组或独立的已批准参数检查。创建更多资源不能替代覆盖。
4. 从动作回执的 `next_actions` 选择补测。需要核对覆盖分母、未测义务或清理明细时，再用 `get_test_coverage` 或报告工具。
5. 报告中引用真实证据，列出未测义务和待清理资源。以产品完成判据为准。
