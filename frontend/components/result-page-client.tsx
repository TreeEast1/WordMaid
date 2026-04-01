"use client";

import { useEffect, useState } from "react";
import { useSearchParams } from "next/navigation";
import { SectionTitle } from "@/components/section-title";
import { buildDownloadUrl, fetchTaskLogs } from "@/lib/api";

export function ResultPageClient() {
  const searchParams = useSearchParams();
  const documentId = searchParams.get("documentId") || "";
  const [logs, setLogs] = useState<any[]>([]);

  useEffect(() => {
    if (!documentId) {
      return;
    }
    fetchTaskLogs(documentId).then(setLogs).catch(() => setLogs([]));
  }, [documentId]);

  return (
    <div className="container-shell space-y-10 py-12">
      <SectionTitle
        eyebrow="Result"
        title="修复结果已生成"
        description="MVP 输出修复后的 `.docx`、结构化诊断 JSON 与修改日志，便于下载、复核和再次迭代规则。"
      />
      <div className="panel flex flex-wrap gap-3 p-6">
        <a className="btn-primary" href={buildDownloadUrl(documentId, "fixed")}>
          下载修复后文档
        </a>
        <a className="btn-secondary" href={buildDownloadUrl(documentId, "diagnosis")}>
          下载诊断报告
        </a>
        <a className="btn-secondary" href={buildDownloadUrl(documentId, "changes")}>
          下载修改日志
        </a>
      </div>
      <div className="panel p-6">
        <div className="text-lg font-semibold text-slate-950">任务日志</div>
        <div className="mt-4 space-y-3 text-sm text-slate-600">
          {logs.map((log) => (
            <div key={log.id} className="rounded-xl border border-slate-200 px-4 py-3">
              <div className="font-medium text-slate-900">
                {log.type} / {log.status}
              </div>
              <div className="mt-1">{log.created_at}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
