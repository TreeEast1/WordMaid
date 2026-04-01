import Link from "next/link";
import { ReactNode } from "react";

const nav = [
  { href: "/", label: "首页" },
  { href: "/upload", label: "上传文档" },
  { href: "/rules", label: "规则配置" },
  { href: "/templates", label: "模板管理" },
  { href: "/about", label: "关于项目" }
];

export function AppLayout({ children }: { children: ReactNode }) {
  return (
    <div className="min-h-screen">
      <header className="border-b border-slate-200/80 bg-white/85 backdrop-blur">
        <div className="container-shell flex items-center justify-between py-4">
          <div>
            <div className="text-xl font-semibold tracking-tight text-slate-950">WordMaid</div>
            <div className="text-sm text-slate-500">Word 文档格式规范化助手</div>
          </div>
          <nav className="hidden gap-6 text-sm text-slate-600 md:flex">
            {nav.map((item) => (
              <Link key={item.href} href={item.href} className="transition hover:text-slate-950">
                {item.label}
              </Link>
            ))}
          </nav>
        </div>
      </header>
      <main>{children}</main>
    </div>
  );
}
