# Lập Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA)

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Kho độc lập:** `vbc-official/dgt-pdpd-crossborder-tia-dossier` | **Giấy phép:** MIT

Lập Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA) khi sử dụng máy chủ cloud đặt tại nước ngoài, phần mềm SaaS quốc tế hoặc chia sẻ dữ liệu với công ty mẹ/đối tác ngoài lãnh thổ Việt Nam.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp lưu trữ dữ liệu người dùng Việt Nam trên AWS/GCP/Azure đặt tại Singapore, Mỹ, Nhật hoặc dùng SaaS quốc tế (HubSpot, Salesforce, Slack...).
- Công ty FDI hoặc tập đoàn đa quốc gia chuyển dữ liệu nhân sự, khách hàng về trụ sở chính ở nước ngoài.
- Cần nộp hồ sơ TIA cho Cục A05 trong vòng 60 ngày kể từ ngày chuyển dữ liệu ra nước ngoài.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `dgt-pdpd-crossborder-tia-dossier` để thực hiện: Lập Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Bảo vệ dữ liệu cá nhân 2025 - quy định về điều kiện và nghĩa vụ đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài.
- Nghị định hướng dẫn về mẫu Hồ sơ đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài nộp Cục A05.
- Quy định về thỏa thuận ràng buộc trách nhiệm (DPA/SCC) giữa Bên chuyển dữ liệu tại Việt Nam và Bên nhận dữ liệu ở nước ngoài.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin Bên chuyển & Bên nhận** | Pháp nhân tại Việt Nam và danh sách công ty mẹ, nhà cung cấp Cloud/SaaS tại nước ngoài kèm quốc gia đặt máy chủ. |
| **Phạm vi dữ liệu chuyển đi** | Loại dữ liệu cá nhân (cơ bản/nhạy cảm), số lượng chủ thể dữ liệu ước tính và tần suất truyền tải. |
| **Hợp đồng/Thỏa thuận DPA** | Thỏa thuận xử lý dữ liệu (Data Processing Addendum) hoặc hợp đồng dịch vụ với nhà cung cấp nước ngoài. |
| **Chứng nhận bảo mật bên nhận** | Các chứng chỉ ISO 27001, SOC 2 Type II, cơ chế mã hóa đường truyền (TLS 1.3) và lưu trữ (AES-256) của bên nhận. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin Bên chuyển & Bên nhận": "<Pháp nhân tại Việt Nam và danh sách công ty mẹ, >",
  "Phạm vi dữ liệu chuyển đi": "<Loại dữ liệu cá nhân (cơ bản/nhạy cảm), số lượng>",
  "Hợp đồng/Thỏa thuận DPA": "<Thỏa thuận xử lý dữ liệu (Data Processing Addend>",
  "Chứng nhận bảo mật bên nhận": "<Các chứng chỉ ISO 27001, SOC 2 Type II, cơ chế m>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Nhận diện toàn bộ điểm chạm chuyển dữ liệu xuyên biên giới
  - Rà soát hạ tầng IT: máy chủ cloud, CDN, công cụ phân tích (Google Analytics), CRM, email marketing và phần mềm nhân sự có server ngoài Việt Nam.
  - Xác định rõ trường hợp chuyển dữ liệu ra nước ngoài (bao gồm cả việc cho phép nhân sự ở nước ngoài truy cập từ xa vào database tại Việt Nam).

### Bước 2: Kiểm tra căn cứ pháp lý và sự đồng ý của chủ thể dữ liệu
  - Đảm bảo trong Chính sách bảo mật và Consent đã thông báo rõ việc dữ liệu có thể được chuyển ra nước ngoài và nêu rõ mục đích.
  - Thu thập văn bản đồng ý của chủ thể dữ liệu (nhân viên, khách hàng) trước khi thực hiện truyền tải.

### Bước 3: Rà soát và bổ sung Thỏa thuận xử lý dữ liệu (DPA)
  - Kiểm tra hợp đồng với bên nhận nước ngoài có điều khoản cam kết bảo mật, không tự ý chia sẻ cho bên thứ ba và hỗ trợ xóa/trích xuất dữ liệu khi có yêu cầu.
  - Ký Phụ lục DPA hoặc Standard Contractual Clauses (SCC) nếu hợp đồng gốc chưa có điều khoản bảo vệ dữ liệu cá nhân.

### Bước 4: Soạn thảo Hồ sơ TIA theo mẫu quy định
  - Mô tả chi tiết mục đích chuyển, loại dữ liệu, quốc gia tiếp nhận, phương thức truyền tải và biện pháp mã hóa bảo vệ.
  - Đánh giá rủi ro pháp lý tại quốc gia tiếp nhận và cam kết cơ chế bồi thường, xử lý sự cố.

### Bước 5: Nộp hồ sơ TIA tới Cục A05 và giám sát tuân thủ
  - Nộp bộ hồ sơ TIA kèm tài liệu chứng minh (DPA, bằng chứng sự đồng ý, ĐKKD) tới Cục A05 trong vòng 60 ngày kể từ ngày chuyển dữ liệu.
  - Cập nhật lại hồ sơ nếu thay đổi nhà cung cấp Cloud/SaaS, thay đổi quốc gia đặt máy chủ hoặc ngừng chuyển dữ liệu.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc nhận diện: Chuyển dữ liệu ra nước ngoài bao gồm cả hành vi lưu trên Cloud nước ngoài VÀ hành vi cho phép cá nhân/tổ chức ở nước ngoài truy cập đọc dữ liệu từ Việt Nam.
- Thời hạn nộp TIA: Chậm nhất 60 ngày kể từ ngày bắt đầu chuyển dữ liệu cá nhân ra nước ngoài.
- Điều kiện tiên quyết: Phải có văn bản thỏa thuận ràng buộc trách nhiệm giữa Bên chuyển và Bên nhận (DPA).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Cho rằng dùng Google Workspace, AWS Singapore hay HubSpot không phải là chuyển dữ liệu ra nước ngoài nên không lập TIA.
- [!] Thiếu phụ lục DPA hoặc chỉ đính kèm điều khoản chung bằng tiếng Anh mà không có bản dịch/tóm tắt tiếng Việt phù hợp khi nộp A05.
- [!] Không thông báo cho người lao động biết dữ liệu HR của họ được đồng bộ về máy chủ tập đoàn ở nước ngoài.

### Checklist đầu ra bắt buộc
- [ ] Danh mục các hệ thống, nhà cung cấp SaaS/Cloud có phát sinh chuyển dữ liệu ra nước ngoài.
- [ ] Hồ sơ Đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (TIA) hoàn chỉnh theo mẫu nộp A05.
- [ ] Bộ Thỏa thuận xử lý dữ liệu (DPA) đã ký với bên nhận nước ngoài hoặc bản tải về DPA chính thức từ nhà cung cấp Cloud/SaaS.
- [ ] Bằng chứng thông báo và thu thập sự đồng ý của chủ thể dữ liệu về việc chuyển dữ liệu.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/dgt-pdpd-crossborder-tia-dossier.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\dgt-pdpd-crossborder-tia-dossier` (Windows) hoặc `~/.gemini/config/plugins/dgt-pdpd-crossborder-tia-dossier` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/dgt-pdpd-crossborder-tia-dossier/` vào `.agents/skills/dgt-pdpd-crossborder-tia-dossier` hoặc `.claude/skills/dgt-pdpd-crossborder-tia-dossier`.

### Cấu trúc tệp trong Repository
```text
dgt-pdpd-crossborder-tia-dossier/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/dgt-pdpd-crossborder-tia-dossier/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
