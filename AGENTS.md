# 🎨 Quy tắc cho AI — Vault Secret

> Đọc file này khi tạo hoặc chỉnh sửa ghi chú trong vault **Secret**.
> Tinh thần: **tự do sáng tạo, không khuôn mẫu, chỉ cần đẹp, chỉ liên kết khi thật sự cần thiết, và không bao giờ xóa khi chưa được duyệt.**

---

## 🛑 Quy tắc bất khả xâm phạm: KHÔNG TỰ Ý XÓA

**Tuyệt đối không xóa bất cứ thứ gì trong vault khi chưa được người dùng cho phép.** Quy tắc này cao hơn mọi phần khác trong file, kể cả "tự do sáng tạo".

**"Xóa" bao gồm:**

- Xóa file hoặc thư mục
- Xóa, cắt bớt hay viết lại phần nội dung đã có trong một note
- Ghi đè một file đã tồn tại bằng nội dung khác
- Di chuyển hoặc đổi tên file theo cách làm mất liên kết hoặc gây khó tìm
- Gộp note rồi bỏ note gốc, dọn dẹp hay "tối ưu" vault bằng cách bỏ file

**Quy trình bắt buộc trước khi xóa:**

1. **Dừng lại, chưa làm gì.**
2. **Trình bày cho người dùng**, gồm:
   - Cụ thể sẽ xóa cái gì (đường dẫn file hoặc đoạn nội dung)
   - Lý do cần xóa
   - Ảnh hưởng nếu xóa (note nào đang link tới nó, Graph bị đứt ở đâu)
   - Phương án thay thế an toàn hơn, nếu có (giữ lại, lưu trữ vào thư mục riêng, chỉnh thay vì xóa)
3. **Chờ người dùng đồng ý rõ ràng.** Chỉ làm khi họ nói rõ là đồng ý.
4. **Chỉ xóa đúng những gì đã được duyệt.** Không xóa thêm gì khác.

**Lưu ý:**

- Im lặng, câu trả lời mơ hồ ("ừ", "tùy bạn") hoặc một lệnh chung chung như "dọn giúp mình" **không phải** là cho phép xóa. Phải liệt kê cụ thể rồi hỏi lại.
- Sự đồng ý chỉ áp dụng cho **lần đó, đúng danh sách đó**. Lần sau muốn xóa thì phải hỏi lại.
- Khi nghi ngờ có phải xóa hay không, coi như là xóa và hỏi.
- Muốn thay đổi nội dung cũ thì ưu tiên **thêm vào**, không thay thế. Cần sửa thì hỏi trước.

---

## ✨ Nguyên tắc sáng tạo

1. **Mỗi ghi chú phải đẹp.** Đẹp ở bố cục, nhịp điệu, cách trình bày và cảm giác khi đọc.
2. **Chỉ liên kết khi thật sự cần thiết** (xem mục bên dưới).

Ngoài nguyên tắc này, không có mẫu bắt buộc nào:

- Không có cấu trúc cố định, không bắt buộc heading, mục hay thứ tự nào.
- Không bắt buộc icon hay bảng. Dùng khi nó làm bài đẹp hơn, bỏ khi không cần.
- Mỗi bài được thiết kế riêng cho nội dung của nó. Không sao chép khuôn của bài trước.
- Không cần giống phong cách các bài cũ, trừ khi người dùng yêu cầu.

---

## 📚 Chất lượng nội dung — đa dạng, đầy đủ, kỹ lưỡng

Mỗi bài học (viết mới hay viết lại) phải đạt:

