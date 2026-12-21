# Bài học: Sơ đồ tổng quan ngữ pháp (Grammar Map — 01 đến 10)

> **Chủ đề:** Bản đồ toàn bộ vault Grammar: 10 nhóm, quan hệ giữa chúng, và đường tra cứu khi gặp lỗi.
> **Tóm tắt:** Ngữ pháp không phải danh sách rời mà là **một cây**: từ loại → câu → thì → cấu trúc. Biết mình đang đứng ở đâu thì tra đúng bài.
> **Dạng:** Bài tra nhanh — mở khi không biết nên học gì tiếp.

---

## 1. Sơ đồ tổng quan

```mermaid
graph TD
    ROOT["NGỮ PHÁP TIẾNG ANH"]
    ROOT --> G01["01 · Nền tảng"]
    ROOT --> G02["02 · 12 thì"]
    ROOT --> G03["03 · Động từ"]
    ROOT --> G04["04 · Danh từ, đại từ, mạo từ"]
    ROOT --> G05["05 · Tính từ và trạng từ"]
    ROOT --> G06["06 · Giới từ và liên từ"]
    ROOT --> G07["07 · Cấu trúc câu"]
    ROOT --> G08["08 · Nâng cao"]
    ROOT --> G09["09 · Ôn tập và lỗi"]
    ROOT --> G10["10 · Từ vựng và chính tả"]

    G01 --> A1["Từ loại"]
    G01 --> A2["Thành phần câu"]
    G01 --> A3["Mẫu câu và loại câu"]

    G02 --> B1["Hiện tại"]
    G02 --> B2["Quá khứ"]
    G02 --> B3["Tương lai"]
    G02 --> B4["Phối hợp thì"]

    G03 --> C1["Trợ động từ và khuyết thiếu"]
    G03 --> C2["To V và V-ing"]
    G03 --> C3["Cụm động từ"]

    G04 --> D1["Số ít, số nhiều"]
    G04 --> D2["Mạo từ"]
    G04 --> D3["Lượng từ và đại từ"]

    G05 --> E1["Vị trí và thứ tự tính từ"]
    G05 --> E2["So sánh"]
    G05 --> E3["Trạng từ"]

    G06 --> F1["Giới từ"]
    G06 --> F2["Liên từ và từ nối"]

    G07 --> H1["Câu hỏi, mệnh lệnh"]
    G07 --> H2["Bị động và gián tiếp"]
    G07 --> H3["Điều kiện, wish"]
    G07 --> H4["Các loại mệnh đề"]

    G08 --> I1["Đảo ngữ và câu chẻ"]
    G08 --> I2["Giả định và sai khiến"]
    G08 --> I3["Tỉnh lược và song song"]

    G09 --> J1["Lỗi người Việt"]
    G09 --> J2["Cặp từ dễ nhầm"]
    G09 --> J3["Đề và kiểm tra"]

    G10 --> K1["Cấu tạo từ"]
    G10 --> K2["Số, ngày, giờ"]
    G10 --> K3["Viết hoa và chính tả"]

    G02 -.-> G07
    G03 -.-> G07
    G04 -.-> G05
    G06 -.-> G07
    G07 -.-> G08
```

> **Lưu ý:** Mũi tên nét đứt là **phụ thuộc**, không phải thứ tự học. Muốn hiểu câu bị động (07) phải có thì (02) và động từ (03) trước.

---

## 2. Bốn giai đoạn

| Giai đoạn | Nhóm | Câu hỏi phải trả lời được |
| --- | --- | --- |
| 🌱 **Nền móng** | 01 · 02 | Câu gồm những gì? 12 thì dùng khi nào? |
| 🌿 **Mở rộng** | 03 · 04 · 05 · 06 | Chia động từ, đếm danh từ, so sánh, nối câu thế nào? |
| 🌳 **Làm chủ câu** | 07 | Viết câu phức, bị động, gián tiếp, điều kiện ra sao? |
| 🏔️ **Nâng cao & Ôn** | 08 · 09 · 10 | Nhấn mạnh, đảo ngữ, sửa lỗi, viết đúng chính tả |

**Nguyên tắc:** không nhảy cóc. 80% lỗi ở giai đoạn 3 thực ra là lỗi giai đoạn 1–2 chưa chắc.

---

## 3. Gặp lỗi X thì xem bài Y

| Gặp lỗi này | Xem bài |
| --- | --- |
| Không nhớ công thức thì | [[Bảng công thức 12 thì]] |
| Không nhớ V2/V3 của động từ | [[Bảng động từ bất quy tắc]] |
| Lẫn thì khi kể chuyện | [[So sánh các thì]] |
| Sai thì trong câu gián tiếp | [[Sự phối hợp thì]] |
| Quên `-s`, nhầm số ít/số nhiều | [[Danh từ số ít và số nhiều]] |
| Dùng *many* với danh từ không đếm được | [[Danh từ đếm được và không đếm được]] |
| Bỏ *a/an*, dùng *the* bừa | [[Mạo từ]] |
| *some/any/few/little* sai | [[Từ hạn định và lượng từ]] |
| Chủ ngữ và động từ không hòa hợp | [[Hòa hợp chủ ngữ và động từ]] |
| Nhầm *bored/boring* | [[Tính từ đuôi -ed và -ing]] |
| So sánh sai (*more better*) | [[So sánh bằng, hơn, nhất]] |
| Sai *in/on/at* | [[Giới từ chỉ thời gian]], [[Giới từ chỉ nơi chốn và hướng]] |
| Không biết giới từ sau động từ | [[Giới từ đi với động từ, tính từ, danh từ]] |
| Câu bị động sai thì | [[Câu bị động]] |
| Lùi thì gián tiếp sai | [[Câu gián tiếp]] |
| Điều kiện lẫn loại | [[Câu điều kiện]] |
| *who/which/whose* | [[Mệnh đề quan hệ]] |
| Đảo ngữ sai trật tự | [[Đảo ngữ]] |
| Muốn nhấn mạnh một thành phần | [[Câu chẻ]], [[Nhấn mạnh với trợ động từ]] |
| Lỗi do dịch từ tiếng Việt | [[Lỗi thường gặp của người Việt]] |
| Nhầm cặp từ (*say/tell*…) | [[Các cặp dễ nhầm]] |
| Sai chính tả, viết hoa | [[Viết hoa và chính tả]] |

