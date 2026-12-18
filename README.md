# Thủ tục tăng vốn điều lệ và xác nhận góp vốn đủ hạn

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Kho độc lập:** `vbc-official/ent-charter-capital-increase` | **Giấy phép:** MIT

Hướng dẫn lập hồ sơ tăng vốn điều lệ cho Công ty TNHH và Công ty Cổ phần, lựa chọn phương thức góp vốn hợp pháp, theo dõi chứng từ ngân hàng và đăng ký thay đổi đúng thời hạn 10 ngày.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thủ tục tăng vốn điều lệ và xác nhận góp vốn đủ hạn** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp cần tăng vốn điều lệ để mở rộng quy mô, đáp ứng điều kiện đấu thầu, vay vốn ngân hàng hoặc bổ sung ngành nghề yêu cầu vốn pháp định.
- Thành viên hiện hữu góp thêm vốn, tiếp nhận thành viên mới hoặc cổ đông mua thêm cổ phần chào bán.
- Cần hướng dẫn chứng từ chứng minh đã góp đủ vốn tăng thêm trước khi nộp hồ sơ đăng ký thay đổi.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ent-charter-capital-increase` để thực hiện: Thủ tục tăng vốn điều lệ và xác nhận góp vốn đủ hạn."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thủ tục tăng vốn điều lệ và xác nhận góp vốn đủ hạn."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thủ tục tăng vốn điều lệ và xác nhận góp vốn đủ hạn."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Doanh nghiệp số 59/2020/QH14 (Điều 68 đối với Công ty TNHH 2TV, Điều 87 đối với Công ty TNHH 1TV, Điều 123-126 đối với Công ty Cổ phần).
- Nghị định hướng dẫn về đăng ký doanh nghiệp hiện hành.
- Nghị định 222/2013/NĐ-CP và Thông tư 09/2015/TT-BTC về thanh toán bằng tiền mặt và chuyển khoản khi góp vốn.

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
| **Thông tin vốn hiện tại và vốn tăng thêm** | Mức vốn điều lệ hiện tại, số vốn dự kiến tăng thêm và tổng vốn điều lệ mới sau khi tăng. |
| **Hình thức tăng vốn** | Tăng vốn góp của chủ sở hữu/thành viên hiện hữu, tiếp nhận thành viên mới, hoặc chào bán cổ phần (riêng lẻ/cổ đông hiện hữu). |
| **Chứng từ góp vốn thực tế** | Ủy nhiệm chi/giấy báo có của ngân hàng (hoặc biên bản định giá tài sản nếu góp bằng tài sản) chứng minh vốn đã vào công ty. |
| **Cơ cấu sở hữu sau tăng vốn** | Tỷ lệ phần vốn góp/số lượng cổ phần mới của từng thành viên, cổ đông. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin vốn hiện tại và vốn tăng thêm": "<Mức vốn điều lệ hiện tại, số vốn dự kiến tăng th>",
  "Hình thức tăng vốn": "<Tăng vốn góp của chủ sở hữu/thành viên hiện hữu,>",
  "Chứng từ góp vốn thực tế": "<Ủy nhiệm chi/giấy báo có của ngân hàng (hoặc biê>",
  "Cơ cấu sở hữu sau tăng vốn": "<Tỷ lệ phần vốn góp/số lượng cổ phần mới của từng>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Lập phương án tăng vốn và thông qua nội bộ
  - Xác định phương thức tăng vốn phù hợp với loại hình doanh nghiệp (TNHH 1TV, TNHH 2TV, Cổ phần).
  - Tổ chức họp và ban hành Quyết định/Nghị quyết thông qua phương án tăng vốn điều lệ.

### Bước 2: Thực hiện góp vốn và hoàn thiện chứng từ chứng minh
  - Chuyển khoản phần vốn góp tăng thêm vào tài khoản thanh toán của công ty với nội dung ghi rõ 'Gop von tang von dieu le'.
  - Đối với Công ty Cổ phần hoặc TNHH tăng vốn bằng tài sản, lập biên bản giao nhận và chứng thư/biên bản định giá tài sản theo quy định.

### Bước 3: Soạn thảo bộ hồ sơ đăng ký tăng vốn điều lệ
  - Lập Thông báo thay đổi nội dung đăng ký doanh nghiệp.
  - Kèm theo Quyết định, Biên bản họp, Danh sách thành viên mới (nếu TNHH 2TV) và bản sao văn bản xác nhận việc đã góp đủ vốn hoặc hợp đồng chuyển nhượng/chào bán.

### Bước 4: Nộp hồ sơ trong thời hạn 10 ngày kể từ ngày hoàn thành tăng vốn
  - Nộp hồ sơ trực tuyến qua Cổng thông tin quốc gia về đăng ký doanh nghiệp.
  - Nhận Giấy chứng nhận ĐKDN mới ghi nhận mức vốn điều lệ mới.

### Bước 5: Cập nhật sổ nội bộ và nghĩa vụ thuế liên quan
  - Cập nhật Sổ đăng ký thành viên/Sổ đăng ký cổ đông và cấp Giấy chứng nhận phần vốn góp/cổ phần mới.
  - Kiểm tra bậc lệ phí môn bài (nếu tăng vốn từ <= 10 tỷ lên > 10 tỷ) để kê khai bổ sung theo quy định hiện hành và lưu chứng từ góp vốn phục vụ kiểm tra thuế.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc giao dịch góp vốn: Các doanh nghiệp không sử dụng tiền mặt khi thanh toán các giao dịch góp vốn và mua bán, chuyển nhượng phần vốn góp vào doanh nghiệp khác (bắt buộc qua ngân hàng).
- Thời hạn đăng ký: Trong vòng 10 ngày kể từ ngày hoàn thành việc tăng vốn điều lệ (tính từ ngày tiền vốn góp vào đủ tài khoản công ty).
- Lưu ý tỷ lệ sở hữu: Nếu tăng vốn làm phát sinh thành viên/cổ đông mới, kiểm tra có làm thay đổi từ TNHH 1TV sang TNHH 2TV hay không để làm hồ sơ chuyển đổi loại hình tương ứng.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nộp hồ sơ tăng vốn trên giấy tờ nhưng thực tế các thành viên chưa chuyển tiền góp vốn vào tài khoản công ty (vốn ảo), dẫn đến bị loại chi phí lãi vay khi quyết toán thuế TNDN.
- [!] Nộp tiền mặt vào tài khoản công ty thay vì chuyển khoản từ tài khoản cá nhân/tổ chức góp vốn.
- [!] Quên nộp hồ sơ trong 10 ngày sau khi đã nhận tiền góp vốn dẫn đến bị phạt vi phạm hành chính.

### Checklist đầu ra bắt buộc
- [ ] Nghị quyết/Quyết định và Biên bản họp thông qua phương án tăng vốn điều lệ.
- [ ] Thông báo thay đổi nội dung đăng ký doanh nghiệp và Danh sách thành viên/cổ đông cập nhật.
- [ ] Hướng dẫn nội dung chuyển khoản và bộ chứng từ chứng minh đã góp đủ vốn.
- [ ] Checklist cập nhật Sổ thành viên/cổ đông và rà soát bậc lệ phí môn bài.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ent-charter-capital-increase.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ent-charter-capital-increase` (Windows) hoặc `~/.gemini/config/plugins/ent-charter-capital-increase` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ent-charter-capital-increase/` vào `.agents/skills/ent-charter-capital-increase` hoặc `.claude/skills/ent-charter-capital-increase`.

### Cấu trúc tệp trong Repository
```text
ent-charter-capital-increase/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ent-charter-capital-increase/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
