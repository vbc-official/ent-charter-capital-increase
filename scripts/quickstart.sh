#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="007"
SKILL_SLUG="ent-charter-capital-increase"
REPO_URL="https://github.com/vbc-official/ent-charter-capital-increase.git"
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
  printf '  - %s: %s\n' "Thông tin vốn hiện tại và vốn tăng thêm" "Mức vốn điều lệ hiện tại, số vốn dự kiến tăng thêm và tổng vốn điều lệ mới sau khi tăng."
  printf '  - %s: %s\n' "Hình thức tăng vốn" "Tăng vốn góp của chủ sở hữu/thành viên hiện hữu, tiếp nhận thành viên mới, hoặc chào bán cổ phần (riêng lẻ/cổ đông hiện hữu)."
  printf '  - %s: %s\n' "Chứng từ góp vốn thực tế" "Ủy nhiệm chi/giấy báo có của ngân hàng (hoặc biên bản định giá tài sản nếu góp bằng tài sản) chứng minh vốn đã vào công ty."
  printf '  - %s: %s\n' "Cơ cấu sở hữu sau tăng vốn" "Tỷ lệ phần vốn góp/số lượng cổ phần mới của từng thành viên, cổ đông."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Nghị quyết/Quyết định và Biên bản họp thông qua phương án tăng vốn điều lệ."
  printf '%s\n' "2. [ ] Thông báo thay đổi nội dung đăng ký doanh nghiệp và Danh sách thành viên/cổ đông cập nhật."
  printf '%s\n' "3. [ ] Hướng dẫn nội dung chuyển khoản và bộ chứng từ chứng minh đã góp đủ vốn."
  printf '%s\n' "4. [ ] Checklist cập nhật Sổ thành viên/cổ đông và rà soát bậc lệ phí môn bài."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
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
