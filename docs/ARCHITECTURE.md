# Architecture Overview

## 目标

WordMaid 采用“前端配置与展示 + 后端任务编排 + 规则引擎处理文档”的结构，目标是在 MVP 阶段就把格式诊断、修复、模板复用和未来 AI 能力扩展隔离清楚。

## 前端

- `app/`: App Router 页面
- `components/`: 页面级和展示级组件
- `lib/api.ts`: 对后端 API 的统一访问层

前端负责：

- 上传文件
- 选择模板与编辑高频规则
- 展示诊断结果
- 触发修复与下载结果

## 后端

- `api/`: FastAPI 路由
- `services/`: 文档服务、模板服务
- `parsers/`: 文档结构解析
- `rules/`: 默认规则与修复逻辑
- `core/`: 配置、数据库
- `utils/`: 文件输出与 docx XML 工具

后端负责：

- 文档登记、文件存储、备份
- 模板持久化
- 诊断结果生成
- 文档修复输出
- 日志记录

## 规则引擎边界

当前规则引擎聚焦：

- 页面级设置
- 正文样式
- 一级/二级标题
- 页眉页脚和基础页码字段
- 目录字段插入
- 参考文献段落统一

未来建议把复杂功能拆成单独策略模块，例如：

- `SectionStrategy`
- `PageNumberStrategy`
- `CaptionStrategy`
- `AIRegionClassifier`

## 数据流

1. 前端上传文件到 `/documents/upload`
2. 后端保存文件并生成 `document_id`
3. 前端提交模板或自定义规则
4. 后端解析并诊断文档
5. 用户确认后，后端备份原文档并执行修复
6. 后端输出修复文件、诊断 JSON 和修改日志
7. 前端在结果页展示下载入口与任务日志
