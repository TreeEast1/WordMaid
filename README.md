# WordMaid

WordMaid 是一个面向学生、教师、科研人员与求职者的 Word 文档格式规范化助手。它以 `.docx` 为第一版核心输入格式，通过“模板规则 + 格式诊断 + 一键修复”的方式，帮助用户将课程报告、实验报告、毕业论文、简历与公文式文档整理为更统一的版式。

项目当前是一个可运行的本地优先 MVP，包含：

- Next.js + TypeScript + Tailwind CSS 前端
- FastAPI + Python 文档处理后端
- SQLite 模板存储
- 文件系统备份、输出与日志
- 面向后续 AI 能力扩展的规则与服务分层架构

## 产品背景

现实中的 Word 排版问题并不只是改字体那么简单。很多学校模板会同时要求页边距、页眉页脚、标题层级、目录、页码体系、参考文献与图表题注统一，而这些问题通常分散在不同章节和不同节设置中，手动修复成本很高，也极易遗漏。

WordMaid 的目标不是重写正文内容，而是在尽量保留文档语义内容的前提下，对格式层做规则化整理，并给出诊断结果和可追踪的修复产物。

## 核心功能

- 上传与解析 `.docx` 文档
- 针对 `.doc` 提供兼容说明和转换方案
- 模板驱动的规则配置系统
- 文档格式诊断与严重等级统计
- 一键修复基础高频格式问题
- 下载修复后文档、诊断报告和修改日志
- 模板 CRUD 与内置模板预置

## 当前已支持的格式能力

- 页面边距、页眉页脚距离与装订线基础设置
- 正文字体字号、首行缩进、对齐方式和行距统一
- 一级标题、二级标题样式统一
- 页眉页脚文本重建与基础页码字段插入
- 目录字段插入
- 参考文献段落基础统一，包括字号、行距与悬挂缩进
- 文档结构解析：段落、标题、表格、节、图片、目录字段、参考文献区域的基础识别

## 暂未完全支持但已预留的能力

- `.doc` 自动转换：建议通过 LibreOffice headless 或 Microsoft Word Save As 先转为 `.docx`
- 复杂分节与多页码体系联动
- 严格的学校级模板适配
- 图表跨页处理、复杂题注编号
- AI 自动识别摘要/正文/参考文献区域
- 依据 PDF 或示例 Word 自动生成规则

## 技术架构

```text
WordMaid/
├── frontend/                 # Next.js Web UI
├── backend/                  # FastAPI API + rule engine + docx parsing
├── templates/                # 内置模板 JSON
├── examples/                 # 示例规则、API 请求与诊断结果
├── scripts/                  # 一键启动脚本
├── data/                     # 本地上传、输出、备份、日志、SQLite
├── PRODUCT_PLAN.md
├── RULE_SCHEMA.md
├── ROADMAP.md
└── README.md
```

后端进一步分层：

```text
backend/app/
├── api/                      # 路由层
├── core/                     # 配置与数据库
├── parsers/                  # 文档解析器
├── rules/                    # 规则默认值与规则引擎
├── schemas/                  # Pydantic 数据模型
├── services/                 # 文档服务与模板服务
└── utils/                    # 文件与 docx XML 工具
```

## 页面说明

- 首页：产品定位、能力概览、主流程介绍
- 上传页：上传 `.docx`/`.doc`
- 规则配置页：选择模板并微调高频规则
- 模板管理页：查看内置模板与规则场景
- 诊断结果页：查看问题列表与严重等级
- 修复结果页：下载输出文件并查看任务日志
- 关于页：说明支持边界与后续方向

## 快速开始

### 1. 启动后端

```bash
cd /Users/cjl/PycharmProjects/WordMaid/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

或直接：

```bash
bash /Users/cjl/PycharmProjects/WordMaid/scripts/start_backend.sh
```

### 2. 启动前端

```bash
cd /Users/cjl/PycharmProjects/WordMaid/frontend
cp .env.example .env.local
npm install
npm run dev
```

或直接：

```bash
bash /Users/cjl/PycharmProjects/WordMaid/scripts/start_frontend.sh
```

前端默认地址：

- `http://127.0.0.1:3000`

后端默认地址：

- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs`

## 本地运行流程

1. 在前端上传 `.docx`
2. 进入规则配置页选择模板或调整表单
3. 执行格式诊断
4. 在诊断页确认后执行修复
5. 在结果页下载修复后文档、诊断 JSON 和修改日志

## API 概览

### 文档接口

- `POST /api/documents/upload`
- `GET /api/documents/{document_id}/parse`
- `POST /api/documents/{document_id}/diagnose`
- `POST /api/documents/{document_id}/repair`
- `GET /api/documents/{document_id}/download?kind=fixed|diagnosis|changes`
- `GET /api/documents/tasks/logs`

### 模板接口

- `GET /api/templates`
- `GET /api/templates/{template_id}`
- `POST /api/templates`
- `PUT /api/templates/{template_id}`
- `DELETE /api/templates/{template_id}`

示例请求见 [examples/api.http](/Users/cjl/PycharmProjects/WordMaid/examples/api.http)。

## 模板配置说明

模板存放于 [templates](/Users/cjl/PycharmProjects/WordMaid/templates)，本质是 JSON 规则文件。首启时后端会将模板写入 SQLite。当前预置：

- 通用课程报告模板
- 通用实验报告模板
- 本科毕业论文模板
- 硕士论文模板
- 通用简历模板

规则结构详见 [RULE_SCHEMA.md](/Users/cjl/PycharmProjects/WordMaid/RULE_SCHEMA.md)。

## 示例与测试

- 示例规则配置：[examples/rule-config.sample.json](/Users/cjl/PycharmProjects/WordMaid/examples/rule-config.sample.json)
- 示例诊断结果：[examples/diagnosis.sample.json](/Users/cjl/PycharmProjects/WordMaid/examples/diagnosis.sample.json)
- 示例 API：[examples/api.http](/Users/cjl/PycharmProjects/WordMaid/examples/api.http)
- 测试文件说明：[examples/TEST_FILES.md](/Users/cjl/PycharmProjects/WordMaid/examples/TEST_FILES.md)

运行基础测试：

```bash
cd /Users/cjl/PycharmProjects/WordMaid/backend
pytest
```

## 关于 `.doc` 支持

当前 MVP 主要支持 `.docx`。如果你需要兼容 `.doc`，建议使用以下流程：

```bash
libreoffice --headless --convert-to docx your-file.doc --outdir converted/
```

后续版本计划将该能力接入后端任务链路。

## 未来规划

- 更完善的节与页码体系修复
- 图表题注统一与目录样式控制
- 批量处理与差异对比展示
- 基于 PDF 或示例 Word 的规则学习
- AI 识别文档结构与风险策略建议

更详细的产品与版本规划见：

- [PRODUCT_PLAN.md](/Users/cjl/PycharmProjects/WordMaid/PRODUCT_PLAN.md)
- [ROADMAP.md](/Users/cjl/PycharmProjects/WordMaid/ROADMAP.md)

## 贡献指南

欢迎围绕以下方向继续迭代：

- 完善规则引擎与复杂 XML 操作
- 增补更多学校模板
- 提升前端可视化与差异比对体验
- 接入 `.doc` 自动转换与批量处理
- 增加回归测试与示例文档

建议开发时优先保持以下原则：

- 优先保证 `.docx` 格式安全与可追踪
- 优先做格式统一，不改正文语义
- 优先让模板系统清晰可复用
- 优先保证输出文件、日志、备份完整
