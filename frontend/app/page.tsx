import Link from "next/link";
import { SectionTitle } from "@/components/section-title";
import { StatCard } from "@/components/stat-card";

const features = [
  "上传 .docx 文档并解析结构信息",
  "按模板或自定义规则执行格式诊断",
  "统一正文、标题、页边距、页眉页脚与参考文献样式",
  "导出修复文件、诊断报告和修改日志"
];

export default function HomePage() {
  return (
    <div className="container-shell space-y-16 py-12 md:py-20">
      <section className="grid gap-10 md:grid-cols-[1.2fr_0.8fr] md:items-center">
        <div className="space-y-8">
          <SectionTitle
            eyebrow="Local First Academic Tooling"
            title="让 Word 格式整理从手工折腾，变成规则驱动的稳定流程。"
            description="WordMaid 面向课程报告、实验报告、毕业论文、简历与公文式文档，提供模板化规则、格式体检和一键修复能力。MVP 版本聚焦 .docx 的格式统一，不改动正文语义内容。"
          />
          <div className="flex flex-wrap gap-3">
            <Link href="/upload" className="btn-primary">
              开始整理文档
            </Link>
            <Link href="/templates" className="btn-secondary">
              查看内置模板
            </Link>
          </div>
          <div className="grid gap-3 text-sm text-slate-600">
            {features.map((feature) => (
              <div key={feature} className="panel-muted px-4 py-3">
                {feature}
              </div>
            ))}
          </div>
        </div>
        <div className="panel p-6 md:p-8">
          <div className="text-sm font-semibold uppercase tracking-[0.2em] text-blue-700">Workflow</div>
          <div className="mt-4 space-y-4">
            {[
              ["01", "上传文档", "读取段落、标题、表格、节和基础样式信息"],
              ["02", "配置规则", "选择模板或微调页面、正文、标题与参考文献规则"],
              ["03", "体检诊断", "输出问题清单、位置、严重级别与修复建议"],
              ["04", "一键修复", "生成修复后文档、诊断 JSON 与修改日志"]
            ].map(([step, title, desc]) => (
              <div key={step} className="rounded-2xl border border-slate-200 p-4">
                <div className="text-xs font-semibold tracking-[0.2em] text-slate-400">{step}</div>
                <div className="mt-1 text-lg font-semibold text-slate-950">{title}</div>
                <div className="mt-1 text-sm text-slate-600">{desc}</div>
              </div>
            ))}
          </div>
        </div>
      </section>
      <section className="grid gap-4 md:grid-cols-3">
        <StatCard label="模板预置" value="5 套" hint="课程报告、实验报告、本科论文、硕士论文、简历模板" />
        <StatCard label="诊断输出" value="结构化 JSON" hint="前端展示与二次自动化消费都可用" />
        <StatCard label="系统定位" value="本地优先" hint="后端为 FastAPI，前端为 Next.js，可单机运行与持续扩展" />
      </section>
    </div>
  );
}
