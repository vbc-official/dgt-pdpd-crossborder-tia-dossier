#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="084"
SKILL_SLUG="dgt-pdpd-crossborder-tia-dossier"
REPO_URL="https://github.com/vbc-official/dgt-pdpd-crossborder-tia-dossier.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin Bên chuyển & Bên nhận" "Pháp nhân tại Việt Nam và danh sách công ty mẹ, nhà cung cấp Cloud/SaaS tại nước ngoài kèm quốc gia đặt máy chủ."
  printf '  - %s: %s\n' "Phạm vi dữ liệu chuyển đi" "Loại dữ liệu cá nhân (cơ bản/nhạy cảm), số lượng chủ thể dữ liệu ước tính và tần suất truyền tải."
  printf '  - %s: %s\n' "Hợp đồng/Thỏa thuận DPA" "Thỏa thuận xử lý dữ liệu (Data Processing Addendum) hoặc hợp đồng dịch vụ với nhà cung cấp nước ngoài."
  printf '  - %s: %s\n' "Chứng nhận bảo mật bên nhận" "Các chứng chỉ ISO 27001, SOC 2 Type II, cơ chế mã hóa đường truyền (TLS 1.3) và lưu trữ (AES-256) của bên nhận."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Danh mục các hệ thống, nhà cung cấp SaaS/Cloud có phát sinh chuyển dữ liệu ra nước ngoài."
  printf '%s\n' "2. [ ] Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA) hoàn chỉnh theo mẫu nộp A05."
  printf '%s\n' "3. [ ] Bộ Thỏa thuận xử lý dữ liệu (DPA) đã ký với bên nhận nước ngoài hoặc bản tải về DPA chính thức từ nhà cung cấp Cloud/SaaS."
  printf '%s\n' "4. [ ] Bằng chứng thông báo và thu thập sự đồng ý của chủ thể dữ liệu về việc chuyển dữ liệu."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --playbook)
    printf 'Workflow Playbook for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. Nhận diện toàn bộ điểm chạm chuyển dữ liệu xuyên biên giới"
  printf '   - %s\n' "Rà soát hạ tầng IT: máy chủ cloud, CDN, công cụ phân tích (Google Analytics), CRM, email marketing và phần mềm nhân sự có server ngoài Việt Nam."
  printf '   - %s\n' "Xác định rõ trường hợp chuyển dữ liệu ra nước ngoài (bao gồm cả việc cho phép nhân sự ở nước ngoài truy cập từ xa vào database tại Việt Nam)."
  printf '%s\n' "2. Kiểm tra căn cứ pháp lý và sự đồng ý của chủ thể dữ liệu"
  printf '   - %s\n' "Đảm bảo trong Chính sách bảo mật và Consent đã thông báo rõ việc dữ liệu có thể được chuyển ra nước ngoài và nêu rõ mục đích."
  printf '   - %s\n' "Thu thập văn bản đồng ý của chủ thể dữ liệu (nhân viên, khách hàng) trước khi thực hiện truyền tải."
  printf '%s\n' "3. Rà soát và bổ sung Thỏa thuận xử lý dữ liệu (DPA)"
  printf '   - %s\n' "Kiểm tra hợp đồng với bên nhận nước ngoài có điều khoản cam kết bảo mật, không tự ý chia sẻ cho bên thứ ba và hỗ trợ xóa/trích xuất dữ liệu khi có yêu cầu."
  printf '   - %s\n' "Ký Phụ lục DPA hoặc Standard Contractual Clauses (SCC) nếu hợp đồng gốc chưa có điều khoản bảo vệ dữ liệu cá nhân."
  printf '%s\n' "4. Soạn thảo Hồ sơ TIA theo mẫu quy định"
  printf '   - %s\n' "Mô tả chi tiết mục đích chuyển, loại dữ liệu, quốc gia tiếp nhận, phương thức truyền tải và biện pháp mã hóa bảo vệ."
  printf '   - %s\n' "Đánh giá rủi ro pháp lý tại quốc gia tiếp nhận và cam kết cơ chế bồi thường, xử lý sự cố."
  printf '%s\n' "5. Nộp hồ sơ TIA tới Cục A05 và giám sát tuân thủ"
  printf '   - %s\n' "Nộp bộ hồ sơ TIA kèm tài liệu chứng minh (DPA, bằng chứng sự đồng ý, ĐKKD) tới Cục A05 trong vòng 60 ngày kể từ ngày chuyển dữ liệu."
  printf '   - %s\n' "Cập nhật lại hồ sơ nếu thay đổi nhà cung cấp Cloud/SaaS, thay đổi quốc gia đặt máy chủ hoặc ngừng chuyển dữ liệu."
    printf '\nRules & Guardrails:\n'
  printf '  * %s\n' "Nguyên tắc nhận diện: Chuyển dữ liệu ra nước ngoài bao gồm cả hành vi lưu trên Cloud nước ngoài VÀ hành vi cho phép cá nhân/tổ chức ở nước ngoài truy cập đọc dữ liệu từ Việt Nam."
  printf '  * %s\n' "Thời hạn nộp TIA: Chậm nhất 60 ngày kể từ ngày bắt đầu chuyển dữ liệu cá nhân ra nước ngoài."
  printf '  * %s\n' "Điều kiện tiên quyết: Phải có văn bản thỏa thuận ràng buộc trách nhiệm giữa Bên chuyển và Bên nhận (DPA)."
    ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
