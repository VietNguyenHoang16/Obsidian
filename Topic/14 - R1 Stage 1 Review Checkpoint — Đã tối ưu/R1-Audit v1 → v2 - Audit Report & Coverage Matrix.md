---
title: "R1-Audit v1 → v2 - Audit Report & Coverage Matrix"
unit: "R1"
topic: "Stage 1 Review Checkpoint"
level: "B2 - C1"
type: "review"
status: "shipped"
priority: "Essential"
tags:
  - english
  - unit/r1
  - review
  - audit
  - checkpoint/stage-1
created: 2026-12-25
updated: 2026-12-31
---

# R1-Audit v1 → v2 · Audit Report & Coverage Matrix

**Purpose:** Ghi lại kết quả audit độc lập cho R1 (bản v1), phần **kiểm chứng bằng số đo**, coverage matrix trước/sau, 8 workstream nâng cấp lên v2, và **trạng thái triển khai thực tế** (§6–§7). Mọi con số dưới đây đo trên file thật, không ước lượng.

**Navigation:** [[R1-00 Dashboard]] · [[R1-01 Stage 1 Comprehensive Retrieval Review]] · [[R1-02 Stage 1 Self-Assessment & Mastery Checkpoint]] · [[R1-03 Stage 1 Retest — Form B]]

---

## 1 · Kết luận audit và kiểm chứng

| # | Kết luận audit | Phán quyết | Số đo thực tế (v1) |
|---|---|---|---|
| 1 | 30 MCQ chưa đủ; T01/T02/T03 chỉ 1 câu/unit | **Đúng** | F01 3 · T01 1 · F02 2 · T06 2 · F03 2 · T05 2 · F04 5 · T03 1 · F11 3 · T02 1 · T04 3 · T09 3 · T08 2 |
| 2 | Answer-length bias quay lại | **Đúng hướng — số liệu audit sai** | Audit ghi 51,9% và "27 câu / 14 câu". Đo lại: **17** câu có duy nhất 1 phương án dài nhất, **12** trong đó là đáp án đúng → **40,0%** tổng số câu (70,6% nhóm 17 câu) |
| 3 | Q17/Q24/Q25 làm lộ đáp án, distractor "lộ liễu" | **Đúng một phần** | Distractor không lộ về nghĩa (đều là bẫy thật). Lỗi là **bất đối xứng độ dài**: Q17 22 từ vs 6–8 · Q24 11 vs 1–4 · Q25 22 vs 7–11 |
| 4 | Q27 thêm "some"; Q28 mất *encouraged* | **Đúng** | Q27 "part-time staff" → "**some** part-time staff". Q28 "are encouraged to" → "can choose to" |
| 5 | Điều kiện ✅🟡🔴 chồng lấn; tự hạ RED→YELLOW | **Đúng** | Ví dụ 22/30 (YELLOW) + 17/26 (RED) thỏa cả hai; R1-02 ghi "sau lần làm lại… chuyển sang 🟡" |
| 6 | Prompt 2 phủ 11/13 unit, thiếu F04 & F11 | **Đúng — bug** | A: F01/F02/F03 · B: T01/T06/T05/T03 · C: T02/T04/T09/T08 |
| 7 | Legend A/B/C/D mâu thuẫn thứ tự phương án | **Đúng — bug** | Legend A=Form nhưng Q1 có A=Word choice |
| 8 | Thiên nhận diện hơn chuyển giao; thiếu câu đa unit | **Đúng** | Chỉ ~3 câu đa unit; §4 (cặp dễ lẫn) thiếu dòng cho F02, T01, T02 |
| 9 | Làm lại đúng 30 câu đo trí nhớ đáp án | **Đúng** | Yêu cầu retest bằng chính Form A |
| 10 | Giữ nguyên kiến trúc và điểm mạnh | **Đồng ý** | §1 retrieval · §2–§3 bảng nối · §4 pairs · Error Log · mapping câu sai → note · register ladder · lịch 1·3·7·14·30 |

**Đối chiếu chéo số liệu length bias (cùng metric "đáp án = phương án dài nhất duy nhất"):**

| Bộ | Số câu | Đáp án là phương án dài nhất duy nhất | Tỷ lệ |
|---|---|---|---|
| T05 (v1, cũ) | 95 | 44 | **46,3%** |
| R1-01 (v1) | 30 | 12 | **40,0%** |
| T09 | 92 | 19 | 20,7% |
| T08 | 89 | 17 | 19,1% |

