import { Suspense } from "react";
import { DiagnosisPageClient } from "@/components/diagnosis-page-client";

export const dynamic = "force-dynamic";

export default function DiagnosisPage() {
  return (
    <Suspense fallback={<div className="container-shell py-12 text-sm text-slate-600">正在加载诊断结果...</div>}>
      <DiagnosisPageClient />
    </Suspense>
  );
}