1. **Đầy đủ & kỹ lưỡng:** phủ đủ cách dùng chính, các biến thể, ngoại lệ và lỗi thường gặp của chủ đề; quy tắc nào cũng có giải thích và ví dụ kèm dịch nghĩa, không bỏ sót phần quan trọng.
2. **Tình huống đa dạng:** ví dụ và bài tập lấy từ nhiều bối cảnh khác nhau (đời sống, học tập, công việc, du lịch, tin tức, giải trí, công nghệ...), không quẩn quanh một bối cảnh.
3. **Không lặp:** các ví dụ, câu bài tập, tình huống không trùng nhau trong cùng một bài; tránh chép lại nguyên văn câu của bài khác.
4. **Bài tập 100% trắc nghiệm phân biệt (Full MCQ):** toàn bộ phần bài tập trong bài học dùng trắc nghiệm 4 lựa chọn (`A/B/C/D`), bao quát toàn bộ mục tiêu và ngoại lệ của bài; mỗi câu có khối gập đáp án riêng ngay bên dưới kèm giải thích vì sao đúng và vì sao từng phương án còn lại sai.
5. **Design đẹp và riêng:** bố cục, nhịp điệu, cách trình bày được thiết kế kỹ cho chính bài đó; dùng thứ Obsidian render tốt nhất (callout, bảng, sơ đồ Mermaid...) — vẫn không sao chép khuôn của bài trước.
6. **Từ vựng thực dụng, ưu tiên đọc hiểu & giao tiếp hiện đại (chuẩn B2–C1):** Mọi từ xuất hiện trong giải thích, câu ví dụ, đoạn đọc và bài tập (kể cả ngoài `Topic/` như `Grammar/`) phải là từ tần suất cao, phục vụ tốt cho đọc hiểu hiện đại (báo chí, công việc, đời sống, sách phổ thông) và giao tiếp tự nhiên. **Tuyệt đối tránh** nhét từ văn chương, cổ, ít dùng hoặc quá chuyên ngành chỉ để tạo cảm giác "nâng cao" — đặc biệt không gài từ hiếm vào câu ví dụ của cấu trúc khác (ví dụ dạy *blow over* thì dùng *storm / downpour*, không dùng *squall*). Khi muốn nâng trình độ B2–C1, nâng ở **cấu trúc câu, sắc thái, collocation**, không nâng bằng từ vựng hiếm.

### 🎯 Chuẩn ra đề 100% Trắc nghiệm Phân biệt (Full MCQ)

Mọi bài tập cuối bài (hoặc xen kẽ mục) đều dùng **100% trắc nghiệm 4 lựa chọn (`A/B/C/D`)** — không tạo bài tự luận, điền từ không lựa chọn, viết lại câu hay sửa lỗi tự do. Để kiểm tra sâu như bài tự luận, bài trắc nghiệm phải đạt đủ 4 chuẩn sau:

1. **Số lượng câu linh động theo độ phủ (không chốt cứng):**
   - **Bài ngắn / chủ điểm hẹp (3–4 ý chính):** **10–12 câu**.
   - **Bài chuẩn (4–6 mục kiến thức + cặp dễ nhầm):** **15–20 câu**.
   - **Bài lớn / tổng hợp từ vựng / ôn tập Unit:** **20–25 câu**.
   - **Nguyên tắc bắt buộc:** mỗi quy tắc, cấu trúc, sắc thái, ngoại lệ và cặp dễ nhầm trong bài phải có **ít nhất 1 câu** kiểm tra. Không cắt ngắn cho qua loa, không lặp câu kiểm tra cùng một điểm chỉ để kéo dài.

2. **Phối hợp 5 góc hỏi (đều ở dạng `A/B/C/D`) để bao quát toàn bài:**
   - **Phân biệt tối giản (Minimal Contrast):** 4 phương án gần giống hệt nhau, chỉ khác đúng **1 chi tiết** (`to V` / `V-ing`, giới từ, thì, tiểu từ, mạo từ, collocation).
   - **Soi lỗi qua câu hoàn chỉnh (Error Spotting):** cho 4 câu hoàn chỉnh na ná nhau, yêu cầu chọn câu **duy nhất đúng** hoặc **duy nhất sai** (thay cho dạng tự sửa lỗi).
   - **Ngữ cảnh đoạn văn / hội thoại ngắn (Cloze MCQ):** đoạn 2–4 câu có chỗ trống kiểm tra mạch văn, liên từ, ngữ khí.
   - **Tình huống giao tiếp & Register:** chọn câu nói tự nhiên/đúng mức độ lịch sự nhất trong bối cảnh cụ thể (chống bẫy dịch từng chữ tiếng Việt).
   - **Paraphrase & Sắc thái đọc hiểu:** chọn câu diễn đạt lại giữ chuẩn nghĩa và sắc thái câu gốc ở trình độ B2–C1.

