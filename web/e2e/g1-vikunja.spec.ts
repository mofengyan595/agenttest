import { expect, test, type APIResponse } from "@playwright/test";
import { spawn } from "node:child_process";
import { randomUUID } from "node:crypto";
import { createServer } from "node:net";
import path from "node:path";

test("G1 freezes an upstream Vikunja development schedule and uses normal product entry", async ({
  page,
}, info) => {
  const binary = process.env.AGENTTEST_G1_BINARY;
  test.skip(
    !binary,
    "Requires the pinned upstream Vikunja executable and the Deep Agents extra",
  );
  test.setTimeout(420_000);
  page.setDefaultTimeout(15000);
  const root = path.resolve("..");
  const data =
    process.env.AGENTTEST_G1_OUTPUT || path.join("runs", `g1-${randomUUID()}`);
  const server = process.env.AGENTTEST_G2_REPLAY === "1"
    ? "scripts/serve_g2_g1_replay.py"
    : "scripts/serve_g1_eval.py";
  const listener = createServer();
  await new Promise<void>((resolve) =>
    listener.listen(0, "127.0.0.1", resolve),
  );
  const address = listener.address();
  if (!address || typeof address === "string")
    throw new Error("Missing local runner port");
  await new Promise<void>((resolve, reject) =>
    listener.close((error) => (error ? reject(error) : resolve())),
  );
  const origin = `http://127.0.0.1:${address.port}`;
  const child = spawn(
    path.join(
      root,
      process.platform === "win32"
        ? ".venv/Scripts/python.exe"
        : ".venv/bin/python",
    ),
    [
      "-X",
      "utf8",
      server,
      "--binary",
      binary!,
      "--data",
      data,
      "--port",
      String(address.port),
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
  let errors = "";
  child.stderr?.on("data", (value) => {
    errors = (errors + String(value)).slice(-8000);
  });
  const ended = new Promise<void>((resolve) =>
    child.once("exit", () => resolve()),
  );
  const get = (route: string) => page.request.get(origin + route);
  const parse = async (pending: Promise<APIResponse>) => {
    const response = await pending;
    expect(response.ok(), `${response.status()} ${response.url()}`).toBe(true);
    return response.json();
  };
  let csrf = "";
  const post = (route: string, payload: unknown = {}) =>
    page.request.post(origin + route, {
      data: payload,
      headers: { origin, "x-agenttest-csrf": csrf },
    });
  const terminal = ["FINISHED", "INTERRUPTED", "NEEDS_REVIEW", "CANCELLED"];
  try {
    await expect
      .poll(
        async () => {
          try {
            return (await page.request.get(`${origin}/health`, { timeout: 1500 })).ok();
          } catch {
            return false;
          }
        },
        { timeout: 30000 },
      )
      .toBe(true);
    csrf = (await parse(get("/api/task-session"))).csrf_token;
    const setup = await parse(get("/api/g1-fixture/intake"));
    const project = await parse(post("/api/project-intake", setup));
    expect(project.ready).toBe(true);
    const { positions } = await parse(
      post(`/api/g1-fixture/freeze?project=${project.id}`),
    );
    for (const [label, variant] of [
      ["C701", "control"],
      ["C702", "control"],
      ["C703", "control"],
      ["C704", "control"],
      ["C705", "control"],
      ["C705", "fault"],
      ["C706", "control"],
    ]) {
      await parse(
        post(`/api/g1-fixture/prepare?case=${label}&variant=${variant}`),
      );
      let task: string;
      if (label === "C704") {
        await page.goto(`${origin}/tasks?project=${project.id}`);
        await expect(page.getByLabel("选择项目", { exact: true })).toHaveValue(
          project.id,
        );
        await page
          .getByLabel("测试重点（可选）", { exact: true })
          .fill(positions[label]);
        const submit = page.waitForResponse(
          (r) =>
            r.url() === `${origin}/api/tasks` &&
            r.request().method() === "POST",
        );
        await page
          .getByRole("button", { name: "开始一轮测试", exact: true })
          .click();
        task = (await parse(submit)).id;
      } else {
        task = (
          await parse(
            post("/api/tasks", {
              project_id: project.id,
              user_task: positions[label],
              submission_id: randomUUID().replaceAll("-", ""),
            }),
          )
        ).id;
      }
      const taskRoute = `/api/tasks/${task}`;
      const stop = async () =>
        expect
          .poll(
            async () => terminal.includes((await parse(get(taskRoute))).status),
            { timeout: 35000 },
          )
          .toBe(true);
      await stop();
      const { reviews } = await parse(get(`${taskRoute}/reviews`));
      const approval = reviews.find(
        (r: { status: string }) => r.status === "WAITING_APPROVAL",
      );
      if (approval) {
        expect(["C703", "C704"]).toContain(label);
        expect((await parse(get("/api/g1-fixture/current"))).requests).toBe(0);
        if (label === "C704") {
          const panel = page.getByRole("region", {
            name: "任务执行审批与恢复",
          });
          await expect(
            panel.getByText("POST /api/v2/projects/{project}/tasks", {
              exact: true,
            }),
          ).toBeVisible();
          await page.screenshot({
            path: info.outputPath("lifecycle-awaiting-review.png"),
            fullPage: true,
          });
          await panel
            .getByRole("button", { name: "批准计划", exact: true })
            .click();
          const resume = panel.getByRole("button", {
            name: "恢复原任务",
            exact: true,
          });
          await expect(resume).toBeEnabled();
          expect((await parse(get("/api/g1-fixture/current"))).requests).toBe(
            0,
          );
          const accepted = page.waitForResponse(
            (r) =>
              r.url() === origin + taskRoute + "/resume" &&
              r.request().method() === "POST",
          );
          await resume.click();
          expect((await parse(accepted)).id).toBe(task);
        } else {
          await parse(
            post(`${taskRoute}/reviews/${approval.review_id}/decision`, {
              decision: "approve",
              version: approval.version,
            }),
          );
          await expect
            .poll(async () => (await parse(get(`${taskRoute}/recovery`))).resumable)
            .toBe(true);
          await parse(post(`${taskRoute}/resume`));
        }
        await stop();
      }
      const observation = await parse(
        post(`/api/g1-fixture/observe?task=${task}`),
      );
      console.log(
        label,
        variant,
        observation.result.classification,
        observation.result.http_requests,
        observation.design_records.map(
          (r: { code?: string; reason?: string }) => r.code || r.reason,
        ),
      );
      if (label === "C704") {
        await page.goto(`${origin}/tasks?task=${task}`);
        await expect(
          page.getByRole("heading", {
            name: "执行过程与测试结论",
            exact: true,
          }),
        ).toBeVisible();
        await expect(
          page.getByText("正在读取本轮结果…", { exact: true }),
        ).toHaveCount(0);
        await page.screenshot({
          path: info.outputPath("lifecycle-product-result.png"),
          fullPage: true,
        });
      }
    }
    const result = await parse(post("/api/g1-fixture/seal"));
    expect(result.product_observations).toHaveLength(7);
    expect(result.real_model_calls).toBe(0);
    expect(result.independent_review).toBe(false);
  } catch (error) {
    await info.attach("g1-server-diagnostic", {
      body: errors,
      contentType: "text/plain",
    });
    throw error;
  } finally {
    if (child.exitCode === null) {
      await post("/api/g1-fixture/stop").catch(() => undefined);
      await Promise.race([
        ended,
        new Promise<void>((resolve) => setTimeout(resolve, 5000)),
      ]);
      if (child.exitCode === null) child.kill();
      await ended;
    }
  }
});
