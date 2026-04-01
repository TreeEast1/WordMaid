# Rule Schema

## 设计目标

WordMaid 的规则系统采用 JSON 结构，强调：

- 可序列化：便于模板持久化、导入导出和 API 传输。
- 可扩展：后续可插入 AI 推断、学校规范抽取和复杂节策略。
- 可审计：每次修复都可以记录具体使用的规则版本。

## 顶层结构

```json
{
  "page": {},
  "text": {},
  "headings": {},
  "header_footer": {},
  "sections": {},
  "toc": {},
  "figures_tables": {},
  "references": {}
}
```

## 字段说明

### `page`

- `paper_size`: 纸张大小，当前默认 `A4`
- `margin_top_cm` / `margin_bottom_cm` / `margin_left_cm` / `margin_right_cm`: 页边距
- `gutter_cm`: 装订线
- `header_distance_cm` / `footer_distance_cm`: 页眉页脚距离
- `different_first_page`: 首页不同
- `different_odd_even`: 奇偶页不同

### `text`

- `font_family_cn`: 中文正文字体
- `font_family_en`: 英文正文字体
- `font_size_pt`: 正文字号
- `font_color`: 字体颜色
- `first_line_indent_chars`: 首行缩进字符数
- `alignment`: 对齐方式，支持 `left` / `center` / `right` / `justify`
- `line_spacing`: 行距
- `space_before_pt` / `space_after_pt`: 段前段后

### `headings`

- `level1` / `level2` / `level3` / `level4`: 标题级别样式
- `auto_numbering`: 是否自动编号
- `keep_with_next`: 标题与下一段保持同页

### `header_footer`

- `header_text`: 页眉模板文本
- `footer_text`: 页脚模板文本
- `page_number_position`: 页码位置
- `page_number_format`: 页码样式

### `sections`

- `page_break_after_cover`
- `page_break_after_abstract`
- `page_break_after_toc`
- `page_break_before_references`

### `toc`

- `generate`: 是否插入目录字段
- `levels`: 目录层级，例如 `1-3`
- `font_size_pt`: 目录字体大小
- `right_align_page_number`: 页码右对齐
- `leader`: 引导符样式

### `figures_tables`

- `figure_caption_position`
- `table_caption_position`
- `spacing_with_body_pt`

### `references`

- `heading_text`: 参考文献标题文本
- `style`: 目标风格，目前用于样式统一标识，不做引文正确性校验
- `font_family_cn` / `font_family_en`
- `font_size_pt`
- `line_spacing`
- `hanging_indent_chars`

## 示例模板 JSON

```json
{
  "id": "undergraduate-thesis",
  "name": "本科毕业论文模板",
  "description": "适用于本科毕业论文初稿的基础排版规范。",
  "category": "毕业论文",
  "is_default": false,
  "applicable_scenarios": ["本科毕业论文", "毕业设计说明书"],
  "rules": {
    "page": {
      "margin_left_cm": 3.18,
      "margin_right_cm": 2.54
    },
    "text": {
      "font_size_pt": 12,
      "line_spacing": 1.5
    },
    "references": {
      "style": "GB/T 7714"
    }
  }
}
```

## 后续扩展字段建议

- `regions`: 显式声明封面、摘要、目录、正文、附录的边界。
- `page_numbering`: 按分节配置页码起始值与格式体系。
- `style_mapping`: 用户手工指定文档中已有样式与目标样式的映射关系。
- `ai_hints`: 允许未来 AI 模块写入段落分类建议与置信度。