→ R1 v1 tệ hơn T08/T09 nhưng **chưa bằng T05**. Vì vậy phạm vi sửa của đợt này là R1; T05 được ghi nhận là nợ kỹ thuật riêng, không sửa trong PR này.

---

## 2 · Coverage matrix — v1 (as-is)

| Unit | MCQ trực tiếp | Mặt trong §4 | "I can…" | Prompt 2 | Kết luận |
|---|---|---|---|---|---|
| F01 | 3 | ✅ | 2 | A | OK |
| T01 | 1 | ❌ | 2 | B | thiếu |
| F02 | 2 | ❌ | 2 | A | thiếu §4 |
| T06 | 2 | ✅ | 2 | B | OK |
| F03 | 2 | ✅ | 2 | A | tạm |
| T05 | 2 | ✅ | 2 | B | tạm |
| F04 | 5 | ✅ | 2 | ❌ | bug speaking |
| T03 | 1 | ✅ | 2 | B | thiếu |
| F11 | 3 | ✅ | 2 | ❌ | bug speaking |
| T02 | 1 | ❌ | 2 | C | thiếu |
| T04 | 3 | ✅ | 2 | C | OK |
| T09 | 3 | ✅ | 2 | C | OK |
| T08 | 2 | ✅ | 2 | C | tạm |
| Đa unit | ~3 | — | — | — | thiếu |

---

## 3 · Coverage matrix — v2 (mục tiêu, đã triển khai)

Mỗi unit có **3 objective ID**, mỗi ID có **1 câu ở Form A và 1 câu song song ở Form B**.

| Unit | Objective IDs | Form A | Form B | Prompt 2 |
|---|---|---|---|---|
| F01 | a register · b ritual reply · c opener/exit | Q1–Q3 | Q1–Q3 | Phiên A |
| T01 | a timeline · b frequency · c temporary change | Q4–Q6 | Q4–Q6 | Phiên C |
| F02 | a reaction shade · b listener signal · c thinking time/shift | Q7–Q9 | Q7–Q9 | Phiên A |
| T06 | a conditions · b forecast · c easing + replan | Q10–Q12 | Q10–Q12 | Phiên C |
| F03 | a indirect form · b repeat by gap · c confirm/repair | Q13–Q15 | Q13–Q15 | Phiên A |
| T05 | a get on/off vs in/out · b transit · c delay/jam | Q16–Q18 | Q16–Q18 | Phiên C |
| F04 | a request distance · b refusal beats · c permission/invite | Q19–Q21 | Q19–Q21 | Phiên B |
| T03 | a customization · b allergy · c check/split | Q22–Q24 | Q22–Q24 | Phiên C |
| F11 | a word gap · b process · c recap fidelity | Q25–Q27 | Q25–Q27 | Phiên B |
| T02 | a layout · b rental terms · c faults | Q28–Q30 | Q28–Q30 | Phiên D |
| T04 | a size/try-on · b price value · c payment/returns | Q31–Q33 | Q31–Q33 | Phiên D |
| T09 | a symptoms · b care level · c pharmacy label | Q34–Q36 | Q34–Q36 | Phiên D |
| T08 | a closeness · b group plans · c reconnect/repair | Q37–Q39 | Q37–Q39 | Phiên D |
| Tích hợp I1–I6 | Transport+Weather+Plans · Restaurant+Allergy+Requests · Housing+Money+Negotiation · Social+Refusal+Repair · Health+Clarify+Paraphrase · Shopping+Faults+Complaint | Q40–Q45 | Q40–Q45 | Xen trong A–D |
| Đọc + paraphrase P1–P3 | scope/quantifier · modality/certainty · condition/degree | Q46–Q48 | Q46–Q48 | — |

**Tổng:** Form A 48 câu (39 + 6 + 3) · Form B 48 câu song song · R1-02 13 câu chẩn đoán.

---

## 4 · Tám workstream và cổng nghiệm thu

