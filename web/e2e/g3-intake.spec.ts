import { expect, test, type APIResponse } from "@playwright/test";
import { spawn } from "node:child_process";
import { randomUUID } from "node:crypto";
import { writeFile } from "node:fs/promises";
import { createServer } from "node:net";
import path from "node:path";

test("full OpenAPI upload to native report and cross-path approval in the workspace", async ({ page }, info) => {
  const binary = process.env.AGENTTEST_G1_BINARY;
  test.skip(!binary && !process.env.AGENTTEST_G3_E2E,
    "Requires the native fixture or the dedicated keyless G3 browser profile");
  test.setTimeout(170_000);
  page.setDefaultTimeout(15000);
  const root = path.resolve("..");
  const listener = createServer();
  await new Promise<void>((resolve) => listener.listen(0, "127.0.0.1", resolve));
  const address = listener.address();
  if (!address || typeof address === "string") throw new Error("No loopback port");
  await new Promise<void>((resolve) => listener.close(() => resolve()));
  const origin = `http://127.0.0.1:${address.port}`;
  const workspace = process.env.AGENTTEST_G3_OUTPUT ||
    path.join(".eduwork", `g3-native-${randomUUID()}`);
  const child = spawn(process.env.AGENTTEST_G3_PYTHON || path.join(root, process.platform === "win32"
    ? ".venv/Scripts/python.exe" : ".venv/bin/python"), [
      "-X", "utf8", "scripts/serve_g3_intake_e2e.py", ...(binary ? ["--binary", binary] : []),
      "--data", workspace, "--port", String(address.port),
    ], { cwd: root, windowsHide: true, stdio: ["ignore", "ignore", "pipe"] });
  let errors = "";
  child.stderr?.on("data", (chunk) => { errors = (errors + String(chunk)).slice(-8000); });
  const ended = new Promise<void>((resolve) => child.once("exit", () => resolve()));
  async function ok(response: APIResponse) {
    expect(response.ok(), `${response.status()} ${response.url()} ${(await response.text()).slice(0, 500)}`)
      .toBe(true);
    return response.json();
  }
  const waitPost = (route: string) => page.waitForResponse((response) =>
    response.url() === origin + route && response.request().method() === "POST");
  const button = (name: string) => page.getByRole("button", { name, exact: true });
  const upload = page.getByLabel("接口文档（OpenAPI 3.0 / 3.1，JSON 或 YAML）");
  const checkEnvironment = async (target: string) => {
    await page.getByLabel("隔离测试环境地址").fill(target);
    await page.getByLabel("我确认这是已授权的隔离测试环境").check();
  };
  const save = async () => {
    await page.getByLabel("我已核对所选接口、输入和检查规则，确认用于此隔离测试环境").check();
    const pending = waitPost("/api/project-intake");
    await button("保存并检查接入").click();
    return ok(await pending);
  };

  try {
    await expect.poll(async () => {
      try {
        return (await page.request.get(`${origin}/health`, { timeout: 1000 })).ok();
      } catch {
        return false;
      }
    }, { timeout: 30000 }).toBe(true);
    const fixture = await ok(await page.request.get(`${origin}/api/g3-fixture`));
    const full = await (await page.request.get(`${origin}/api/g3-fixture/document`)).body();
    await page.goto(origin);
    await page.getByLabel("项目名称", { exact: true }).fill("G3 公开版本");
    await upload.setInputFiles({ name: "full-openapi.json", mimeType: "application/json", buffer: full });
    let started = performance.now();
    const listing = waitPost("/api/project-intake/contract-scope");
    await button("读取完整接口目录").click();
    const catalogue = await ok(await listing);
    const catalogueMs = Math.round(performance.now() - started);
    expect(catalogue.source_sha256).toBe(fixture.source_sha256);
    expect(catalogue.operations.length).toBeGreaterThan(100);
    await page.getByLabel("按方法、路径或操作 ID 筛选").fill("GET /info");
    await page.getByRole("checkbox", { name: "GET /info info", exact: true }).check();
    started = performance.now();
    const previewing = waitPost("/api/project-intake/contract-scope");
    await button("预览子契约").click();
    const preview = await ok(await previewing);
    const previewMs = Math.round(performance.now() - started);
    expect(preview.importable).toBe(true);
    await expect(page.getByRole("region", { name: "子契约预览" })
      .getByText("GET /api/v2/info", { exact: true })).toBeVisible();
    await page.screenshot({ path: info.outputPath("contract-scope.png"), fullPage: true });
    await page.setViewportSize({ width: 390, height: 844 });
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(390);
    await page.setViewportSize({ width: 1440, height: 1080 });
    await button("确认接口范围").click();
    await button("读取接口并配置").click();
    await checkEnvironment(fixture.origin);
    await page.getByText("查看或调整输入与检查", { exact: true }).click();
    await page.getByLabel("供任务识别的批准术语（每行一个，可填中英文）")
      .fill("公开版本信息\npublic version information");
    await button("添加响应字段检查").click();
    await page.getByLabel("检查响应字段").last().selectOption("$.version");
    await page.getByLabel("检查方式").last().selectOption("equals");
    await page.getByLabel("预期值", { exact: true }).fill("v2.8.0");
    started = performance.now();
    const project = await save();
    const saveMs = Math.round(performance.now() - started);
    expect(project.ready).toBe(true);
    expect(project.contract_subset).toMatchObject({
      selection: ["GET /info"], subset_sha256: preview.subset_sha256,
      source_sha256: fixture.source_sha256,
    });
    expect(project.generic.operations[0].scope_aliases).toEqual(
      ["公开版本信息", "public version information"]);
    expect((await ok(await page.request.get(`${origin}/api/g3-fixture`))).requests).toEqual([]);
    await page.goto(`${origin}/tasks?project=${project.id}`);
    await page.getByLabel("测试重点（可选）", { exact: true }).fill("检查工作管理服务的公开版本信息");
    const submitting = waitPost("/api/tasks");
    const firstSourceStarted = performance.now();
    await button("开始一轮测试").click();
    const task = await ok(await submitting);
    await expect.poll(async () => (await ok(await page.request.get(
      `${origin}/api/tasks/${task.id}`))).status, { timeout: 35000 }).toBe("FINISHED");
    const completed = await ok(await page.request.get(`${origin}/api/tasks/${task.id}`));
    expect(completed.summary.complete).toBe(true);
    const run = await ok(await page.request.get(
      `${origin}/api/tasks/${task.id}/reports/${completed.summary.cases[0].run_id}`));
    expect(run.outcome).toBe("PASS");
    expect(run.steps).toMatchObject([{ path_template: "/api/v2/info", operation_id: "info" }]);
    expect(run.steps[0].checks).toEqual(expect.arrayContaining([
      expect.objectContaining({ selector: "$.version", kind: "equals", passed: true }),
    ]));
    const observed = await ok(await page.request.get(`${origin}/api/g3-fixture`));
    expect(observed.requests).toMatchObject([{ method: "GET", path: "/api/v2/info", status: 200 }]);
    expect(observed.requests).toHaveLength(1);
    await expect(page.getByRole("heading", { name: "本轮方案执行完成", exact: true })).toBeVisible();
    const firstSourceMs = Math.round(performance.now() - firstSourceStarted);
    await page.screenshot({ path: info.outputPath("native-report.png"), fullPage: true });
    const evidence = {
      sourceBytes: full.length, sourceOperations: catalogue.operations.length,
      sourceSha256: fixture.source_sha256, subsetBytes: Buffer.byteLength(preview.document),
      subsetSha256: preview.subset_sha256, dependencies: preview.dependencies.length,
      catalogueMs, previewMs, saveMs, requests: observed.requests, nativeReport: run.run_id,
    };
    await writeFile(info.outputPath("g3-evidence.json"), JSON.stringify(evidence, null, 2));

    if (process.env.AGENTTEST_R1_E2E) {
      const compact = (record: typeof completed) => ({ task: record.id,
        calls: record.summary.context_usage.model_calls, requests: record.summary.context_usage.requests });
      const saveAsset = async () => {
        const download = page.waitForEvent("download");
        await button("保存测试").click();
        await download;
      };
      await saveAsset();
      await page.goto(`${origin}/tasks?project=${project.id}`);
      await page.getByLabel("测试重点（可选）", { exact: true }).fill("检查工作管理服务的公开版本信息");
      const nextSubmission = waitPost("/api/tasks");
      started = performance.now();
      await button("开始一轮测试").click();
      const second = await ok(await nextSubmission);
      await expect(page.getByRole("heading", { name: "本轮方案执行完成", exact: true })).toBeVisible();
      const secondSourceMs = Math.round(performance.now() - started);
      const completedSecond = await ok(await page.request.get(`${origin}/api/tasks/${second.id}`));
      await saveAsset();

      await page.goto(`${origin}/saved`);
      const assets = page.getByRole("checkbox", { name: "加入批量回归" });
      await expect(assets).toHaveCount(2);
      for (const asset of await assets.all()) await asset.check();
      const posting = waitPost("/api/saved-tests/batch");
      started = performance.now();
      await button("运行所选固定回归（2）").click();
      const batch = await ok(await posting);
      await expect(page.getByRole("heading", { name: "固定回归检查通过" })).toBeVisible();
      const batchMs = Math.round(performance.now() - started);
      const result = await ok(await page.request.get(`${origin}/api/tasks/${batch.id}`));
      expect(result.summary.fixed_counts).toEqual({ passed: 2, failed: 0, blocked: 0, not_run: 0, running: 0 });
      expect(result.summary.context_usage).toMatchObject({model_calls: 0, requests: 2});
      expect(new Set(result.summary.fixed_results.map((entry: {run_id: string}) => entry.run_id)).size).toBe(2);
      expect((await ok(await page.request.get(`${origin}/api/g3-fixture`))).requests).toHaveLength(4);
      await page.getByText("来源、版本和最近结果", { exact: true }).first().click();
      const exported = page.waitForEvent("download");
      await button("下载 pytest 回归包").first().click();
      await (await exported).saveAs(info.outputPath("r1-regression.zip"));
      await writeFile(info.outputPath("r1-evidence.json"), JSON.stringify({
        first: {...compact(completed), ms: firstSourceMs},
        second: {...compact(completedSecond), ms: secondSourceMs},
        fixed: {...compact(result), ms: batchMs, cases: result.summary.fixed_results},
      }, null, 2));
      await page.screenshot({ path: info.outputPath("r1-batch.png"), fullPage: true });
    }

    await page.goto(origin);
    await page.getByLabel("项目名称", { exact: true }).fill("G3 存储租约配置");
    await upload.setInputFiles(path.join(root, "tests/fixtures/g3-storage.openapi.json"));
    await page.getByRole("checkbox", { name: "从完整文档选择接口" }).check();
    await button("读取完整接口目录").click();
    for (const label of [
      "POST /accounts/{account}/leases grantLease",
      "GET /lease-views/{lease} inspectLease",
      "DELETE /leases/{lease} releaseLease",
    ]) await page.getByRole("checkbox", { name: label, exact: true }).check();
    await button("预览子契约").click();
    await button("确认接口范围").click();
    await button("读取接口并配置").click();
    await checkEnvironment(fixture.origin);
    await page.getByLabel(/允许所选接口在此隔离环境/).check();
    await page.getByLabel(/允许受控异常参数测试/).check();
    await page.getByText("配置测试身份（需要登录或 Token 时填写）").click();
    await button("添加测试身份").click();
    await page.getByLabel("身份别名").fill("owner");
    await page.getByLabel("Token 环境变量名").fill("AGENTTEST_TARGET_G3_LEASE_BEARER");
    const configure = async (name: string) => {
      await page.getByRole("checkbox", { name, exact: true }).check();
      const group = page.getByRole("group", { name, exact: true });
      await group.getByText("查看或调整输入与检查").click();
      await group.getByRole("combobox", { name: "执行身份", exact: true }).selectOption("owner");
      return group;
    };
    const create = await configure("POST /gateway/accounts/{account}/leases");
    await create.getByLabel("输入值：account", { exact: true }).fill("team-a");
    for (const route of ["GET /queries/v2/lease-views/{lease}", "DELETE /gateway/leases/{lease}"]) {
      const childOperation = await configure(route);
      await childOperation.getByLabel("输入来源").selectOption("grantLease");
      await childOperation.getByRole("combobox", { name: "从响应中选择字段" }).selectOption("$.key");
      if (route.startsWith("GET"))
        await childOperation.getByLabel("本次创建的资源删除后回读状态（可选）").selectOption("410");
    }
    await page.getByLabel(/批准的同资源缺失回读/).selectOption("inspectLease");
    await page.getByLabel("删除的业务语义").selectOption("soft_delete");
    const leased = await save();
    expect(leased.ready).toBe(true);
    expect(leased.generic.resource_lifecycles).toMatchObject([{
      create_operation: "grantLease", delete_operation: "releaseLease",
      read_operation: "inspectLease", path_parameter: "lease", id_selector: "$.key",
      deletion_semantics: "soft_delete",
    }]);
    await writeFile(info.outputPath("g3-evidence.json"), JSON.stringify({
      ...evidence, lifecycle: leased.generic.resource_lifecycles,
    }, null, 2));
  } catch (e) {
    await info.attach("fixture-diagnostic", { body: errors, contentType: "text/plain" });
    throw e;
  } finally {
    if (child.exitCode === null) {
      await page.request.post(`${origin}/api/g3-fixture/stop`, { timeout: 2000 }).catch(() => undefined);
      await Promise.race([ended, new Promise<void>((resolve) => setTimeout(resolve, 3500))]);
      if (child.exitCode === null) child.kill();
      await ended;
    }
  }
});