---

## 4. Checklist tự đánh giá

**🌱 Nền móng**
- [x] Kể tên 8 từ loại và chức năng mỗi loại
- [x] Phân biệt cụm từ và mệnh đề
- [x] Viết đúng 5 mẫu câu cơ bản
- [x] Chia đúng 12 thì ở thể khẳng định, phủ định, nghi vấn
- [x] Phân biệt hành động đơn, tiếp diễn, hoàn thành

**🌿 Mở rộng**
- [x] Dùng đúng *to V* và *V-ing* sau 20 động từ thông dụng
- [x] Chia đúng mạo từ trong một đoạn văn
- [x] Đếm đúng danh từ đếm được và không đếm được
- [x] So sánh đúng ba loại, kể cả bất quy tắc
- [x] Dùng đúng *in/on/at* cho thời gian và nơi chốn

**🌳 Làm chủ câu**
- [x] Đặt câu hỏi Yes/No, Wh-, câu hỏi đuôi
- [x] Chuyển câu chủ động sang bị động ở 5 thì chính
- [x] Kể lại lời nói ở dạng gián tiếp
- [x] Dùng đúng 4 loại câu điều kiện
- [x] Rút gọn được mệnh đề quan hệ

**🏔️ Nâng cao & Ôn**
- [x] Viết câu đảo ngữ với *never, hardly, not only*
- [x] Dùng câu chẻ để nhấn mạnh
- [x] Dùng *have/get sth done*
- [x] Sửa được 20 lỗi thường gặp của người Việt
- [x] Tự chấm đề 40 câu và biết chương nào còn yếu

> **Cách chấm:** đếm số ô tick. **15–20** = sẵn sàng dùng tiếng Anh; **10–14** = còn 2–3 lỗ hổng, xem bảng mục 3; **dưới 10** = quay lại giai đoạn 1.

---

## 5. Cách dùng sơ đồ

1. **Đang học mới:** đi từ trái sang phải theo mũi tên liền, không nhảy nhánh.
2. **Đang viết sai:** tra bảng mục 3 theo *triệu chứng*, không theo tên bài.
3. **Đang ôn thi:** đọc bảng công thức 12 thì + bảng động từ bất quy tắc, rồi làm đề ở nhóm 09.

> **Lưu ý:** Sơ đồ chỉ là bản đồ. Không đọc hết một lượt — mỗi lần chỉ mở đúng nhánh mình cần.

---

## 6. Kiểm tra nhanh

1. Muốn học câu bị động, cần nắm chắc hai nhóm nào trước?
2. Nhóm nào chứa bài về mạo từ?
3. Sai *more better* thì xem bài nào?
4. Bài nào dùng để tra nhanh công thức thì?
5. Nhóm 09 dùng để làm gì?
6. Nhóm 10 gồm những nội dung gì?

> [!success]- 👆 Bấm để xem đáp án
> 1. **02 · Thì** và **03 · Động từ** — bị động là *be* + V3, phụ thuộc cả hai.
> 2. **04 · Danh từ, đại từ, mạo từ**.
> 3. [[So sánh bằng, hơn, nhất]].
> 4. [[Bảng công thức 12 thì]].
> 5. Ôn tập, sửa lỗi và kiểm tra cuối lộ trình.
> 6. Cấu tạo từ, số/ngày/giờ, viết hoa và chính tả.

> 💡 **Mẹo nhận nhanh:** Khi không biết bắt đầu từ đâu, hỏi **"Tôi đang viết câu gì?"** — danh từ sai thì nhóm 04, động từ sai thì nhóm 02–03, nối câu sai thì nhóm 06–07.

---

## 7. Tóm tắt nhanh

- 10 nhóm, 4 giai đoạn: **nền móng → mở rộng → làm chủ câu → nâng cao**.
- Học theo **nhánh phụ thuộc**, không học theo danh sách phẳng.
- Bảng mục 3 là công cụ tra theo **triệu chứng lỗi**.
- Checklist mục 4 cho biết đang ở đâu, thiếu gì.
- Nhóm 09–10 là nơi quay lại sau khi học xong 01–08.

---

- 🗺️ Lộ trình: [[Lộ trình Ngữ pháp]]
- ⬅️ Bài trước: [[Bảng giới từ thông dụng]]
- ➡️ Bài sau: [[Tổng quan 8 từ loại]]
- 🔗 Liên quan: [[Lộ trình Ngữ pháp]], [[Bảng công thức 12 thì]], [[Kiểm tra cuối lộ trình]]

#grammar #tra-nhanh

---

🎚️ Phân loại theo trình độ CEFR: [[Trình độ CEFR]]
