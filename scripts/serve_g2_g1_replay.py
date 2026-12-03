"""Replay the original G1 development task set under a separate G2 intake approval."""

from serve_g1_eval import main


def approve_g2(setup):
    approved_terms = {
        "info": ["公开版本信息", "public version information"],
        "projects-read": ["私有项目的访问限制", "project access restriction",
                          "项目的标题", "project title"],
    }
    for operation in setup["operations"]:
        if terms := approved_terms.get(operation["operation_id"]):
            operation["scope_aliases"] = terms
    setup["resource_lifecycles"] = [dict(
        create_operation="tasks-create", delete_operation="tasks-delete",
        read_operation="tasks-read", id_selector="$.id", path_parameter="task",
        deletion_semantics="soft_delete",
        fresh_resource_basis="隔离项目的新建任务返回新 ID，同身份删除后普通读取不可见。")]


if __name__ == "__main__":
    main(intake_transform=approve_g2, run_profile="G2_G1_DEVELOPMENT_RECHECK")
