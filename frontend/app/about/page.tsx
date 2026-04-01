import { SectionTitle } from "@/components/section-title";

export default function AboutPage() {
  return (
    <div className="container-shell space-y-10 py-12">
      <SectionTitle
        eyebrow="About"
        title="WordMaid 的产品边界与当前能力"
        description="第一版以 .docx 的格式诊断与统一修复为核心，强调可追踪、可配置和可扩展。复杂引文正确性、学校 PDF 规则提取与 AI 结构识别已在架构上预留接口，但不在当前 MVP 的主能力范围内。"
      />
      <div className="grid gap-6 md:grid-cols-2">
        <div className="panel p-6">
          <h2 className="text-xl font-semibold text-slate-950">当前已支持</h2>
          <div className="mt-4 space-y-3 text-sm leading-6 text-slate-600">
            <p>`.docx` 上传、解析、诊断、修复与结果下载。</p>
            <p>模板系统、页面规则、正文字体字号、首行缩进、一级/二级标题、页眉页脚、目录字段插入与参考文献段落样式统一。</p>
            <p>SQLite 存模板，文件系统存原始文件、备份、修复结果和日志。</p>
          </div>
        </div>
        <div className="panel p-6">
          <h2 className="text-xl font-semibold text-slate-950">暂未完全支持</h2>
          <div className="mt-4 space-y-3 text-sm leading-6 text-slate-600">
            <p>`.doc` 自动无损转换需依赖 LibreOffice headless 或本机 Word。</p>
            <p>复杂分节策略、不同章节页码体系、图表跨页优化、严格学校模板逐项对齐仍需更深层 XML 操作与规则扩展。</p>
            <p>AI 规则学习与 PDF 规范提取为后续能力。</p>
          </div>
        </div>
      </div>
    </div>
  );
}
