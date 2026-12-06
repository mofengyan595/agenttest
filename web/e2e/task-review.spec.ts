import { expect, test } from "@playwright/test";
import { spawn } from "node:child_process";
import { createServer } from "node:net";
import { createHash, randomUUID } from "node:crypto";
import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";

test("approval, original-task recovery and unknown-write review use the real task API", async ({
  page,
  browser,
}, info) => {
  test.skip(
    process.env.AGENTTEST_W1_E2E !== "1",
    "Requires the existing Deep Agents extra and a local build",
  );
  test.setTimeout(240_000);
  page.setDefaultTimeout(15_000);
  const root = path.resolve("..");
  const reservation = createServer();
  await new Promise<void>((resolve) =>
    reservation.listen(0, "127.0.0.1", resolve),
  );
  const address = reservation.address();
  if (!address || typeof address === "string")
    throw new Error("No fixture port");
  const origin = `http://127.0.0.1:${address.port}`;
  await new Promise<void>((resolve, reject) =>
    reservation.close((error) => (error ? reject(error) : resolve())),
  );
  const child = spawn(
    process.env.AGENTTEST_W1_PYTHON || path.join(
      root,
      process.platform === "win32"
        ? ".venv/Scripts/python.exe"
        : ".venv/bin/python",
    ),
    [
      "-X",
      "utf8",
      "scripts/serve_review_e2e.py",
      "--port",
      String(address.port),
      "--data",
      path.resolve(root, process.env.AGENTTEST_W1_OUTPUT || "runs", `w1-e2e-${randomUUID()}`),
    ],
    {
      cwd: root,
      windowsHide: true,
      stdio: ["ignore", "ignore", "pipe"],
      env: {
        ...process.env,
        AGENTTEST_PROJECTS_FILE: "",
        LANGSMITH_TRACING: "false",
        LANGCHAIN_TRACING_V2: "false",
      },
    },
  );
  let log = "";
  child.stderr?.on("data", (value) => {
    log = (log + String(value)).slice(-6000);
  });
  const request = page.request;
  const panel = page.getByRole("region", { name: "任务执行审批与恢复" });
  const button = (name: string) =>
    panel.getByRole("button", { name, exact: true });
  const get = async (route: string) => {
    const response = await request.get(origin + route);
    expect(response.ok(), route).toBeTruthy();
    return response.json();
  };
  const post = (route: string, data: unknown, token?: string) =>
    request.post(origin + route, {
      data,
      headers: { origin, ...(token ? { "x-agenttest-csrf": token } : {}) },
    });
  const evidence = (task?: string) =>
    get(`/api/w1-fixture/evidence${task ? `?task_id=${task}` : ""}`);
  const reviewSnapshot = (task: string) => get(`/api/tasks/${task}/reviews`);
  const decisionPath = (task: string, review: string) =>
    `/api/tasks/${task}/reviews/${review}/decision`;
  const switchMode = async (value: string) =>
    expect(
      (await post(`/api/w1-fixture/control?mode=${value}`, {})).ok(),
    ).toBeTruthy();
  const clickAndObserve = async (name: string, route: string, status = 200) => {
    const sent = page.waitForResponse(
      (r) => r.url() === origin + route && r.request().method() === "POST",
    );
    await button(name).click();
    const response = await sent;
    expect(response.status()).toBe(status);
    return response.json();
  };
  const captured: Record<string, unknown> = {};
  const screenshot = async (name: string) => {
    const file = info.outputPath(`${name}.png`);
    await page.screenshot({ path: file });
    await info.attach(name, { path: file, contentType: "image/png" });
  };

  try {
    await expect
      .poll(
        async () => {
          try {
            return (
              await request.get(`${origin}/health`, { timeout: 1500 })
            ).ok();
          } catch {
            return false;
          }
        },
        { timeout: 30000 },
      )
      .toBeTruthy();
    const fixture = await evidence();
    const submit = async (mode: string) => {
      await switchMode(mode);
      await page.goto(`${origin}/tasks?project=${fixture.project}`);
      await expect(page.getByLabel("选择项目", { exact: true })).toHaveValue(
        fixture.project,
      );
      await page
        .getByLabel("测试重点（可选）", { exact: true })
        .fill(fixture.task);
      const submitted = page.waitForResponse(
        (r) =>
          r.url() === `${origin}/api/tasks` && r.request().method() === "POST",
      );
      await page
        .getByRole("button", { name: "开始一轮测试", exact: true })
        .click();
      const result = await submitted;
      expect(result.status()).toBe(202);
      const task = (await result.json()).id as string;
      await expect(button("批准计划")).toBeVisible({ timeout: 30000 });
      const {
        reviews: [review],
        recovery,
      } = await reviewSnapshot(task);
      expect(review.status).toBe("WAITING_APPROVAL");
      expect(recovery.resumable).toBe(false);
      expect((await evidence(task)).ledger).toEqual([]);
      return { task, review };
    };

    const known = await submit("known");
    const approve = decisionPath(known.task, known.review.review_id);
    const resume = `/api/tasks/${known.task}/resume`;
    expect((await evidence()).sequence).toEqual([]);
    const csrf = (await get("/api/task-session")).csrf_token as string;
    expect(
      (await post(approve, { decision: "approve", version: 1 })).status(),
    ).toBe(403);
    expect(
      (await post(approve, { decision: "approve", version: 2 }, csrf)).status(),
    ).toBe(409);
    expect((await post(resume, {}, csrf)).status()).toBe(409);
    const stranger = await browser.newContext();
    try {
      const otherCsrf = (
        await (await stranger.request.get(`${origin}/api/task-session`)).json()
      ).csrf_token;
      expect(
        (
          await stranger.request.get(
            `${origin}/api/tasks/${known.task}/reviews`,
          )
        ).status(),
      ).toBe(404);
      expect(
        (
          await stranger.request.post(origin + approve, {
            headers: { origin, "x-agenttest-csrf": otherCsrf },
            data: { decision: "approve", version: 1 },
          })
        ).status(),
      ).toBe(404);
    } finally {
      await stranger.close();
    }
    expect(
      known.review.operations.map((step: { method: string }) => step.method),
    ).toEqual(["POST", "DELETE", "GET"]);
    await expect(
      panel.getByText("POST /parcels", { exact: true }),
    ).toBeVisible();
    expect(JSON.stringify(known.review.operations)).not.toMatch(
      /"body"|"headers"|"credentials"/,
    );
    await screenshot("awaiting-review");

    const approved = await clickAndObserve("批准计划", approve);
    expect(approved.plan_sha256).toBe(known.review.plan_sha256);
    expect(approved.thread_id).toBe(known.task);
    const racing = await Promise.all([
      post(approve, { decision: "approve", version: 1 }, csrf),
      post(approve, { decision: "reject", version: 1 }, csrf),
    ]);
    expect(racing.map((r) => r.status())).toEqual([200, 409]);
    expect(
      (await reviewSnapshot(known.task)).reviews[0].decisions,
    ).toHaveLength(1);
    expect((await evidence()).sequence).toEqual([]);
    await expect(button("恢复原任务")).toBeVisible();
    await clickAndObserve("恢复原任务", resume);
    await expect
      .poll(async () => (await evidence(known.task)).ledger[0]?.phase)
      .toBe("RESPONSE_RECORDED");
    await expect(button("恢复原任务")).toBeEnabled({ timeout: 30000 });
    const pause = await evidence(known.task);
    expect(pause.sequence.map((r: { method: string }) => r.method)).toEqual([
      "POST",
    ]);
    expect(pause.ledger.map((row: { phase: string }) => row.phase)).toEqual([
      "RESPONSE_RECORDED",
    ]);
    await clickAndObserve("恢复原任务", resume);
    await expect
      .poll(async () => (await get(`/api/tasks/${known.task}`)).status, {
        timeout: 30000,
      })
      .toBe("FINISHED");
    await expect(page).toHaveURL(new RegExp(`task=${known.task}`));
    const recovered = await evidence(known.task);
    expect(recovered.calls.design).toBe(pause.calls.design);
    expect(recovered.remaining).toBe(0);
    expect(recovered.sequence.map((r: { method: string }) => r.method)).toEqual(
      ["POST", "DELETE", "GET"],
    );
    expect(recovered.ledger.map((row: { phase: string }) => row.phase)).toEqual(
      Array(3).fill("EVIDENCE_COMMITTED"),
    );
    expect(recovered.ledger[0].identity).toEqual(pause.ledger[0].identity);
    expect(recovered.ledger[0].run_id).toBe(pause.ledger[0].run_id);
    expect(
      new Set(
        recovered.ledger.map(
          (r: { identity: { plan_sha256: string } }) => r.identity.plan_sha256,
        ),
      ).size,
    ).toBe(1);
    expect(
      createHash("sha256")
        .update(JSON.stringify([recovered.ledger[0].identity.plan_sha256]))
        .digest("hex"),
    ).toBe(approved.plan_sha256);
    expect((await reviewSnapshot(known.task)).reviews[0].checkpoint_id).toBe(
      known.review.checkpoint_id,
    );
    await expect(
      page.getByRole("link", { name: "查看详细记录", exact: true }).first(),
    ).toBeVisible();
    const report = `/api/tasks/${known.task}/reports/${recovered.ledger[0].run_id}`;
    expect((await get(report)).outcome).toBe("PASS");
    expect(
      (
        await request.get(`${origin}/api/runs/${recovered.ledger[0].run_id}`)
      ).status(),
    ).toBe(404);
    await page
      .getByRole("link", { name: "查看详细记录", exact: true })
      .first()
      .click();
    await expect(
      page.getByRole("heading", { name: "运行记录", exact: true }),
    ).toBeVisible();
    captured.approval = {
      task: known.task,
      approval: approved.plan_sha256,
      pause,
      recovered,
    };

    const rejected = await submit("normal");
    await clickAndObserve(
      "拒绝计划",
      decisionPath(rejected.task, rejected.review.review_id),
    );
    await expect(panel.getByText("已拒绝", { exact: true })).toBeVisible();
    expect((await get(`/api/tasks/${rejected.task}`)).status).toBe(
      "NEEDS_REVIEW",
    );
    await expect(button("恢复原任务")).toHaveCount(0);
    expect((await evidence(rejected.task)).sequence).toEqual(
      recovered.sequence,
    );
    captured.rejection = {
      task: rejected.task,
      review: (await reviewSnapshot(rejected.task)).reviews[0],
      evidence: await evidence(rejected.task),
    };

    const unknown = await submit("unknown");
    await clickAndObserve(
      "批准计划",
      decisionPath(unknown.task, unknown.review.review_id),
    );
    await expect(button("恢复原任务")).toBeVisible();
    await clickAndObserve("恢复原任务", `/api/tasks/${unknown.task}/resume`);
    await expect(
      panel.getByText("原写入结果未知", { exact: true }),
    ).toBeVisible({ timeout: 30000 });
    await expect(button("恢复原任务")).toHaveCount(0);
    const beforeProbe = await evidence(unknown.task);
    expect(beforeProbe.ledger.map((r: { phase: string }) => r.phase)).toEqual([
      "EVIDENCE_COMMITTED",
      "DISPATCHED",
    ]);
    const unknownReview = (await reviewSnapshot(unknown.task)).reviews.find(
      (r: { kind: string }) => r.kind === "UNKNOWN_WRITE",
    );
    expect(unknownReview.allowed_decisions).toEqual([
      "archive",
      "request_verification",
    ]);
    const unknownResume = await post(
      `/api/tasks/${unknown.task}/resume`,
      {},
      csrf,
    );
    expect(unknownResume.status()).toBe(409);
    expect((await evidence()).sequence).toEqual(beforeProbe.sequence);
    await clickAndObserve(
      "请求只读核实",
      decisionPath(unknown.task, unknownReview.review_id),
    );
    await expect(
      panel.getByText("观察到原资源已不存在", { exact: true }),
    ).toBeVisible({ timeout: 30000 });
    await expect(
      panel.getByText("原写入结果未知", { exact: true }),
    ).toBeVisible();
    const afterProbe = await evidence(unknown.task);
    expect(afterProbe.sequence.slice(beforeProbe.sequence.length)).toEqual([
      {
        method: "GET",
        path: beforeProbe.sequence.at(-1).path,
        status: 404,
      },
    ]);
    expect(afterProbe.ledger[1].phase).toBe("DISPATCHED");
    expect(afterProbe.ledger[2].phase).toBe("EVIDENCE_COMMITTED");
    const verificationReport = `/api/tasks/${unknown.task}/reports/${afterProbe.ledger[2].run_id}`;
    const observationReport = await get(verificationReport);
    expect(observationReport.outcome).toBe("NEEDS_REVIEW");
    expect(observationReport.reason).toBe("RECOVERY_OBSERVATION_ONLY");
    expect(observationReport.steps.map((step: { outcome: string }) => step.outcome)).toEqual(["PASS"]);
    await expect(
      panel.getByRole("link", { name: "查看只读核实报告" }),
    ).toHaveAttribute(
      "href",
      `/runs/${afterProbe.ledger[2].run_id}?task=${unknown.task}`,
    );
    await expect(button("归档待核实写入")).toBeEnabled();
    await screenshot("separate-unknown-and-observation");
    await page.setViewportSize({ width: 390, height: 844 });
    await expect
      .poll(() => page.evaluate(() => document.documentElement.scrollWidth))
      .toBeLessThanOrEqual(390);
    await panel
      .getByText("原写入结果未知", { exact: true })
      .scrollIntoViewIfNeeded();
    await screenshot("mobile-unknown-review");
    await page.setViewportSize({ width: 1440, height: 1080 });
    await clickAndObserve(
      "归档待核实写入",
      decisionPath(unknown.task, unknownReview.review_id),
    );
    await expect(panel.getByText("已归档", { exact: true })).toBeVisible();
    expect((await evidence()).sequence).toEqual(afterProbe.sequence);
    captured.unknown = {
      task: unknown.task,
      beforeProbe,
      afterProbe,
      reviews: (await reviewSnapshot(unknown.task)).reviews,
    };

    const drift = await submit("normal");
    await switchMode("drift");
    await clickAndObserve(
      "批准计划",
      decisionPath(drift.task, drift.review.review_id),
      409,
    );
    await expect(panel.getByRole("alert")).toContainText(/版本|部署/);
    await expect(button("恢复原任务")).toHaveCount(0);
    expect(
      (await post(`/api/tasks/${drift.task}/resume`, {}, csrf)).status(),
    ).toBe(409);
    expect((await evidence(drift.task)).ledger).toEqual([]);
    expect((await evidence()).sequence).toEqual(afterProbe.sequence);
    captured.drift = {
      task: drift.task,
      recovery: (await reviewSnapshot(drift.task)).recovery,
    };

    const competing = await submit("normal");
    const decisions = await Promise.all(
      ["approve", "reject"].map((decision) =>
        post(
          decisionPath(competing.task, competing.review.review_id),
          { decision, version: 1 },
          csrf,
        ),
      ),
    );
    expect(decisions.map((r) => r.status()).sort()).toEqual([200, 409]);
    const settled = (await reviewSnapshot(competing.task)).reviews[0];
    expect(settled.decisions).toHaveLength(1);
    expect((await evidence(competing.task)).ledger).toEqual([]);
    expect((await evidence()).sequence).toEqual(afterProbe.sequence);
    captured.concurrent = {
      statuses: decisions.map((r) => r.status()),
      review: settled,
    };

    await mkdir(info.outputDir, { recursive: true });
    const audit = info.outputPath("ledger-and-target-sequences.json");
    await writeFile(audit, JSON.stringify(captured, null, 2), "utf8");
    await info.attach("ledger-and-target-sequences", {
      path: audit,
      contentType: "application/json",
    });
  } catch (error) {
    await info.attach("fixture-server-log", {
      body: log,
      contentType: "text/plain",
    });
    throw error;
  } finally {
    if (child.exitCode === null) {
      const finished = new Promise<void>((resolve) =>
        child.once("exit", () => resolve()),
      );
      child.kill();
      await finished;
    }
  }
});
