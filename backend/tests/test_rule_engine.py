from pathlib import Path

from docx import Document

from app.rules.engine import RuleEngine


def test_rule_engine_diagnose_and_repair(tmp_path: Path):
    source = tmp_path / "sample.docx"
    doc = Document()
    heading = doc.add_paragraph("第一章 绪论")
    heading.style = "Heading 1"
    heading.add_run("")
    body = doc.add_paragraph("这是一段正文，用于测试格式诊断。")
    body.runs[0].font.name = "微软雅黑"
    doc.add_paragraph("参考文献").style = "Heading 1"
    ref = doc.add_paragraph("[1] 示例文献条目。")
    ref.runs[0].font.name = "Calibri"
    doc.save(source)

    engine = RuleEngine()
    rules = engine.merge_rules({})
    diagnosis = engine.diagnose(str(source), rules)
    assert diagnosis["summary"]["total_issues"] >= 1

    output = tmp_path / "fixed.docx"
    changes = engine.repair(str(source), str(output), rules)
    assert output.exists()
    assert changes
