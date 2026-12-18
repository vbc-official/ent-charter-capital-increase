#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
