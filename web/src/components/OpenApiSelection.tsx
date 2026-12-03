import { useEffect, useRef, useState } from "react";
import { intakeApi, type ContractCatalogue, type ContractSubset } from "../api/tasks";
import { Notice } from "./ui";

const PAGE_SIZE = 20;
const MAX_SELECTED = 100;
const descriptions: Record<string, string> = {
  OPENAPI_LOCAL_REFERENCE_REQUIRED: "引用必须是文档内的本地指针，递归引用当前无法执行。",
  OPENAPI_UNRESOLVED_LOCAL_REFERENCE: "找不到该本地引用。",
  OPENAPI_SUBSET_DEPENDENCY_OUTSIDE_SELECTION: "依赖指向选中范围之外。",
  OPENAPI_SUBSET_LINK_OPERATION_OUTSIDE_SELECTION: "响应链接指向未选中的操作。",
  OPENAPI_SUBSET_AMBIGUOUS_SERVER_PREFIX: "文档为同一操作设置了多个不同的服务前缀。",
  OPENAPI_SUBSET_UNSUPPORTED_SERVER: "服务前缀需要固定的本地路径。",
  OPENAPI_REFERENCE_EXPANSION_EXCEEDS_LIMIT: "展开选中接口的引用会超过限制，请缩小范围。",
  OPENAPI_CONTRACT_NESTING_OR_EXPANSION_EXCEEDS_LIMIT: "选中范围展开后超过处理限制。",
};

export function OpenApiSelection({ document, csrf, disabled, onConfirm, onInvalidate }: {
  document: string;
  csrf: string;
  disabled: boolean;
  onConfirm: (subset: ContractSubset) => void;
  onInvalidate: () => void;
}) {
  const [catalogue, setCatalogue] = useState<ContractCatalogue | null>(null);
  const [selection, setSelection] = useState<string[]>([]);
  const [preview, setPreview] = useState<ContractSubset | null>(null);
  const [confirmed, setConfirmed] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  const [page, setPage] = useState(0);
  const revision = useRef(0);
  useEffect(() => () => { revision.current++; }, []);

  async function read() {
    const current = ++revision.current;
    setBusy(true);
    setError("");
    try {
      const result = await intakeApi.contractCatalogue(csrf, document);
      if (current === revision.current) setCatalogue(result);
    } catch (e) {
      if (current === revision.current) setError(e instanceof Error ? e.message : "无法读取接口目录。");
    } finally {
      if (current === revision.current) setBusy(false);
    }
  }
  async function inspect() {
    const current = ++revision.current;
    setBusy(true);
    setPreview(null);
    setError("");
    try {
      const result = await intakeApi.contractSubset(csrf, document, selection);
      if (current === revision.current && result.source_sha256 === catalogue?.source_sha256)
        setPreview(result);
    } catch (e) {
      if (current === revision.current) setError(e instanceof Error ? e.message : "无法生成子契约。");
    } finally {
      if (current === revision.current) setBusy(false);
    }
  }

  const filtered = (catalogue?.operations || []).filter((op) =>
    [op.key, op.effective_path, op.operation_id, op.summary].some((value) =>
      value?.toLowerCase().includes(query.trim().toLowerCase())));
  return <fieldset disabled={disabled || busy} className="configuration-details contract-selection">
    <legend>选择文档中的接口</legend>
    {!catalogue ? <button type="button" onClick={() => void read()}>读取完整接口目录</button> : <>
      <label>按方法、路径或操作 ID 筛选
        <input value={query} onChange={(event) => { setQuery(event.target.value); setPage(0); }} />
      </label>
      <p role="status">目录 {catalogue.operations.length} 个操作，已选择 {selection.length} 个。</p>
      <ul className="rule-list">
        {filtered.slice(page * PAGE_SIZE, (page + 1) * PAGE_SIZE).map((op) => <li key={op.key}>
          <label className="task-option">
            <input type="checkbox" checked={selection.includes(op.key)}
              disabled={!!op.issue || selection.length >= MAX_SELECTED && !selection.includes(op.key)}
              onChange={(event) => {
                setSelection(event.target.checked
                  ? [...selection, op.key] : selection.filter((key) => key !== op.key));
                setPreview(null);
                setConfirmed(false);
                onInvalidate();
              }} />
            <span><code>{op.key}</code> {op.operation_id}</span>
          </label>
          {op.issue && <small>{descriptions[op.issue] || op.issue}</small>}
        </li>)}
      </ul>
      {filtered.length === 0 && <p>没有匹配的接口。</p>}
      {filtered.length > PAGE_SIZE && <div className="button-row">
        <button type="button" disabled={!page} onClick={() => setPage(page - 1)}>上一页</button>
        <button type="button" disabled={(page + 1) * PAGE_SIZE >= filtered.length}
          onClick={() => setPage(page + 1)}>下一页</button>
      </div>}
      {!!catalogue.issues.length && <details>
        <summary>目录中无法读取的路径（{catalogue.issues.length}）</summary>
        <ul>{catalogue.issues.map(({ source, code }) => <li key={source}>{source} · {code}</li>)}</ul>
      </details>}
      <button type="button" disabled={!selection.length || confirmed}
        onClick={() => void inspect()}>预览子契约</button>
    </>}
    {busy && <p role="status">正在处理接口文档…</p>}
    {error && <Notice error>{error}</Notice>}
    {preview && <section aria-label="子契约预览">
      <p>已选 {preview.operations.length} 个操作，保留 {preview.dependencies.length} 项本地引用。</p>
      <ul>{preview.operations.map((op) =>
        <li key={op.key}><code>{op.method} {op.effective_path || op.path}</code> · {op.source}</li>)}</ul>
      {preview.unresolved.length > 0 && <Notice error>
        选中范围暂不能接入。
        <ul>{preview.unresolved.map(({ source, code }) =>
          <li key={source}>{source} · {descriptions[code] || code}</li>)}</ul>
      </Notice>}
      <details>
        <summary>文档摘要与引用</summary>
        <p>原文 <code>{preview.source_sha256}</code></p>
        <p>子契约 <code>{preview.subset_sha256}</code></p>
        <ul>{preview.dependencies.map((ref) => <li key={ref}><code>{ref}</code></li>)}</ul>
      </details>
      <button type="button" disabled={confirmed || !preview.importable} onClick={() => {
        setConfirmed(true);
        onConfirm(preview);
      }}>{confirmed ? "接口范围已确认" : "确认接口范围"}</button>
    </section>}
  </fieldset>;
}
