#!/usr/bin/env python3
"""Python runner and input validator for dgt-pdpd-crossborder-tia-dossier."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "084",
  "slug": "dgt-pdpd-crossborder-tia-dossier",
  "title": "Lập Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA)",
  "description": "Lập Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA) khi sử dụng máy chủ cloud đặt tại nước ngoài, phần mềm SaaS quốc tế hoặc chia sẻ dữ liệu với công ty mẹ/đối tác ngoài lãnh thổ Việt Nam.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin Bên chuyển & Bên nhận",
      "detail": "Pháp nhân tại Việt Nam và danh sách công ty mẹ, nhà cung cấp Cloud/SaaS tại nước ngoài kèm quốc gia đặt máy chủ."
    },
    {
      "field": "Phạm vi dữ liệu chuyển đi",
      "detail": "Loại dữ liệu cá nhân (cơ bản/nhạy cảm), số lượng chủ thể dữ liệu ước tính và tần suất truyền tải."
    },
    {
      "field": "Hợp đồng/Thỏa thuận DPA",
      "detail": "Thỏa thuận xử lý dữ liệu (Data Processing Addendum) hoặc hợp đồng dịch vụ với nhà cung cấp nước ngoài."
    },
    {
      "field": "Chứng nhận bảo mật bên nhận",
      "detail": "Các chứng chỉ ISO 27001, SOC 2 Type II, cơ chế mã hóa đường truyền (TLS 1.3) và lưu trữ (AES-256) của bên nhận."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Nhận diện toàn bộ điểm chạm chuyển dữ liệu xuyên biên giới",
      "actions": [
        "Rà soát hạ tầng IT: máy chủ cloud, CDN, công cụ phân tích (Google Analytics), CRM, email marketing và phần mềm nhân sự có server ngoài Việt Nam.",
        "Xác định rõ trường hợp chuyển dữ liệu ra nước ngoài (bao gồm cả việc cho phép nhân sự ở nước ngoài truy cập từ xa vào database tại Việt Nam)."
      ]
    },
    {
      "stepTitle": "Kiểm tra căn cứ pháp lý và sự đồng ý của chủ thể dữ liệu",
      "actions": [
        "Đảm bảo trong Chính sách bảo mật và Consent đã thông báo rõ việc dữ liệu có thể được chuyển ra nước ngoài và nêu rõ mục đích.",
        "Thu thập văn bản đồng ý của chủ thể dữ liệu (nhân viên, khách hàng) trước khi thực hiện truyền tải."
      ]
    },
    {
      "stepTitle": "Rà soát và bổ sung Thỏa thuận xử lý dữ liệu (DPA)",
      "actions": [
        "Kiểm tra hợp đồng với bên nhận nước ngoài có điều khoản cam kết bảo mật, không tự ý chia sẻ cho bên thứ ba và hỗ trợ xóa/trích xuất dữ liệu khi có yêu cầu.",
        "Ký Phụ lục DPA hoặc Standard Contractual Clauses (SCC) nếu hợp đồng gốc chưa có điều khoản bảo vệ dữ liệu cá nhân."
      ]
    },
    {
      "stepTitle": "Soạn thảo Hồ sơ TIA theo mẫu quy định",
      "actions": [
        "Mô tả chi tiết mục đích chuyển, loại dữ liệu, quốc gia tiếp nhận, phương thức truyền tải và biện pháp mã hóa bảo vệ.",
        "Đánh giá rủi ro pháp lý tại quốc gia tiếp nhận và cam kết cơ chế bồi thường, xử lý sự cố."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ TIA tới Cục A05 và giám sát tuân thủ",
      "actions": [
        "Nộp bộ hồ sơ TIA kèm tài liệu chứng minh (DPA, bằng chứng sự đồng ý, ĐKKD) tới Cục A05 trong vòng 60 ngày kể từ ngày chuyển dữ liệu.",
        "Cập nhật lại hồ sơ nếu thay đổi nhà cung cấp Cloud/SaaS, thay đổi quốc gia đặt máy chủ hoặc ngừng chuyển dữ liệu."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc nhận diện: Chuyển dữ liệu ra nước ngoài bao gồm cả hành vi lưu trên Cloud nước ngoài VÀ hành vi cho phép cá nhân/tổ chức ở nước ngoài truy cập đọc dữ liệu từ Việt Nam.",
    "Thời hạn nộp TIA: Chậm nhất 60 ngày kể từ ngày bắt đầu chuyển dữ liệu cá nhân ra nước ngoài.",
    "Điều kiện tiên quyết: Phải có văn bản thỏa thuận ràng buộc trách nhiệm giữa Bên chuyển và Bên nhận (DPA)."
  ],
  "pitfalls": [
    "Cho rằng dùng Google Workspace, AWS Singapore hay HubSpot không phải là chuyển dữ liệu ra nước ngoài nên không lập TIA.",
    "Thiếu phụ lục DPA hoặc chỉ đính kèm điều khoản chung bằng tiếng Anh mà không có bản dịch/tóm tắt tiếng Việt phù hợp khi nộp A05.",
    "Không thông báo cho người lao động biết dữ liệu HR của họ được đồng bộ về máy chủ tập đoàn ở nước ngoài."
  ],
  "checklist": [
    "Danh mục các hệ thống, nhà cung cấp SaaS/Cloud có phát sinh chuyển dữ liệu ra nước ngoài.",
    "Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA) hoàn chỉnh theo mẫu nộp A05.",
    "Bộ Thỏa thuận xử lý dữ liệu (DPA) đã ký với bên nhận nước ngoài hoặc bản tải về DPA chính thức từ nhà cung cấp Cloud/SaaS.",
    "Bằng chứng thông báo và thu thập sự đồng ý của chủ thể dữ liệu về việc chuyển dữ liệu."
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
