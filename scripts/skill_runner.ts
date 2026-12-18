import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
