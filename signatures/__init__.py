"""Local data-quality checks; these findings are not a malware verdict."""

from pathlib import PurePath


def review(sample, analysis):
    findings = []
    suffix = PurePath(sample["name"]).suffix.lower()
    expected = {
        ".pdf": "PDF",
        ".exe": "MZ",
        ".dll": "MZ",
        ".zip": "ZIP",
        ".png": "PNG",
        ".jpg": "JPEG",
        ".jpeg": "JPEG",
    }
    if not sample["bytes"]:
        findings.append("输入文件为空。")
    if suffix in expected and sample["magic"] != expected[suffix]:
        findings.append("扩展名与常见文件头不一致，请核对文件来源。")
    if not analysis["total"]:
        findings.append("未提供事件记录，仅可核对文件指纹。")
    if analysis["counts"].get("other"):
        findings.append("有未映射的事件类型，已保留事件编号。")
    if any(not entry["target"] for entry in analysis["timeline"]):
        findings.append("部分事件缺少目标字段。")
    return findings
