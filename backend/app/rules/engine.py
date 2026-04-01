from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any, Optional

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.shared import Cm, Pt

from app.rules.defaults import DEFAULT_RULES
from app.utils.docx import add_page_number, add_toc


ALIGNMENT_MAP = {
    "left": WD_ALIGN_PARAGRAPH.LEFT,
    "center": WD_ALIGN_PARAGRAPH.CENTER,
    "right": WD_ALIGN_PARAGRAPH.RIGHT,
    "justify": WD_ALIGN_PARAGRAPH.JUSTIFY,
}


class RuleEngine:
    def merge_rules(self, custom_rules: Optional[dict[str, Any]]) -> dict[str, Any]:
        rules = deepcopy(DEFAULT_RULES)
        if not custom_rules:
            return rules
        return self._deep_merge(rules, custom_rules)

    def diagnose(self, doc_path: str, rules: dict[str, Any]) -> dict[str, Any]:
        document = Document(doc_path)
        issues: list[dict[str, Any]] = []
        font_rule = rules["text"]
        refs_started = False
        for index, paragraph in enumerate(document.paragraphs, start=1):
            text = paragraph.text.strip()
            style_name = paragraph.style.name if paragraph.style else ""
            if not text:
                continue
            if text in {"参考文献", "References"}:
                refs_started = True
            run = paragraph.runs[0] if paragraph.runs else None
            font_name = run.font.name if run and run.font.name else "(继承样式)"
            size_pt = round(run.font.size.pt, 1) if run and run.font.size else None
            if style_name.startswith("Heading 1") or style_name == "Heading 1":
                heading_rule = rules["headings"]["level1"]
                if size_pt and abs(size_pt - heading_rule["font_size_pt"]) > 0.2:
                    issues.append(
                        self._issue(
                            "heading_level1_size_mismatch",
                            f"第{index}段",
                            f'{heading_rule["font_size_pt"]}pt',
                            f"{size_pt}pt",
                            "high",
                            "统一为一级标题样式",
                        )
                    )
            elif style_name.startswith("Heading 2") or style_name == "Heading 2":
                heading_rule = rules["headings"]["level2"]
                if size_pt and abs(size_pt - heading_rule["font_size_pt"]) > 0.2:
                    issues.append(
                        self._issue(
                            "heading_level2_size_mismatch",
                            f"第{index}段",
                            f'{heading_rule["font_size_pt"]}pt',
                            f"{size_pt}pt",
                            "medium",
                            "统一为二级标题样式",
                        )
                    )
            elif refs_started:
                expected = rules["references"]["font_size_pt"]
                if size_pt and abs(size_pt - expected) > 0.2:
                    issues.append(
                        self._issue(
                            "reference_format_mismatch",
                            f"第{index}段",
                            f"{expected}pt",
                            f"{size_pt}pt",
                            "medium",
                            "统一参考文献段落样式",
                        )
                    )
            else:
                if size_pt and abs(size_pt - font_rule["font_size_pt"]) > 0.2:
                    issues.append(
                        self._issue(
                            "font_mismatch",
                            f"第{index}段",
                            f'{font_rule["font_family_cn"]} {font_rule["font_size_pt"]}pt',
                            f"{font_name} {size_pt}pt",
                            "medium",
                            "统一为正文字体和字号",
                        )
                    )
                expected_alignment = font_rule["alignment"]
                actual_alignment = self._alignment_name(paragraph.alignment)
                if actual_alignment != expected_alignment:
                    issues.append(
                        self._issue(
                            "alignment_mismatch",
                            f"第{index}段",
                            expected_alignment,
                            actual_alignment,
                            "low",
                            "统一正文对齐方式",
                        )
                    )
        severity = {"high": 0, "medium": 0, "low": 0}
        for issue in issues:
            severity[issue["severity"]] += 1
        return {
            "summary": {"total_issues": len(issues), "severity": severity},
            "issues": issues,
            "stats": {
                "paragraphs": len(document.paragraphs),
                "sections": len(document.sections),
                "tables": len(document.tables),
            },
        }

    def repair(self, doc_path: str, output_path: str, rules: dict[str, Any]) -> list[str]:
        document = Document(doc_path)
        changes: list[str] = []
        self._apply_page_rules(document, rules["page"], changes)
        self._apply_header_footer(document, rules["header_footer"], changes)
        refs_started = False
        for paragraph in document.paragraphs:
            text = paragraph.text.strip()
            style_name = paragraph.style.name if paragraph.style else ""
            if text in {"参考文献", "References"}:
                refs_started = True
                self._apply_heading(paragraph, rules["headings"]["level1"])
                changes.append("统一参考文献标题样式")
                continue
            if style_name in {"Heading 1", "标题 1"}:
                self._apply_heading(paragraph, rules["headings"]["level1"])
                changes.append(f"统一一级标题: {text[:30]}")
                continue
            if style_name in {"Heading 2", "标题 2"}:
                self._apply_heading(paragraph, rules["headings"]["level2"])
                changes.append(f"统一二级标题: {text[:30]}")
                continue
            if refs_started and text:
                self._apply_reference_paragraph(paragraph, rules["references"])
                changes.append(f"统一参考文献段落: {text[:30]}")
            elif text:
                self._apply_body_paragraph(paragraph, rules["text"])
        if rules["toc"]["generate"]:
            self._ensure_toc(document, rules["toc"], changes)
        document.save(output_path)
        return changes

    def _apply_page_rules(self, document: Document, rules: dict[str, Any], changes: list[str]) -> None:
        for section in document.sections:
            section.top_margin = Cm(rules["margin_top_cm"])
            section.bottom_margin = Cm(rules["margin_bottom_cm"])
            section.left_margin = Cm(rules["margin_left_cm"])
            section.right_margin = Cm(rules["margin_right_cm"])
            section.gutter = Cm(rules["gutter_cm"])
            section.header_distance = Cm(rules["header_distance_cm"])
            section.footer_distance = Cm(rules["footer_distance_cm"])
            section.different_first_page_header_footer = bool(rules["different_first_page"])
        changes.append("统一页面边距与页眉页脚距离")

    def _apply_header_footer(self, document: Document, rules: dict[str, Any], changes: list[str]) -> None:
        align = ALIGNMENT_MAP.get(rules["page_number_position"], WD_ALIGN_PARAGRAPH.CENTER)
        for section in document.sections:
            header_para = section.header.paragraphs[0] if section.header.paragraphs else section.header.add_paragraph()
            header_para.text = rules["header_text"]
            header_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            footer_para = section.footer.paragraphs[0] if section.footer.paragraphs else section.footer.add_paragraph()
            footer_para.text = rules["footer_text"]
            footer_para.alignment = align
            add_page_number(footer_para)
        changes.append("统一页眉页脚与基础页码字段")

    def _apply_body_paragraph(self, paragraph, rules: dict[str, Any]) -> None:
        paragraph.alignment = ALIGNMENT_MAP.get(rules["alignment"], WD_ALIGN_PARAGRAPH.JUSTIFY)
        paragraph.paragraph_format.first_line_indent = Pt(rules["font_size_pt"] * rules["first_line_indent_chars"])
        paragraph.paragraph_format.line_spacing = rules["line_spacing"]
        paragraph.paragraph_format.space_before = Pt(rules["space_before_pt"])
        paragraph.paragraph_format.space_after = Pt(rules["space_after_pt"])
        for run in paragraph.runs:
            self._apply_run_font(run, rules["font_family_cn"], rules["font_family_en"], rules["font_size_pt"], False)

    def _apply_heading(self, paragraph, rules: dict[str, Any]) -> None:
        paragraph.alignment = ALIGNMENT_MAP.get(rules["alignment"], WD_ALIGN_PARAGRAPH.LEFT)
        paragraph.paragraph_format.space_before = Pt(rules["space_before_pt"])
        paragraph.paragraph_format.space_after = Pt(rules["space_after_pt"])
        paragraph.paragraph_format.keep_with_next = True
        for run in paragraph.runs:
            self._apply_run_font(run, rules["font_family_cn"], rules["font_family_en"], rules["font_size_pt"], rules["bold"])

    def _apply_reference_paragraph(self, paragraph, rules: dict[str, Any]) -> None:
        paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        paragraph.paragraph_format.line_spacing = rules["line_spacing"]
        paragraph.paragraph_format.first_line_indent = Pt(0)
        paragraph.paragraph_format.left_indent = Pt(rules["font_size_pt"] * rules["hanging_indent_chars"])
        paragraph.paragraph_format.first_line_indent = Pt(-rules["font_size_pt"] * rules["hanging_indent_chars"])
        for run in paragraph.runs:
            self._apply_run_font(run, rules["font_family_cn"], rules["font_family_en"], rules["font_size_pt"], False)

    def _ensure_toc(self, document: Document, toc_rules: dict[str, Any], changes: list[str]) -> None:
        for paragraph in document.paragraphs:
            if "TOC" in paragraph._p.xml or paragraph.text.strip() == "目录":
                return
        toc_paragraph = document.paragraphs[0].insert_paragraph_before("目录")
        toc_paragraph.style = "Heading 1"
        toc_field = toc_paragraph.insert_paragraph_before("")
        add_toc(toc_field, toc_rules["levels"])
        document.paragraphs[0].insert_paragraph_before("").add_run().add_break(WD_BREAK.PAGE)
        changes.append("插入目录占位字段")

    def _apply_run_font(self, run, cn_font: str, en_font: str, size_pt: float, bold: bool) -> None:
        run.font.name = en_font
        run.font.size = Pt(size_pt)
        run.bold = bold
        run._element.rPr.rFonts.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia", cn_font)

    def _deep_merge(self, base: dict[str, Any], incoming: dict[str, Any]) -> dict[str, Any]:
        for key, value in incoming.items():
            if isinstance(value, dict) and isinstance(base.get(key), dict):
                base[key] = self._deep_merge(base[key], value)
            else:
                base[key] = value
        return base

    def _issue(
        self, issue_type: str, location: str, expected: str, actual: str, severity: str, suggestion: str
    ) -> dict[str, Any]:
        return {
            "type": issue_type,
            "location": location,
            "expected": expected,
            "actual": actual,
            "severity": severity,
            "suggestion": suggestion,
        }

    def _alignment_name(self, alignment) -> str:
        reverse = {value: key for key, value in ALIGNMENT_MAP.items()}
        return reverse.get(alignment, "left")
