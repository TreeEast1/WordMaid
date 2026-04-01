export const dynamic = "force-dynamic";

import { SectionTitle } from "@/components/section-title";
import { TemplateCard } from "@/components/template-card";
import { fetchTemplates } from "@/lib/api";

export default async function TemplatesPage() {
  const templates = await fetchTemplates().catch(() => []);

  return (
    <div className="container-shell space-y-10 py-12">
      <SectionTitle
        eyebrow="Templates"
        title="内置模板与规则集管理"
        description="模板是 WordMaid 的核心资产。一份模板本质上是一套 JSON 规则，可用于统一课程报告、实验报告、毕业论文和简历类文档。"
      />
      <div className="grid gap-4 md:grid-cols-2">
        {templates.map((template) => (
          <TemplateCard
            key={template.id}
            id={template.id}
            name={template.name}
            description={template.description}
            category={template.category}
            scenarios={template.applicable_scenarios}
            isDefault={template.is_default}
          />
        ))}
      </div>
    </div>
  );
}