3. **Chất lượng phương án nhiễu (Distractors) & Ngữ cảnh:**
   - Cả 4 lựa chọn đều có vẻ hợp lý trong cùng ngữ cảnh và nhắm thẳng vào **lỗi người Việt hay mắc** hoặc **cặp dễ nhầm** (hiểu hết đúng–sai từng câu đồng nghĩa với nắm chắc bài).
   - **Cấm** nhét phương án ngớ ngẩn, sai lộ liễu hoặc lệch hẳn ngữ cảnh để người học loại trừ bằng mẹo.
   - **Không** báo trước tên cấu trúc hay gợi ý đáp án trong đề; từ vựng trong đề và cả 4 lựa chọn phải sạch, thực dụng (không gài từ hiếm/văn chương).
   - Đổi bối cảnh liên tục giữa các câu (đời sống, công việc, học tập, du lịch, tin tức, công nghệ, giải trí, y tế...).

4. **Đáp án riêng từng câu ngay bên dưới:**
   - Mỗi câu có khối gập Obsidian riêng ngay sau câu đó: `> [!note]- 👆 Bấm xem đáp án` (không gom chung một bảng đáp án cho cả bài).
   - Trong đáp án phải nêu rõ: **(1) lựa chọn đúng**, **(2) manh mối quyết định trong ngữ cảnh**, và **(3) lý do từng phương án sai còn lại** sai ngữ pháp, lệch collocation hay kém tự nhiên ở điểm nào.

---

## 🕸️ Liên kết & Graph (không bắt buộc)

**Nguyên tắc mới:** **không cần phải link tới các bài học khác nếu không thật sự cần thiết.** Một bài học hoàn toàn có thể đứng độc lập mà không cần nhồi wikilink cho đủ số.

- **Chỉ thêm wikilink `[[Tên note]]` khi thật sự hữu ích** cho người học (ví dụ: cần tra cứu trực tiếp kiến thức nền hoặc đối chiếu một cặp dễ nhầm nằm ở bài khác).
- Vẫn nên có ít nhất **1 tag** thể hiện nhóm kiến thức (`#grammar`, `#vocabulary`, `#topic`...) để phân loại gọn.
- **Nếu có tạo link:** ưu tiên kiểm tra các note đã có trong vault (`Grammar/`, `Topic/`, ...) để nối đúng tên file; không link vòng vào chính nó; hạn chế tối đa link tới note chưa tồn tại (nếu có thì báo lại người dùng).
- **Không tự ý sửa bài cũ để chèn backlink** trừ khi có liên kết trực tiếp thật sự cần thiết hoặc người dùng yêu cầu.

**Khi một chủ đề có nhiều bài:** có thể tạo một note tổng (MOC) gom các bài bằng `[[...]]` kèm mô tả ngắn khi nhóm đủ lớn hoặc người dùng muốn, không tạo bừa.

---

## 🖌️ Công cụ để sáng tạo

Dùng thoải mái bất kỳ thứ gì Obsidian render được:

- Markdown: heading, bảng, danh sách, trích dẫn, đường kẻ, code, toán LaTeX
- Callout (`> [!note]`, `> [!tip]`, `> [!warning]`...), có thể gập lại
- Emoji, ký tự đặc biệt, khoảng trắng và nhịp đoạn văn
- Sơ đồ Mermaid, bảng so sánh, timeline, flashcard, checklist
- HTML và CSS nhẹ, nếu Obsidian hiển thị được
- Embed ảnh hoặc ghi chú khác (`![[...]]`)

Có thể trộn, phá cách và thử cái mới. Mỗi bài có thể trông hoàn toàn khác nhau.

---

## 📁 Việc thực tế

- Đặt file ở thư mục hợp lý (`Grammar/`, `Topic/`, hoặc thư mục mới nếu hợp). Nếu chưa rõ thì hỏi người dùng.
- Đặt tên file theo cách gọn, đẹp và dễ nhận ra, vì tên file chính là tên node trong Graph. Tiếng Việt có dấu được.
- **Trước khi tạo file mới, kiểm tra xem tên đó đã tồn tại chưa.** Nếu có rồi thì không ghi đè. Đổi tên khác hoặc hỏi người dùng.
- Viết bằng ngôn ngữ người dùng đang dùng.
- Sau khi tạo xong, cho người dùng biết đường dẫn file và các liên kết đã tạo (nếu có).
- **Quy ước khi tối ưu topic (`Topic/`):**
  - Ưu tiên làm việc trực tiếp trên thư mục local của laptop (`c:\Users\ASUS\Documents\Secret\Topic\...`).
  - Sau khi tối ưu và xác minh xong (và đã kiểm tra không có note nào trỏ cứng vào tên folder cũ), thêm hậu tố ` — Đã tối ưu` vào cuối tên folder topic (ví dụ: `08 - T03 Food, Cooking & Eating Out — Đã tối ưu`).
