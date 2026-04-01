"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { IssueTable } from "@/components/issue-table";
import { SectionTitle } from "@/components/section-title";
import { diagnoseDocument, repairDocument } from "@/lib/api";

export function DiagnosisPageClient() {
  const searchParams = useSearchParams();
  const router = useRouter();
  const documentId = searchParams.get("documentId") || "";
  const templateId = searchParams.get("templateId") || "";
  const [data, setData] = useState<any | null>(null);
  const [message, setMessage] = useState("正在加载诊断结果...");
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    if (!documentId) {
      setMessage("缺少 documentId。");
      return;
    }
    diagnoseDocument(documentId, templateId || null)
      .then((result) => {
        setData(result);
        setMessage("");
      })
      .catch((error) => setMessage(error instanceof Error ? error.message : "诊断失败"));
  }, [documentId, templateId]);

  async function handleRepair() {
    setSubmitting(true);
    try {
      await repairDocument(documentId, templateId || null);
      router.push(`/result?documentId=${documentId}`);
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "修复失败");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div className="container-shell space-y-10 py-12">
      <SectionTitle
        eyebrow="Diagnosis"
        title="格式体检结果"
        description="诊断先行，修复后执行。系统会统计问题数量、严重等级与具体位置，并给出建议修复动作。"
      />
      {message ? <div className="panel p-6 text-sm text-slate-600">{message}</div> : null}
      {data ? (
        <>
          <div className="grid gap-4 md:grid-cols-4">
            <div className="panel p-5">
              <div className="text-sm text-slate-500">总问题数</div>
              <div className="mt-2 text-3xl font-semibold text-slate-950">{data.summary.total_issues}</div>
            </div>
            {Object.entries(data.summary.severity).map(([key, value]) => (
              <div key={key} className="panel p-5">
                <div className="text-sm text-slate-500">{key}</div>
                <div className="mt-2 text-3xl font-semibold text-slate-950">{String(value)}</div>
              </div>
            ))}
          </div>
          <IssueTable issues={data.issues} />
          <div className="flex flex-wrap gap-3">
            <button onClick={handleRepair} className="btn-primary" disabled={submitting}>
              {submitting ? "修复中..." : "确认并一键修复"}
            </button>
            <Link href={`/rules?documentId=${documentId}`} className="btn-secondary">
              返回规则调整
            </Link>
          </div>
        </>
      ) : null}
    </div>
  );
}
