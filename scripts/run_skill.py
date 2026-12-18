#!/usr/bin/env python3
"""Python runner and input validator for ent-charter-capital-increase."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "007",
  "slug": "ent-charter-capital-increase",
  "title": "Thủ tục tăng vốn điều lệ và xác nhận góp vốn đủ hạn",
  "description": "Hướng dẫn lập hồ sơ tăng vốn điều lệ cho Công ty TNHH và Công ty Cổ phần, lựa chọn phương thức góp vốn hợp pháp, theo dõi chứng từ ngân hàng và đăng ký thay đổi đúng thời hạn 10 ngày.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin vốn hiện tại và vốn tăng thêm",
      "detail": "Mức vốn điều lệ hiện tại, số vốn dự kiến tăng thêm và tổng vốn điều lệ mới sau khi tăng."
    },
    {
      "field": "Hình thức tăng vốn",
      "detail": "Tăng vốn góp của chủ sở hữu/thành viên hiện hữu, tiếp nhận thành viên mới, hoặc chào bán cổ phần (riêng lẻ/cổ đông hiện hữu)."
    },
    {
      "field": "Chứng từ góp vốn thực tế",
      "detail": "Ủy nhiệm chi/giấy báo có của ngân hàng (hoặc biên bản định giá tài sản nếu góp bằng tài sản) chứng minh vốn đã vào công ty."
    },
    {
      "field": "Cơ cấu sở hữu sau tăng vốn",
      "detail": "Tỷ lệ phần vốn góp/số lượng cổ phần mới của từng thành viên, cổ đông."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Lập phương án tăng vốn và thông qua nội bộ",
      "actions": [
        "Xác định phương thức tăng vốn phù hợp với loại hình doanh nghiệp (TNHH 1TV, TNHH 2TV, Cổ phần).",
        "Tổ chức họp và ban hành Quyết định/Nghị quyết thông qua phương án tăng vốn điều lệ."
      ]
    },
    {
      "stepTitle": "Thực hiện góp vốn và hoàn thiện chứng từ chứng minh",
      "actions": [
        "Chuyển khoản phần vốn góp tăng thêm vào tài khoản thanh toán của công ty với nội dung ghi rõ 'Gop von tang von dieu le'.",
        "Đối với Công ty Cổ phần hoặc TNHH tăng vốn bằng tài sản, lập biên bản giao nhận và chứng thư/biên bản định giá tài sản theo quy định."
      ]
    },
    {
      "stepTitle": "Soạn thảo bộ hồ sơ đăng ký tăng vốn điều lệ",
      "actions": [
        "Lập Thông báo thay đổi nội dung đăng ký doanh nghiệp.",
        "Kèm theo Quyết định, Biên bản họp, Danh sách thành viên mới (nếu TNHH 2TV) và bản sao văn bản xác nhận việc đã góp đủ vốn hoặc hợp đồng chuyển nhượng/chào bán."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ trong thời hạn 10 ngày kể từ ngày hoàn thành tăng vốn",
      "actions": [
        "Nộp hồ sơ trực tuyến qua Cổng thông tin quốc gia về đăng ký doanh nghiệp.",
        "Nhận Giấy chứng nhận ĐKDN mới ghi nhận mức vốn điều lệ mới."
      ]
    },
    {
      "stepTitle": "Cập nhật sổ nội bộ và nghĩa vụ thuế liên quan",
      "actions": [
        "Cập nhật Sổ đăng ký thành viên/Sổ đăng ký cổ đông và cấp Giấy chứng nhận phần vốn góp/cổ phần mới.",
        "Kiểm tra bậc lệ phí môn bài (nếu tăng vốn từ <= 10 tỷ lên > 10 tỷ) để kê khai bổ sung theo quy định hiện hành và lưu chứng từ góp vốn phục vụ kiểm tra thuế."
      ]
    }
  ],
  "rules": [
    "Quy tắc giao dịch góp vốn: Các doanh nghiệp không sử dụng tiền mặt khi thanh toán các giao dịch góp vốn và mua bán, chuyển nhượng phần vốn góp vào doanh nghiệp khác (bắt buộc qua ngân hàng).",
    "Thời hạn đăng ký: Trong vòng 10 ngày kể từ ngày hoàn thành việc tăng vốn điều lệ (tính từ ngày tiền vốn góp vào đủ tài khoản công ty).",
    "Lưu ý tỷ lệ sở hữu: Nếu tăng vốn làm phát sinh thành viên/cổ đông mới, kiểm tra có làm thay đổi từ TNHH 1TV sang TNHH 2TV hay không để làm hồ sơ chuyển đổi loại hình tương ứng."
  ],
  "pitfalls": [
    "Nộp hồ sơ tăng vốn trên giấy tờ nhưng thực tế các thành viên chưa chuyển tiền góp vốn vào tài khoản công ty (vốn ảo), dẫn đến bị loại chi phí lãi vay khi quyết toán thuế TNDN.",
    "Nộp tiền mặt vào tài khoản công ty thay vì chuyển khoản từ tài khoản cá nhân/tổ chức góp vốn.",
    "Quên nộp hồ sơ trong 10 ngày sau khi đã nhận tiền góp vốn dẫn đến bị phạt vi phạm hành chính."
  ],
  "checklist": [
    "Nghị quyết/Quyết định và Biên bản họp thông qua phương án tăng vốn điều lệ.",
    "Thông báo thay đổi nội dung đăng ký doanh nghiệp và Danh sách thành viên/cổ đông cập nhật.",
    "Hướng dẫn nội dung chuyển khoản và bộ chứng từ chứng minh đã góp đủ vốn.",
    "Checklist cập nhật Sổ thành viên/cổ đông và rà soát bậc lệ phí môn bài."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
