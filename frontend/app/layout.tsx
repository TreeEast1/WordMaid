import type { Metadata } from "next";
import "./globals.css";
import { AppLayout } from "@/components/layout";

export const metadata: Metadata = {
  title: "WordMaid",
  description: "Word 文档格式规范化助手"
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="zh-CN">
      <body>
        <AppLayout>{children}</AppLayout>
      </body>
    </html>
  );
}