| WS | Nội dung | Cổng nghiệm thu (kiểm bằng `scripts/r1_audit.py`) |
|---|---|---|
| WS-1 | Bank 48 + 48, sàn 3 câu/unit/form | `per_unit_count >= 3`; tổng = 48 mỗi form |
| WS-2 | Kỹ nghệ distractor: cân độ dài, cùng khung câu, mỗi distractor truy được về một lỗi thật | `unique_longest <= 15%`; `ratio <= 1.6` cho mọi câu |
| WS-3 | Cổng QA tự động trước khi xuất file | script exit 0 |
| WS-4 | Sửa bảo toàn sắc thái (Q27/Q28 cũ) | 9 chiều paraphrase, mỗi câu chỉ đổi 1 chiều |
| WS-5 | Logic quyết định RED-first, không tự hạ RED | precedence rõ trong `R1-02` §4 |
| WS-6 | Speaking phủ 13/13 (thêm F04, F11) | 4 phiên, đủ 13 unit |
| WS-7 | Nhãn lỗi: bỏ A/B/C/D khỏi legend, 6 nhãn, luật lỗi trội | legend không có letter; mỗi câu 1 lỗi trội |
| WS-8 | 6 tình huống tích hợp + đoạn đọc + 3 câu paraphrase | Q40–Q48 tồn tại ở cả 2 form |

## 5 · Nợ kỹ thuật ghi nhận, không sửa trong đợt này

- **T05**: 46,3% câu có đáp án là phương án dài nhất duy nhất — cần một đợt audit riêng cho cả 13 unit Stage 1.
- **Phase 1.md**: **16 lượt** wikilink trỏ tới **10 dashboard chưa tạo** (F05 ×2, F06 ×5, F07, F08 ×2, F10, F14, T11, T12, T17, T18) — forward reference cho Stage 2/3, không phải link sai.
- **`R1-01` §4** (cặp dễ lẫn xuyên unit) chưa có cặp cho **F02, T01, T02** — §8 v2 đã đo ba unit này bằng 3 câu mỗi unit, nhưng phần bảng vẫn thiếu; bổ sung ở đợt sau, không sửa trong đợt v2.
- **9 câu chẩn đoán ở `R1-02` §2** dùng nhãn **Collocation** thay cho "word choice" cũ — đã đổi legend, nhưng các note unit cũ vẫn ghi "word choice" trong Error Log của chúng; hợp nhất khi có đợt audit toàn Stage.
- **7 file** còn checkbox `[x]` viết sẵn (`F01-00`, `T01-00`, `T01-05`, `T06-01`, `T06-03`, `T06-05`, `F03-01`) — có thể là tiến độ thật, cần người học xác nhận.

---

## 6 · Trạng thái triển khai — v2 đã ship (25/12/2026)

Chạy `python3 scripts/r1_audit.py` từ thư mục gốc vault: **exit 0 · All gates passed**.

| File | Câu | Chữ cái | Only-longest | Ratio cao nhất | Unit | Tích hợp |
|---|---|---|---|---|---|---|
| `R1-01` Form A | 48 | A12 · B12 · C11 · D13 | **2/48 (4.2%)** — Q15, Q34 | **1.57** (Q47) | 3 câu × 13 unit | 6 + 3 |
| `R1-03` Form B | 48 | A12 · B12 · C12 · D12 | **2/48 (4.2%)** — Q15, Q34 | **1.40** (Q1) | 3 câu × 13 unit | 6 + 3 |
| `R1-02` chẩn đoán | 13 | A3 · B4 · C4 · D2 | — (câu nhãn, không đo độ dài) | — | — | — |

| WS | Cổng | Kết quả | Bằng chứng |
|---|---|---|---|
| WS-1 | 48 + 48, sàn 3 câu/unit | **PASS** | §3 matrix; script `per_unit_count == 3` cho 13/13 unit ở cả hai form |
| WS-2 | distractor cân độ dài | **PASS** | only-longest 4.2% (ngưỡng 15%), ratio ≤ 1.57 (ngưỡng 1.6); mỗi distractor có một dòng lý do riêng trong callout |
| WS-3 | cổng QA chạy trước khi ghi file | **PASS** | `scripts/r1_audit.py` được chạy trên bản nháp `/tmp` **trước** khi copy vào vault; file chỉ vào vault sau khi exit 0 |
| WS-4 | paraphrase chỉ đổi 1 chiều | **PASS** | P1 scope/quantifier (Q46) · P2 modality/certainty (Q47) · P3 condition/degree (Q48); mỗi câu có 1 distractor "gần đúng" chỉ lệch một chiều |
| WS-5 | RED-first, không hạ RED | **PASS** | `R1-02` §4: Bước 1 RED (4 điều kiện) → Bước 2 GREEN (5 điều kiện) → Bước 3 YELLOW; RED chỉ được rời bằng Form B sau ≥ 7 ngày |
| WS-6 | speaking phủ 13/13 | **PASS** | `R1-02` §5: 4 phiên A (F01/F02/F03) · B (**F04/F11**) · C (T01/T06/T05/T03) · D (T02/T04/T09/T08) |
| WS-7 | bỏ A/B/C/D khỏi legend | **PASS** | `R1-02` §2: bảng 6 nhãn (Form · Lexical choice · Collocation · Naturalness · Register · Precision & nuance) + luật hoà "thay đổi nhỏ nhất", không phạt phân loại thứ hai bảo vệ được |
| WS-8 | 6 tình huống + đọc + 3 paraphrase | **PASS** | Q40–Q45 (I1–I6) và Q46–Q48 (P1–P3) ở **cả hai** form, khác bối cảnh |

