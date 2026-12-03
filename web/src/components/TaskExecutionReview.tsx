import { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router";
import {
  taskApi,
  taskRunLink,
  TaskRequestError,
  type GoalTask,
  type TaskReview,
  type TaskReviewDecision,
  type TaskReviews,
} from "../api/tasks";
import { Badge, Notice } from "./ui";

const decisionLabels: Record<TaskReviewDecision, string> = {
  approve: "批准计划",
  reject: "拒绝计划",
  archive: "归档待核实写入",
  request_verification: "请求只读核实",
};
const reviewStatuses: Record<string, string> = {
  WAITING_APPROVAL: "待批准",
  APPROVED: "已批准",
  REJECTED: "已拒绝",
  REVIEW_REQUIRED: "写入待核实",
  VERIFICATION_REQUESTED: "正在只读核实",
  ARCHIVED: "已归档",
  CANCELLED: "已取消",
};
const reasons: Record<string, string> = {
  HUMAN_APPROVAL_REQUIRED: "等待任务所有者审批。",
  DURABLE_WRITE_OUTCOME_REQUIRES_REVIEW: "写入结果未知，需要人工复核。",
  DURABLE_READ_OUTCOME_REQUIRES_REVIEW: "读取结果未知，需要人工复核。",
  MODEL_USAGE_REQUIRES_RECONCILIATION: "需先核对模型用量。",
  PROJECT_VERSION_CHANGED_RECHECK_REQUIRED:
    "项目配置版本或目标部署已变化，需重新核对。",
  REVIEW_BINDING_CHANGED: "审批绑定的计划或目标部署已变化，需重新核对。",
  REVIEW_STATE_OR_VERSION_CONFLICT:
    "审批状态或版本已变化，请核对刷新后的记录。",
  TASK_STATE_OR_VERSION_CONFLICT: "任务状态或版本已变化，请核对刷新后的记录。",
  DURABLE_TASK_NOT_RESUMABLE: "任务当前无法恢复，请核对最新状态。",
  DURABLE_GATEWAY_RETRY_AFTER: "服务端的恢复等待时间尚未结束。",
  DURABLE_CHECKPOINT_MISMATCH: "执行检查点与原任务记录不一致。",
  DURABLE_CHECKPOINT_MISSING: "缺少可用的执行检查点。",
  DURABLE_CHECKPOINT_INVALID: "执行检查点无法校验。",
  REVIEW_INTERRUPT_MISSING: "缺少可用的审批暂停点。",
  REVIEW_VERIFICATION_UNAVAILABLE: "服务端当前无法执行这项只读核实。",
};
const rebuild = "REVIEW_INTERRUPT_REBUILD_REQUIRED";

function operationError(error: unknown, fallback: string) {
  if (!(error instanceof TaskRequestError)) return fallback;
  if (error.status === 401 || error.status === 403)
    return "本地会话已过期或校验失败，请重新连接。";
  if (error.code && Object.hasOwn(reasons, error.code))
    return reasons[error.code];
  if (error.status === 409)
    return "审批或恢复条件已变化，请核对服务端最新状态。";
  return error.status === 404 ? error.message : fallback;
}

function ReviewDetails({
  taskId,
  review,
}: {
  taskId: string;
  review: TaskReview;
}) {
  const unknown = review.kind === "UNKNOWN_WRITE";
  const verification = review.verification;
  const observation =
    verification &&
    (
      {
        ABSENCE_OBSERVED: "观察到原资源已不存在",
        RESOURCE_STILL_PRESENT: "观察到原资源仍存在",
        CREATION_OBSERVED: "观察到符合规则的资源",
      } as Record<string, string>
    )[verification.resource_effect || ""];
  return (
    <>
      <h4>
        {unknown ? "未知写入复核" : "执行计划审批"}{" "}
        <Badge>{reviewStatuses[review.status] || review.status}</Badge>
      </h4>
      {unknown && (
        <p>
          <strong>原写入结果未知</strong>
        </p>
      )}
      {review.risk && <p>{review.risk}</p>}
      <details
        open={
          review.status === "WAITING_APPROVAL" || unknown ? true : undefined
        }
      >
        <summary>{unknown ? "原写入及账本证据" : "查看脱敏计划"}</summary>
        <ol>
          {review.operations.map((operation, index) => (
            <li key={`${operation.step_id || operation.operation_id}-${index}`}>
              <strong>
                {operation.method}
                {operation.path
                  ? ` ${operation.path}`
                  : ` ${operation.operation_id}`}
              </strong>
              {operation.path && <span> · {operation.operation_id}</span>}
              {operation.role
                ? ` · 身份 ${operation.role}`
                : !unknown && " · 匿名"}
              {operation.policy_id && (
                <span> · 策略 {operation.policy_id}</span>
              )}
            </li>
          ))}
        </ol>
        <p className="caption">
          审批版本 {review.version}
          {review.plan_sha256 && (
            <>
              {" "}
              · 计划摘要 <code>{review.plan_sha256}</code>
            </>
          )}
        </p>
        {unknown &&
          review.evidence?.map((item, index) => (
            <p className="caption" key={index}>
              {item.phase === "DISPATCHED" ? "已派发，回执未确认" : item.phase}{" "}
              · {item.step_id}
              {item.attempt !== undefined && ` · 第 ${item.attempt} 次尝试`}
              {item.run_id && (
                <>
                  {" "}
                  · 运行 <code>{item.run_id}</code>
                </>
              )}
            </p>
          ))}
      </details>
      {verification && (
        <div className="read-probe">
          <strong>独立只读核实</strong>
          <p>
            {observation ||
              (verification.status === "OBSERVATION_RECORDED"
                ? "已记录只读观察"
                : verification.status === "OBSERVATION_INTERRUPTED"
                  ? "只读核实已中断"
                  : "未取得只读核实证据")}
          </p>
          {verification.requests !== undefined && (
            <p>核实请求 {verification.requests} 次</p>
          )}
          {verification.observations?.map((item) => (
            <p className="caption" key={item.step_id}>
              {item.step_id} · {item.outcome} · HTTP{" "}
              {item.http_status
                .filter((status) => status !== null)
                .join("、") || "未记录"}
            </p>
          ))}
          {verification.evidence?.map((item, index) => (
            <p className="caption" key={index}>
              {item.step_id} · {item.phase}
              {item.run_id && (
                <>
                  {" "}
                  · 运行 <code>{item.run_id}</code>
                </>
              )}
            </p>
          ))}
          {verification.run_id && (
            <Link to={taskRunLink(taskId, verification.run_id)}>
              查看只读核实报告
            </Link>
          )}
        </div>
      )}
      {!!review.decisions?.length && (
        <details>
          <summary>决策历史</summary>
          <ol>
            {review.decisions.map((event) => (
              <li key={event.version}>
                {reviewStatuses[event.status] || event.status} · 版本{" "}
                {event.version} ·{" "}
                {new Date(event.decided_at * 1000).toLocaleString("zh-CN")}
                {event.decision_note && <p>{event.decision_note}</p>}
              </li>
            ))}
          </ol>
        </details>
      )}
    </>
  );
}

export function TaskExecutionReview({
  taskId,
  taskStatus,
  csrf,
  disabled,
  onTask,
  onSession,
}: {
  taskId: string;
  taskStatus: string;
  csrf: string;
  disabled?: boolean;
  onTask: (task: GoalTask) => void;
  onSession: (csrf: string) => void;
}) {
  const [snapshot, setSnapshot] = useState<TaskReviews>();
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [loadError, setLoadError] = useState<string>();
  const [actionError, setActionError] = useState<string>();
  const [sessionError, setSessionError] = useState(false);
  const [notice, setNotice] = useState<string>();
  const generation = useRef(0);
  const pending = useRef(false);

  const load = useCallback(async () => {
    const version = ++generation.current;
    setLoading(true);
    setLoadError(undefined);
    try {
      const result = await taskApi.reviews(taskId);
      if (version === generation.current) setSnapshot(result);
    } catch (error) {
      if (version === generation.current) {
        setSnapshot(undefined);
        setLoadError(
          operationError(error, "暂时无法核对恢复资格，请刷新查看。"),
        );
        if (
          error instanceof TaskRequestError &&
          (error.status === 401 || error.status === 403)
        )
          setSessionError(true);
      }
    } finally {
      if (version === generation.current) setLoading(false);
    }
  }, [taskId]);

  useEffect(() => {
    void load();
    return () => {
      generation.current++;
    };
  }, [load, taskStatus]);

  async function act(action: () => Promise<void>) {
    if (pending.current || disabled) return;
    pending.current = true;
    setBusy(true);
    setNotice(undefined);
    setActionError(undefined);
    try {
      await action();
    } catch (error) {
      if (
        error instanceof TaskRequestError &&
        (error.status === 401 || error.status === 403)
      )
        setSessionError(true);
      setActionError(
        operationError(error, "操作结果暂无法确认，请核对刷新后的记录。"),
      );
      if (error instanceof TaskRequestError && error.status === 409) {
        await refreshTask().catch(() => {});
      }
    } finally {
      await load();
      pending.current = false;
      setBusy(false);
    }
  }

  async function refreshTask() {
    onTask(await taskApi.read(taskId));
  }

  const reviews = snapshot?.reviews || [];
  const recovery = snapshot?.recovery;
  const interrupted = taskStatus === "INTERRUPTED";
  if (
    !interrupted &&
    !reviews.length &&
    !notice &&
    !actionError &&
    !sessionError
  )
    return null;
  const blocked = !!disabled || busy || loading || sessionError || !csrf;
  const currentPause = interrupted && recovery?.status === "INTERRUPTED";
  const reason = recovery?.reason;
  const drift =
    reason === "PROJECT_VERSION_CHANGED_RECHECK_REQUIRED" ||
    reason === "REVIEW_BINDING_CHANGED";

  return (
    <section
      className="scenario-card task-review"
      aria-label="任务执行审批与恢复"
    >
      <h3>任务执行审批与恢复</h3>
      {notice && <p role="status">{notice}</p>}
      {actionError && <Notice error>{actionError}</Notice>}
      {loadError && loadError !== actionError && (
        <Notice error>{loadError}</Notice>
      )}
      {loading && <p role="status">正在读取审批与恢复状态…</p>}
      {currentPause && (
        <p>
          {reason === rebuild
            ? "需先恢复审批暂停点，之后仍须由任务所有者审批。"
            : `${recovery.resumable ? "已具备恢复资格。" : "当前不可恢复。"}${
                reason
                  ? Object.hasOwn(reasons, reason)
                    ? reasons[reason]
                    : "请核对服务端状态与任务证据。"
                  : ""
              }`}
        </p>
      )}
      {interrupted && recovery?.status !== undefined && !currentPause && (
        <p>任务状态已变化，请刷新查看。</p>
      )}
      {recovery?.http_requests_conservatively_used !== undefined && (
        <p className="caption">
          账本累计请求 {recovery.http_requests_conservatively_used} 次 ·
          回执未确认 {recovery.uncertain_dispatches ?? 0} 次
        </p>
      )}
      {reviews.map((review) => (
        <article className="task-review-record" key={review.review_id}>
          <ReviewDetails taskId={taskId} review={review} />
          {currentPause && (
            <div className="button-row">
              {review.allowed_decisions
                .filter((decision) => Object.hasOwn(decisionLabels, decision))
                .map((decision) => (
                  <button
                    key={decision}
                    disabled={
                      blocked ||
                      ((drift || reason === rebuild) && decision !== "archive")
                    }
                    className={decision === "approve" ? "primary" : undefined}
                    onClick={() =>
                      void act(async () => {
                        const recorded = await taskApi.decide(
                          csrf,
                          taskId,
                          review,
                          decision,
                        );
                        if (recorded.status === "APPROVED")
                          setNotice("批准已记录。恢复原任务后才会继续执行。");
                        if (recorded.status === "VERIFICATION_REQUESTED")
                          setNotice("已提交只读核实，请查看独立的观察结果。");
                        await refreshTask();
                      })
                    }
                  >
                    {decisionLabels[decision]}
                  </button>
                ))}
            </div>
          )}
        </article>
      ))}
      <div className="button-row">
        {currentPause && recovery.resumable && (
          <button
            className="primary"
            disabled={blocked}
            onClick={() =>
              void act(async () => {
                const task = await taskApi.resume(csrf, taskId);
                onTask(task);
                setNotice(
                  reason === rebuild
                    ? "服务端已受理恢复审批暂停点。"
                    : "服务端已受理恢复，请查看执行进度。",
                );
              })
            }
          >
            {reason === rebuild ? "恢复审批暂停点" : "恢复原任务"}
          </button>
        )}
        {sessionError ? (
          <button
            disabled={busy || disabled}
            onClick={() =>
              void act(async () => {
                const session = await taskApi.session();
                onSession(session.csrf_token);
                setSessionError(false);
                await refreshTask();
              })
            }
          >
            重新连接会话
          </button>
        ) : (
          <button
            disabled={busy || loading || disabled}
            onClick={() => void act(refreshTask)}
          >
            刷新审批与恢复状态
          </button>
        )}
      </div>
    </section>
  );
}
