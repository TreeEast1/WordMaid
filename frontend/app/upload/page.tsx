"use client";

import { useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { SectionTitle } from "@/components/section-title";
import { uploadDocument } from "@/lib/api";

export default function UploadPage() {
  const router = useRouter();
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState<string>("");
  const [submitting, setSubmitting] = useState(false);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!file) {
      setMessage("请选择一个 .docx 或 .doc 文件。");
      return;
    }
    setSubmitting(true);
    setMessage("正在上传并登记文档任务...");
    try {
      const result = await uploadDocument(file);
      router.push(`/rules?documentId=${result.document_id}`);
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "上传失败");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div className="container-shell space-y-10 py-12">
      <SectionTitle
        eyebrow="Upload"
        title="上传需要规范化的 Word 文档"
        description="第一版推荐 `.docx`。如上传 `.doc`，系统会提示转换方案与后续兼容路线。"
      />
      <div className="grid gap-6 md:grid-cols-[1fr_0.72fr]">
        <form onSubmit={handleSubmit} className="panel space-y-5 p-6">
          <div>
            <label className="label">选择文档</label>
            <input
              className="input"
              type="file"
              accept=".doc,.docx"
              onChange={(event) => setFile(event.target.files?.[0] ?? null)}
            />
          </div>
          <button type="submit" className="btn-primary w-full" disabled={submitting}>
            {submitting ? "上传中..." : "上传并进入规则配置"}
          </button>
          {message ? <div className="rounded-xl bg-slate-50 px-4 py-3 text-sm text-slate-600">{message}</div> : null}
        </form>
        <div className="panel p-6">
          <h2 className="text-xl font-semibold text-slate-950">上传后将执行</h2>
          <div className="mt-4 space-y-3 text-sm leading-6 text-slate-600">
            <p>1. 记录上传文档并生成唯一 `documentId`。</p>
            <p>2. 解析段落、标题、表格、节、图片、目录字段与参考文献区域。</p>
            <p>3. 进入规则配置页，选择模板或编辑自定义规则。</p>
            <p>4. 执行格式诊断，再按确认结果进行修复。</p>
          </div>
          <Link href="/templates" className="btn-secondary mt-6">
            先查看模板
          </Link>
        </div>
      </div>
    </div>
  );
}
