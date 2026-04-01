import { Suspense } from "react";
import { RulesPageClient } from "@/components/rules-page-client";

export const dynamic = "force-dynamic";

export default function RulesPage() {
  return (
    <Suspense fallback={<div className="container-shell py-12 text-sm text-slate-600">正在加载规则配置...</div>}>
      <RulesPageClient />
    </Suspense>
  );
}
