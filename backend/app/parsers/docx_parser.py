from pathlib import Path
from typing import Any

from docx import Document
from docx.document import Document as DocxDocument


class DocxParser:
    def parse(self, path: str) -> dict[str, Any]:
        doc = Document(path)
        return {
            "summary": self._build_summary(doc),
            "structure": self._build_structure(doc, Path(path).name),
        }

    def _build_summary(self, doc: DocxDocument) -> dict[str, Any]:
        headings = 0
        images = 0
        has_toc = False
        detected_regions: set[str] = set()
        for paragraph in doc.paragraphs:
            style_name = paragraph.style.name if paragraph.style else ""
            text = paragraph.text.strip()
            if style_name.startswith("Heading"):
                headings += 1
            if "TOC" in paragraph._p.xml:
                has_toc = True
            lowered = text.lower()
            if "摘要" in text or lowered == "abstract":
                detected_regions.add("abstract")
            if "目录" == text or lowered == "contents":
                detected_regions.add("toc")
            if "参考文献" in text or lowered == "references":
                detected_regions.add("references")
        for rel in doc.part.rels.values():
            if "image" in rel.reltype:
                images += 1
        return {
            "paragraphs": len(doc.paragraphs),
            "headings": headings,
            "tables": len(doc.tables),
            "sections": len(doc.sections),
            "images": images,
            "has_toc": has_toc,
            "detected_regions": sorted(detected_regions),
        }

    def _build_structure(self, doc: DocxDocument, filename: str) -> dict[str, Any]:
        paragraphs = []
        references_started = False
        for index, paragraph in enumerate(doc.paragraphs, start=1):
            text = paragraph.text.strip()
            style_name = paragraph.style.name if paragraph.style else ""
            if text in {"参考文献", "References"}:
                references_started = True
            sample_run = paragraph.runs[0] if paragraph.runs else None
            paragraphs.append(
                {
                    "index": index,
                    "text": text[:150],
                    "style": style_name,
                    "alignment": str(paragraph.alignment),
                    "font_name": getattr(sample_run.font, "name", None) if sample_run else None,
                    "font_size_pt": float(sample_run.font.size.pt) if sample_run and sample_run.font.size else None,
                    "bold": bool(sample_run.bold) if sample_run else False,
                    "italic": bool(sample_run.italic) if sample_run else False,
                    "is_reference_region": references_started and bool(text),
                }
            )
        return {"filename": filename, "paragraphs": paragraphs[:300]}