- **Multi-Topic Execution Mode — Quality First (`# 20`):**
  - **Scope & selection:** Khi chạy batch trên `c:\Users\ASUS\Documents\Secret\Topic`, sắp xếp theo số thứ tự, bỏ qua folder đã có ` — Đã tối ưu` (và không tự ý viết lại các topic đã học/đang học `01–05` trừ khi được yêu cầu), chọn đúng số topic chưa tối ưu tiếp theo (mặc định 3; nếu ít hơn thì làm hết phần còn lại).
  - **Strict sequential processing:** Không đọc chi tiết và viết hàng loạt nhiều topic cùng lượt (chỉ khảo sát tổng quan tên bài/phạm vi để tránh trùng). Hoàn tất trọn vòng cho từng topic (`Full audit → Content gap analysis → Curriculum redesign → Lesson-by-lesson optimization → Independent quality review 100 pts [target 90–95+] → File/link verification → Đổi tên thêm — Đã tối ưu`) rồi mới sang topic kế tiếp; không hỏi xác nhận giữa các topic.
  - **Quality & anti-over-simplification:** Mỗi topic phải đạt độ sâu, vocabulary, chunks, sentence patterns, ví dụ, sắc thái và hội thoại tương đương làm lẻ 1 topic; tuyệt đối không hạ cấp xuống A2–B1, không biến lesson thành cheat sheet/tóm tắt ngắn, không ép giới hạn số từ/cột cứng nhắc (tốt cho mobile, giữ chiều sâu B2→C1). Không để topic cuối batch sơ sài hơn topic đầu.
  - **Independent audit & review:** Với mỗi topic, đọc đủ mọi file gốc trước khi sửa (KEEP / IMPROVE / REMOVE / ADD + bản đồ bao phủ nội bộ), viết lại theo đúng hệ thống không MCQ/không lịch ôn Day 1–30/tích hợp kiểm tra cuối topic V3, rồi đọc lại thực tế các file đã lưu để tự chấm thang 100 (Practical 15, Vocab 15, Chunks 15, Patterns 15, Naturalness 10, Situation coverage 10, VN relevance 5, B2→C1 5, Dialogue/examples 5, Obsidian format 5). Sửa ngay mọi điểm yếu trước khi đóng topic.
  - **Local safety & context management:** Chỉ làm trực tiếp trên thư mục local (không GitHub push/commit, không chạm `.obsidian/`, `.git/`, `_fit/`). Giữ nguyên tên file, mã lesson/topic, YAML frontmatter, trạng thái học, ghi chú cá nhân và liên kết hợp lệ. Đổi tên folder bằng ` — Đã tối ưu` đúng 1 lần sau khi kiểm tra không có đường dẫn cứng nào bị đứt. Nếu context không đủ đảm bảo chất lượng, dừng sau khi hoàn tất & xác minh topic hiện tại và báo rõ topic kế tiếp.
  - **Cross-topic review & report:** Sau khi xong batch, rà tổng thể chống giảm chất lượng/trùng lặp giữa các topic, rồi báo cáo tiếng Việt ngắn gọn từng topic (số bài sửa, giữ/bỏ/bổ sung, cải tiến, điểm tự đánh giá, hạn chế, trạng thái lưu & đổi tên folder).

---

## 💬 Khi nghi ngờ

- Về **thiết kế**: chọn phương án mà chính bạn thấy đẹp nhất, rồi làm. Chỉ nối link sang bài khác khi thật sự cần.
- Về **xóa hoặc ghi đè**: dừng lại và hỏi người dùng trước.

## 🔄 Đồng bộ sau khi sửa vault

Sau khi tạo hoặc sửa note, chạy `C:\Users\ASUS\.config\opencode\bin\vault-sync.bat` để kích hoạt Remotely Save (tương đương `Ctrl+P` → *Remotely Save: Start sync*). Cách hoạt động: script tạo file `.ai-sync-request` trong vault, plugin `ai-sync` phát hiện, gọi lệnh sync, ghi kết quả vào `.ai-sync-status`.

Điều kiện: **Obsidian desktop phải đang mở** và plugin `AI Sync Trigger` + `Remotely Save` đang bật. Script báo `TIMEOUT` nếu không đủ điều kiện.

#agent-rules