**Kiểm tra liên kết:** 0 wikilink gãy trong 5 file của unit R1 (kể cả `[[R1-03 Stage 1 Retest — Form B]]` và `[[Review Plans]]` — cả hai đều tồn tại trong vault).

## 7 · Sai lệch so với kế hoạch, ghi lại thay vì giấu

1. **Chuỗi đáp án Form A** không trùng chuỗi sinh sẵn (`AADBDDCDB…`): bản viết ra là **A12 · B12 · C11 · D13**, lệch 1 chữ ở hai câu. Cổng định lượng vẫn đạt (|n/4 − count| ≤ 1, không có 3 câu liền cùng chữ), nên chuỗi sinh sẵn được coi là **công cụ**, không phải luật. Form B khớp đúng chuỗi đã sinh (`DCADBCDB…`, 12/12/12/12).
2. **`scripts/r1_audit.py` phải sửa 3 lỗi trong lúc chạy** — ghi lại vì đây là gate sẽ dùng lại: (a) `os.walk` unpack hai lần `_` khiến file ở gốc vault bị loại khỏi danh sách tồn tại → báo sai `[[Review Plans]]` là link gãy; (b) kiểm tra độ dài áp lên cả câu chọn **nhãn** (1–2 từ) tạo ratio 2.00 vô nghĩa → chỉ đo khi trung vị ≥ 4 từ; (c) `R1-02` bị áp luật "3 câu/unit" của form → tách `FORM`/`DIAG` opts.
3. **§9 của `R1-01` phải viết lại** (bảng điểm 8/6/6/6/4 → 18/9/12/6/3, banding 27–30 → 40–48, bảng "câu sai → mở note nào" theo số câu mới). Đây là nội dung cũ bị sửa — nằm trong phạm vi WS-1 đã duyệt, nhưng ghi rõ ở đây để không ai phải đoán.
4. **Số bài Stage 1: 90 → 91** (`Phase 0` §2, `Phase 1`, `00 - Bảng tiến độ học`, `00 - Danh sách Topic đã tạo`, `Chẩn đoán đầu vào`). Tổng lộ trình 302 → **298**.

---

## 8 · Cập nhật v2.1 (31/12/2026) — Đồng bộ V3 & Vá khoảng trống §4

Cập nhật nhẹ, **giữ nguyên 100%** ngân hàng câu hỏi đã qua QA (Form A 48 câu · Form B 48 câu · Diagnosis 13 câu):

- **Đồng bộ hệ thống V3** trên `R1-00`, `R1-01`, `R1-02`, `R1-03`: đổi mô tả `Prompt 1/2` cũ & lịch `Day 1–30` sang [[End-of-Topic-Mastery-Practice-V2|Kiểm tra cuối topic · V3]] (10–15', tối đa 8 lượt, tối đa 3 điểm yếu vào [[Review Plans]]) và [[After-Lesson-Practice-V2|Ôn điểm yếu đã lưu · V3]] (3–5', chỉ ôn mục còn mở).
- **Vá khoảng trống §4 của `R1-01` (nêu ở §5):** bổ sung các cặp dễ lẫn xuyên unit cho **F02**, **T01** và **T02** (*That sucks / I'm sorry / That's rough*, *usually vs. for the time being*, *room vs. a room / comes with vs. has space for*, *heads-up vs. permission*, *used to trio*).
- **Cập nhật liên kết Stage 2:** trỏ trực tiếp sang [[T11-00 Dashboard|T11 Travel & Tourism]] (bỏ ghi chú `*(chưa tạo)*` cũ ở `R1-02`).
- **Hài hòa `check` / `bill` ở `R1-01` §3–§4:** ghi rõ cả *check* (Mỹ) và *bill* (Việt Nam/quốc tế) đều tự nhiên.
- **Xác minh lại bằng `scripts/r1_audit.py`:** pass toàn bộ gate.
