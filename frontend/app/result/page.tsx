import { Suspense } from "react";
import { ResultPageClient } from "@/components/result-page-client";

export const dynamic = "force-dynamic";

export default function ResultPage() {
  return (
    <Suspense fallback={<div className="container-shell py-12 text-sm text-slate-600">正在加载修复结果...</div>}>
      <ResultPageClient />
    </Suspense>
  );
}
