"use client";

import { useEffect, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { SectionTitle } from "@/components/section-title";
import { diagnoseDocument, fetchTemplates } from "@/lib/api";

export function RulesPageClient() {
  const searchParams = useSearchParams();
  const router = useRouter();
  const documentId = searchParams.get("documentId") || "";
  const [templates, setTemplates] = useState<any[]>([]);
  const [message, setMessage] = useState("");
  const [selectedTemplate, setSelectedTemplate] = useState("");
  const [rules, setRules] = useState({
    margin_top_cm: "2.54",
    margin_bottom_cm: "2.54",
    font_size_pt: "12",
    first_line_indent_chars: "2",
    line_spacing: "1.5"
  });

  useEffect(() => {
    fetchTemplates().then(setTemplates).catch(() => setTemplates([]));
  }, []);

  async function handleDiagnose(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!documentId) {
      setMessage("缺少 documentId，请先上传文档。");
      return;
    }
    setMessage("正在执行格式诊断...");
    try {
      const result = await diagnoseDocument(documentId, selectedTemplate || null, {
        page: {
          margin_top_cm: Number(rules.margin_top_cm),
          margin_bottom_cm: Number(rules.margin_bottom_cm)
        },
        text: {
          font_size_pt: Number(rules.font_size_pt),
          first_line_indent_chars: Number(rules.first_line_indent_chars),
          line_spacing: Number(rules.line_spacing)
        }
      });
      router.push(`/diagnosis?documentId=${documentId}&templateId=${selectedTemplate || ""}&issues=${result.summary.total_issues}`);
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "诊断失败");
    }
  }

  return (
    <div className="container-shell space-y-10 py-12">
      <SectionTitle
        eyebrow="Rules"
        title="选择模板并调整高频格式规则"
        description="此页聚焦 MVP 版本最常用的页面与正文规则。更完整的规则结构、字段说明与模板 JSON 规范已写入 `RULE_SCHEMA.md`。"
      />
      <div className="grid gap-6 md:grid-cols-[0.95fr_1.05fr]">
        <div className="panel p-6">
          <div className="text-sm text-slate-500">当前文档</div>
          <div className="mt-1 text-lg font-semibold text-slate-950">{documentId || "尚未上传文档"}</div>
          <div className="mt-6">
            <label className="label">模板</label>
            <select className="input" value={selectedTemplate} onChange={(e) => setSelectedTemplate(e.target.value)}>
              <option value="">不使用模板，仅使用当前表单设置</option>
              {templates.map((template) => (
                <option key={template.id} value={template.id}>
                  {template.name}
                </option>
              ))}
            </select>
          </div>
        </div>
        <form onSubmit={handleDiagnose} className="panel grid gap-4 p-6 md:grid-cols-2">
          <div>
            <label className="label">上边距（cm）</label>
            <input className="input" value={rules.margin_top_cm} onChange={(e) => setRules({ ...rules, margin_top_cm: e.target.value })} />
          </div>
          <div>
            <label className="label">下边距（cm）</label>
            <input className="input" value={rules.margin_bottom_cm} onChange={(e) => setRules({ ...rules, margin_bottom_cm: e.target.value })} />
          </div>
          <div>
            <label className="label">正文字号（pt）</label>
            <input className="input" value={rules.font_size_pt} onChange={(e) => setRules({ ...rules, font_size_pt: e.target.value })} />
          </div>
          <div>
            <label className="label">首行缩进（字符）</label>
            <input className="input" value={rules.first_line_indent_chars} onChange={(e) => setRules({ ...rules, first_line_indent_chars: e.target.value })} />
          </div>
          <div className="md:col-span-2">
            <label className="label">行距</label>
            <input className="input" value={rules.line_spacing} onChange={(e) => setRules({ ...rules, line_spacing: e.target.value })} />
          </div>
          <div className="md:col-span-2 flex items-center gap-3">
            <button type="submit" className="btn-primary">
              生成诊断结果
            </button>
            {message ? <div className="text-sm text-slate-600">{message}</div> : null}
          </div>
        </form>
      </div>
    </div>
  );
}
