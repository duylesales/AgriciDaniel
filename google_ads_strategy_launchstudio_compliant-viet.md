# 🚀 V2: Chiến lược Google Ads & Khung kiểm toán Tuân thủ hoàn toàn
# 📋 V2: Chiến lược Google Ads Tuân thủ hoàn toàn

**Khách hàng:** Launch Studio — [launchstudio.eu](https://launchstudio.eu/)
**Ngày:** 12 tháng 07 năm 2026
**Phiên bản Framework:** Claude Ads AI Audit System (v1.5 AI Max/Andromeda-era)

---

## 1. Tóm tắt & Tuân thủ (Executive Summary & Compliance)

Chiến lược này đã được xây dựng lại từ đầu để tuân thủ nghiêm ngặt Checklist Kiểm toán Google Ads gồm 80 điểm, Thông số Quảng cáo (Creative Specs) năm 2026 và các hướng dẫn vận hành AI Max/PMax.

> [!IMPORTANT]
> **Các trụ cột Tuân thủ Cốt lõi đã được áp dụng:**
> 1. **Không sử dụng Đối sánh rộng (Broad Match) nếu không có Smart Bidding:** Loại bỏ hoàn toàn Broad match khỏi các giai đoạn đấu thầu thủ công/nhấp chuột.
> 2. **Chuẩn bị cho AI Max:** Tích hợp AI Brief và các kiểm soát Mở rộng URL Cuối cùng (FUE) cho đợt chuyển đổi sang AI Max sắp tới.
> 3. **Mật độ tối đa cho PMax:** Chỉ định chính xác kích thước thiết kế (1.91:1, 1:1, 4:5) để đáp ứng ngưỡng 20 hình ảnh.
> 4. **Hạ tầng Theo dõi:** Bắt buộc sử dụng Consent Mode v2, Chuyển đổi nâng cao (Enhanced Conversions) và DDA (Phân bổ theo hướng Dữ liệu).
> 5. **Phân loại Từ khóa phủ định:** Áp dụng cấu trúc 4 danh sách phủ định chia sẻ (Shared Negative Lists) theo chủ đề chỉ sử dụng đối sánh Chính xác/Cụm từ (Exact/Phrase).

---

## 2. Kiến trúc Chiến dịch (Campaign Architecture)

*Tách biệt nghiêm ngặt giữa Brand (Thương hiệu) và Non-Brand (Phi thương hiệu) để ngăn chặn việc tự ăn thịt từ khóa (Audit Rule G05).*

### Chiến dịch 1: `LS_Search_Brand_EU_All` (Bảo vệ Thương hiệu)
- **Mục tiêu:** Bảo vệ các từ khóa thương hiệu, nắm bắt ý định tìm kiếm cực cao.
- **Ngôn ngữ/Vị trí địa lý:** Tiếng Anh & Tiếng Hà Lan / Toàn khu vực Châu Âu.
- **Đấu thầu (Bidding):** Mục tiêu Tỷ lệ hiển thị (Target Impression Share - 95% vị trí đầu trang).
- **Ngân sách:** Không giới hạn (thường rất rẻ).

### Chiến dịch 2: `LS_Search_NonBrand_NLBE_Dutch` (Thu hút khách hàng mới)
- **Mục tiêu:** Tạo khách hàng tiềm năng tại các thị trường chính.
- **Ngôn ngữ/Vị trí địa lý:** Tiếng Hà Lan / Hà Lan & Bỉ (Chỉ nhắm mục tiêu "Sự hiện diện - Presence Only" - Rule G11).
- **Giai đoạn Đấu thầu 1 (<15 chuyển đổi):** Tối đa hóa số nhấp chuột (Maximize Clicks) - Chỉ dùng Đối sánh Cụm từ/Chính xác.
- **Giai đoạn Đấu thầu 2 (15-49 chuyển đổi):** Tối đa hóa Lượt chuyển đổi (Maximize Conversions).
- **Giai đoạn Đấu thầu 3 (50+ chuyển đổi):** tCPA + AI Max cho Tìm kiếm.
- **Mạng (Network):** BẬT Đối tác tìm kiếm, TẮT Mạng hiển thị (Rule G12).

### Chiến dịch 3: `LS_Search_NonBrand_EU_English` (Thu hút khách hàng mới)
- **Mục tiêu:** Tạo khách hàng tiềm năng rộng hơn tại Châu Âu.
- **Ngôn ngữ/Vị trí địa lý:** Tiếng Anh / Các trung tâm công nghệ Châu Âu (Đức, Anh, Ireland, Thụy Điển, Đan Mạch) - "Presence Only".
- **Đấu thầu & Mạng:** Giống Chiến dịch 2.

### Chiến dịch 4: `LS_PMax_LaunchStudio` (Mở rộng & Tiếp thị lại)
- **Mục tiêu:** Chuyển đổi chéo mạng (thay thế cho Hiển thị/Khám phá).
- **Điều kiện tiên quyết:** Cần ≥30 chuyển đổi/tháng trong tài khoản để kích hoạt (Rule G31).
- **Loại trừ Thương hiệu (Brand Exclusions):** Được áp dụng ở cấp chiến dịch (Rule G07).

---

## 3. Chiến lược Từ khóa & Phủ định Nghiêm ngặt

> [!WARNING]
> **Quy tắc Đối sánh rộng (Rule G17):** KHÔNG sử dụng các từ khóa Đối sánh rộng (Broad match) cho đến khi các chiến dịch đạt 50+ chuyển đổi và Smart Bidding (Đấu thầu thông minh) được kích hoạt đầy đủ. Hiện tại chỉ sử dụng Đối sánh Cụm từ `""` và Chính xác `[]`.

### 3.1 Từ khóa Mục tiêu (Non-Brand)

**Nhóm quảng cáo 1: Fix lỗi Công cụ AI (Tiếng Hà Lan)**
- `"Lovable ontwikkelaar inhuren"` (Cụm từ)
- `"Cursor AI developer"` (Cụm từ)
- `"AI prototype productieklaar"` (Cụm từ)
- `[lovable developer]` (Chính xác)
- `[cursor ai bureau]` (Chính xác)

**Nhóm quảng cáo 1: Fix lỗi Công cụ AI (Tiếng Anh)**
- `"hire Lovable developer"` (Cụm từ)
- `"Cursor AI dev for hire"` (Cụm từ)
- `"AI prototype production ready"` (Cụm từ)
- `[lovable developer for hire]` (Chính xác)
- `[cursor ai agency]` (Chính xác)

*(Lưu ý: Tối đa 10 từ khóa mỗi Nhóm quảng cáo để duy trì Tính nhất quán của Chủ đề cao - Rule G03)*

### 3.2 Danh sách Từ khóa Phủ định Chia sẻ (Shared Negative Lists)

*Phải được áp dụng ở cấp Tài khoản. Không sử dụng Đối sánh rộng cho các từ khóa phủ định (Audit Rule: SKILL.md).*

**Danh sách 1: Cung cấp thông tin (Chính xác/Cụm từ)**
- `[gratis]`, `[free]`, `"how to"`, `"hoe gebruik je"`, `"tutorial"`, `"youtube"`, `"learn"`

**Danh sách 2: Người tìm việc (Chính xác/Cụm từ)**
- `[vacature]`, `"job"`, `"salary"`, `"salaris"`, `"internship"`, `"stage"`

**Danh sách 3: Đối thủ cạnh tranh & Tự làm (Chính xác/Cụm từ)**
- `"Bubble.io"`, `"Webflow"`, `"Flutterflow"`, `"WordPress theme"`, `"zelf bouwen"`, `"DIY"`

**Danh sách 4: Ý định miễn phí (Chính xác/Cụm từ)**
- `"download"`, `"install"`, `"crack"`, `"torrent"`

---

## 4. Đặc tả Sáng tạo & Quảng cáo (Tiêu chuẩn 2026)

### 4.1 Quảng cáo tìm kiếm thích ứng (RSA) — Rule G27/G28

*Yêu cầu tối thiểu 8 Dòng tiêu đề (Headlines), 3 Nội dung mô tả (Descriptions). Hướng tới Độ mạnh Quảng cáo "Rất tốt" (Excellent).*

**Đặc tả RSA Tiếng Anh (12 Headlines, 4 Descriptions)**
*Headlines (Tối đa 30 ký tự):*
1. Built with AI? We Launch It
2. Prototype → Production Fast
3. Fixed Price from €800
4. Live in 1-3 Weeks
5. Skip the €50K Agency Quote
6. Fix Lovable & Cursor Code
7. Stripe, Auth & DB Handled
8. Free Quote Within 1 Day
9. 20+ AI Founders Launched
10. You Keep 100% of Your Code
11. 11 Years Engineering Exp.
12. No Rebuild — Just Launch

*Descriptions (Tối đa 90 ký tự):*
1. Your Lovable or Cursor prototype looks great but isn't production-ready? We fix the backend.
2. Fixed price, no surprises. Live in 1-3 weeks. All code stays yours. Request a quote today.
3. An agency wanted €50K+ to rebuild everything. We keep your frontend. Fix only what's needed.
4. Security, Stripe webhooks, database & hosting done right. Free 15-minute consultation.

### 4.2 Đặc tả Tạo tài sản Performance Max (Rule G31)

*Để đạt được Mật độ tối đa, bạn phải cung cấp 20 hình ảnh, 5 biểu trưng (logos), và video gốc.*

| Loại Tài sản | Tỷ lệ khung hình | Kích thước | Số lượng Tối đa | Ghi chú |
|------------|--------------|------------|-----------|-------|
| Hình chữ nhật ngang | 1.91:1 | `1200x628` | ~7 | Bắt buộc. "Bố cục ngang, nền sạch, không có chữ chèn lên". |
| Vuông | 1:1 | `1200x1200` | ~7 | Bắt buộc. Dành cho các vị trí Google Discover/Feed. |
| Dọc | 4:5 | `960x1200` | ~6 | Ưu tiên cao. Tối ưu hóa cho di động. |
| Logo ngang | 4:1 | `1200x300` | ≥1 | Logo ngang của Launch Studio. |
| Logo vuông | 1:1 | `1200x1200` | ≥1 | Logo biểu tượng của Launch Studio. |
| Video | 16:9, 1:1, 9:16| HD | ≥1 gốc | Không phụ thuộc vào video tự động tạo. |

---

## 5. AI Max cho Tìm kiếm: Kiểm tra trước khi Mở rộng (Migration Pre-flight)

*Đề chuẩn bị cho AI Max (thay thế cho DSA vào cuối năm 2026), chúng ta phải thiết lập AI Brief và các kiểm soát mở rộng URL.*

### 5.1 AI Brief (Ngữ cảnh Thương hiệu đầu vào)
- **Tên Doanh nghiệp:** Launch Studio
- **Tuyên bố Giá trị (Value Proposition):** Chúng tôi giúp các nhà sáng lập AI biến các bản thử nghiệm Cursor, Lovable và Bolt thành các ứng dụng web sẵn sàng ra mắt trong 1-3 tuần với mức giá cố định bắt đầu từ €800. Chúng tôi không xây dựng lại từ đầu; chúng tôi sửa chữa xác thực, cơ sở dữ liệu, Stripe và triển khai.
- **Khách hàng Mục tiêu:** Nhà sáng lập độc lập (Solo-founders), indie hackers và các nhà sáng lập phi kỹ thuật ở Châu Âu.
- **Chủ đề Bị cấm / Giọng điệu:** Không sử dụng các từ như "Doanh nghiệp lớn" (Enterprise), "Phần mềm doanh nghiệp" (Corporate Software), "Phát triển Ứng dụng Tùy chỉnh từ đầu" hoặc "Gia công nước ngoài". Giọng điệu nên hiện đại, trực tiếp và am hiểu công nghệ.

### 5.2 Các Kiểm soát Mở rộng URL Cuối cùng (FUE)
- **Cài đặt Mở rộng:** Bật (để cho phép AI gửi lưu lượng truy cập đến các phần gói dịch vụ cụ thể).
- **Loại trừ URL:**
  - `https://launchstudio.eu/wp-admin/*`
  - `https://launchstudio.eu/privacy-policy/`
  - `https://launchstudio.eu/terms/`

---

## 6. Theo dõi Chuyển đổi & Cơ sở Hạ tầng (Rule G42-G49)

> [!CAUTION]
> **Checklist Độ chính xác Dữ liệu:**

1. **Consent Mode v2:** PHẢI được triển khai (Chế độ Nâng cao). Nếu không có tính năng này, 15-25% chuyển đổi tại EU sẽ bị mất lặng lẽ do các quy định về quyền riêng tư của EEA.
2. **Chuyển đổi Nâng cao (Enhanced Conversions):** PHẢI được bật. Các địa chỉ email được mã hóa từ các form `contact-form-7` phải được gửi đến Google để phục hồi các chuyển đổi chéo thiết bị.
3. **Mô hình Phân bổ (Attribution Model):** Phân bổ theo hướng Dữ liệu (DDA) là tùy chọn mặc định bắt buộc. Nhấp chuột cuối cùng, Tuyến tính và Giảm dần theo thời gian đều bị loại bỏ.
4. **Sự kiện Chính (Primary) vs Phụ (Secondary):**
   - `Submit Contact Form (Nhận Báo giá)` = **Chính** (Đấu thầu tối ưu hóa cho sự kiện này).
   - `Tải Checklist` = **Phụ** (Chỉ để quan sát).
   - `Tương tác với Công cụ tính giá` = **Phụ** (Chỉ để quan sát).
5. **Không Đếm trùng lặp:** Đảm bảo quá trình nhập dữ liệu GA4 và các thẻ Google Ads gốc không đếm trùng lặp cùng một lần gửi form liên hệ (Rule G-CT1).

---

## Bảng Checklist Triển khai (Implementation Checklist)

- [ ] Vô hiệu hóa Mạng hiển thị trên các chiến dịch Tìm kiếm (G12)
- [ ] Đặt Nhắm mục tiêu Vị trí thành "Sự hiện diện (Presence): Những người ở các vị trí được nhắm mục tiêu của bạn" (G11)
- [ ] Cấu hình danh sách Từ khóa phủ định cấp Tài khoản (G15)
- [ ] Bật Chuyển đổi Nâng cao (Enhanced Conversions) trong phần Cài đặt (G43)
- [ ] Đảm bảo 4+ Sitelinks (Liên kết trang web) và 4+ Callouts (Chú thích) được thêm vào mỗi chiến dịch (G50, G51)
- [ ] Tạm dừng bất kỳ từ khóa Đối sánh rộng nào nếu tài khoản có <50 chuyển đổi (G17)
