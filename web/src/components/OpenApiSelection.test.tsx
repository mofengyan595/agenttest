import { cleanup, render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, expect, test, vi } from "vitest";
import { OpenApiSelection } from "./OpenApiSelection";

const op = { key: "GET /health", method: "GET", path: "/health", effective_path: "/api/health",
  operation_id: "health", summary: "Health check", source: "#/paths/~1health/get", issue: null };
const source = "a".repeat(64);

afterEach(() => { cleanup(); vi.unstubAllGlobals(); });

function mount(importable: boolean) {
  const confirmed = vi.fn();
  const invalidated = vi.fn();
  vi.stubGlobal("fetch", vi.fn(async (_url, request) => {
    const payload = JSON.parse(request.body);
    const view = { source_sha256: source, operations: [op] };
    return Response.json(payload.selection ? {
      ...view, subset_sha256: "b".repeat(64), selection: [op.key], source_operations: 1,
      dependencies: ["#/components/schemas/Health"], importable,
      document: importable ? "{}" : null,
      unresolved: importable ? [] : [{ source: "#/components/schemas/Missing",
        code: "OPENAPI_UNRESOLVED_LOCAL_REFERENCE" }],
    } : { ...view, issues: [] });
  }));
  render(<OpenApiSelection document="original" csrf="local" disabled={false}
    onConfirm={confirmed} onInvalidate={invalidated} />);
  return { confirmed, invalidated };
}

async function preview() {
  const user = userEvent.setup();
  await user.click(screen.getByRole("button", { name: "读取完整接口目录" }));
  const choice = await screen.findByRole("checkbox", { name: "GET /health health" });
  await user.click(choice);
  await user.click(screen.getByRole("button", { name: "预览子契约" }));
  return { user, choice, panel: await screen.findByRole("region", { name: "子契约预览" }) };
}

test("scope confirmation is explicit and changing the selection invalidates it", async () => {
  const { confirmed, invalidated } = mount(true);
  const { user, choice, panel } = await preview();
  expect(confirmed).not.toHaveBeenCalled();
  expect(within(panel).getByText("GET /api/health")).toBeVisible();
  await user.click(within(panel).getByRole("button", { name: "确认接口范围" }));
  expect(confirmed).toHaveBeenCalledWith(expect.objectContaining({ selection: [op.key] }));
  await user.click(choice);
  expect(invalidated).toHaveBeenCalledTimes(2);
  expect(screen.queryByRole("region", { name: "子契约预览" })).not.toBeInTheDocument();
  expect(screen.getByRole("button", { name: "预览子契约" })).toBeDisabled();
});

test("an unresolved dependency is visible and prevents range confirmation", async () => {
  const { confirmed } = mount(false);
  const { panel } = await preview();
  expect(within(panel).getByText(/找不到该本地引用/)).toBeVisible();
  expect(within(panel).getByRole("button", { name: "确认接口范围" })).toBeDisabled();
  expect(confirmed).not.toHaveBeenCalled();
});
