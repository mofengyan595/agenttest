import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router";
import { TaskExecutionReview } from "./TaskExecutionReview";
import { EvidenceBrief } from "./ResultBrief";
import type { TaskReview, TaskRecovery } from "../api/tasks";
import type { RunReport } from "../api/types";

const taskId = "a".repeat(32);
const url = `/api/tasks/${taskId}`;
const review: TaskReview = {
  review_id: "b".repeat(64),
  kind: "VALIDATED_TOOL_PLAN",
  status: "WAITING_APPROVAL",
  version: 1,
  allowed_decisions: ["approve", "reject"],
  operations: [
    {
      step_id: "create",
      method: "POST",
      path: "/parcels",
      operation_id: "createParcel",
      role: null,
    },
  ],
  plan_sha256: "c".repeat(64),
};
const task = { id: taskId, status: "INTERRUPTED", summary: {} };
const recovery: TaskRecovery = {
  status: task.status,
  resumable: false,
  reason: "HUMAN_APPROVAL_REQUIRED",
};
const json = (data: unknown, status = 200) =>
  new Response(JSON.stringify(data), { status });
const button = (name: string) => screen.getByRole("button", { name });

function mount() {
  const onTask = vi.fn();
  const onSession = vi.fn();
  const user = userEvent.setup();
  render(
    <MemoryRouter>
      <TaskExecutionReview
        taskId={taskId}
        taskStatus={task.status}
        csrf="initial"
        onTask={onTask}
        onSession={onSession}
      />
    </MemoryRouter>,
  );
  return { user, onTask, onSession };
}

test("one pending decision is sent and approval exposes a separate resume", async () => {
  let approved = false;
  let settle!: () => void;
  const approval = new Promise<void>((resolve) => {
    settle = resolve;
  });
  const write = vi.fn();
  vi.stubGlobal(
    "fetch",
    vi.fn(async (path: string, options: RequestInit) => {
      if (path === `${url}/reviews`)
        return json(
          approved
            ? {
                reviews: [
                  {
                    ...review,
                    status: "APPROVED",
                    version: 2,
                    allowed_decisions: [],
                  },
                ],
                recovery: { ...recovery, resumable: true, reason: null },
              }
            : { reviews: [review], recovery },
        );
      if (path === `${url}/reviews/${review.review_id}/decision`) {
        write(path, options);
        await approval;
        approved = true;
        return json({ ...review, status: "APPROVED", version: 2 });
      }
      if (path === url) return json(task);
      throw new Error(path);
    }),
  );
  const { user } = mount();
  const approve = await screen.findByRole("button", { name: "批准计划" });
  await user.dblClick(approve);
  expect(write).toHaveBeenCalledTimes(1);
  expect(JSON.parse(write.mock.calls[0][1].body)).toEqual({
    decision: "approve",
    version: 1,
  });
  expect(approve).toBeDisabled();
  expect(
    screen.queryByRole("button", { name: "恢复原任务" }),
  ).not.toBeInTheDocument();
  settle();
  expect(
    await screen.findByRole("button", { name: "恢复原任务" }),
  ).toBeEnabled();
  expect(write).toHaveBeenCalledTimes(1);
});

test("a stale decision refreshes the server state without replaying the mutation", async () => {
  let changed = false;
  const writes = vi.fn();
  vi.stubGlobal(
    "fetch",
    vi.fn(async (path: string) => {
      if (path === `${url}/reviews`)
        return json(
          changed
            ? {
                reviews: [
                  {
                    ...review,
                    status: "REJECTED",
                    version: 2,
                    allowed_decisions: [],
                  },
                ],
                recovery: { ...recovery, reason: null },
              }
            : { reviews: [review], recovery },
        );
      if (path.endsWith("/decision")) {
        writes();
        changed = true;
        return json(
          { detail: { code: "REVIEW_STATE_OR_VERSION_CONFLICT" } },
          409,
        );
      }
      if (path === url) return json(task);
      throw new Error(path);
    }),
  );
  const { user } = mount();
  await user.click(await screen.findByRole("button", { name: "批准计划" }));
  expect(await screen.findByRole("alert")).toHaveTextContent(
    /状态或版本已变化/,
  );
  expect(await screen.findByText("已拒绝", { exact: true })).toBeVisible();
  expect(
    screen.queryByRole("button", { name: "批准计划" }),
  ).not.toBeInTheDocument();
  expect(writes).toHaveBeenCalledTimes(1);
});

test("renewing a session reloads options without replaying any decision", async () => {
  let ready = false;
  const fetch = vi.fn(async (path: string) => {
    if (path === `${url}/reviews`)
      return ready ? json({ reviews: [review], recovery }) : json({}, 401);
    if (path === url) return json(task);
    if (path === "/api/task-session") {
      ready = true;
      return json({ csrf_token: "renewed" });
    }
    throw new Error(path);
  });
  vi.stubGlobal("fetch", fetch);
  const { user, onSession } = mount();
  await user.click(await screen.findByRole("button", { name: "重新连接会话" }));
  expect(onSession).toHaveBeenCalledWith("renewed");
  expect(await screen.findByRole("button", { name: "批准计划" })).toBeEnabled();
  expect(fetch.mock.calls.every((call) => !call[0].endsWith("/decision"))).toBe(
    true,
  );
});

test("an unavailable read only verification does not resolve the original write", async () => {
  vi.stubGlobal(
    "fetch",
    vi.fn(async () =>
      json({
        recovery: {
          ...recovery,
          reason: "DURABLE_WRITE_OUTCOME_REQUIRES_REVIEW",
        },
        reviews: [
          {
            ...review,
            kind: "UNKNOWN_WRITE",
            status: "REVIEW_REQUIRED",
            version: 3,
            allowed_decisions: ["archive"],
            verification: { status: "OBSERVATION_UNAVAILABLE", requests: 0 },
          },
        ],
      }),
    ),
  );
  mount();
  expect(
    await screen.findByText("原写入结果未知", { exact: true }),
  ).toBeVisible();
  expect(screen.getByText("未取得只读核实证据", { exact: true })).toBeVisible();
  expect(button("归档待核实写入")).toBeEnabled();
  expect(
    screen.queryByRole("button", { name: "请求只读核实" }),
  ).not.toBeInTheDocument();
  expect(
    screen.queryByRole("button", { name: "恢复原任务" }),
  ).not.toBeInTheDocument();
});

test("a report with insufficient evidence is never presented as a passing case", () => {
  const run: RunReport = {
    outcome: "NEEDS_REVIEW",
    steps: [],
    scenario_sha256: "",
    contract_sha256: "",
    environment: "fixture",
    target_origin: "http://127.0.0.1",
  };
  render(<EvidenceBrief run={run} />);
  expect(screen.getByText("现有记录不足以确认本场景符合规则。")).toBeVisible();
  expect(screen.queryByText(/本场景符合已有检查规则/)).not.toBeInTheDocument();
});
