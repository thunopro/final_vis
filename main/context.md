# CONTEXT: Đồ án cuối kỳ "Data Visualisation": arXiv trước và sau ChatGPT

> File này tóm tắt toàn bộ đồ án: yêu cầu của môn, dữ liệu, câu hỏi nghiên cứu, phương pháp, quy trình xử lý, kết quả và tình trạng bài báo, slide hiện tại. Mục đích là đưa cho một trợ lý AI khác (ChatGPT) làm tiếp, chủ yếu để **viết lại slide cho tự nhiên**.
> Mọi con số trong file đều do script tính từ dữ liệu. Không được tự bịa hay làm tròn khác đi.

---

## 1. Thông tin chung

- Môn: **Data Visualisation (Research Through Data Visualisation)**, National Economics University (NEU). Giảng viên: Thai Hoa Ngo.
- Sinh viên: Nguyễn Khắc Thụ, MSSV 11248480, lớp AI 66A.
- Tên file nộp: `11248480_NguyenKhacThu_AI66A.zip`.
- Ngày hiện tại: 07/12/2026.

### Yêu cầu của thầy (3 sản phẩm)

1. **Bài báo dạng IEEE conference**, viết bằng LaTeX. Phần thân bài tối đa 3.000 từ, không tính tài liệu tham khảo và phụ lục. Cấu trúc:
   - Abstract và keywords
   - Introduction, Literature review, các research question (RQ)
   - Methodology (dữ liệu và kỹ thuật)
   - Results và bằng chứng trực quan
   - Discussion và conclusion
   - References
2. **Slide bảo vệ** (PDF, LaTeX Beamer), ưu tiên hình ảnh, nói khoảng **10 phút**. Trình tự: Vấn đề và RQ → Giải thích kỹ thuật bằng hình → Phát hiện chính → Kết luận và giới hạn.
3. **Phần tái lập được (reproducible)**: link nguồn dữ liệu, code, README hướng dẫn từng bước, danh sách thư viện và tài liệu tham khảo chính.

Ngoài ra, bài phải có **4 phần trực quan**:
1. Profiling và chuẩn bị dữ liệu
2. EDA
3. Sơ đồ kỹ thuật
4. Kết quả kèm kiểm định

### Thang điểm

| Tiêu chí | Tỉ trọng |
|---|---|
| RQs và Methodology | 25% |
| Hiểu kỹ thuật | 25% |
| **Trực quan hóa dữ liệu** (thiết kế, bằng chứng, kể chuyện) | **30%** |
| Viết, trình bày, bảo vệ | 20% |

### Ràng buộc người dùng đã đặt (bắt buộc giữ)

- Chỉ dùng **thống kê cơ bản** như trong giáo trình: đếm, %, có mẫu số, điểm phần trăm (pp), median [IQR], kiểm định Mann–Whitney. **Không** dùng BERTopic, hồi quy chuỗi thời gian ngắt quãng (ITS), mô hình nhân quả.
- Trọng tâm là **phân tích và trực quan hóa**. Không làm các bước tự kiểm tra độ đúng như đọc tay mẫu hay đo độ chính xác từ khóa.
- Môn trực quan hóa nên **trả lời mỗi RQ bằng biểu đồ trước**; bảng số chỉ đi kèm.
- Slide phải **ít chữ**:
  - không ghi chú chữ nhỏ dưới hình
  - mỗi slide gồm một tiêu đề, một hình, và tối đa một dòng kết luận
- Slide phải trông như bài thuyết trình chuyên nghiệp, **không giống AI làm**, và **ngôn ngữ phải tự nhiên** như người thật nói. Người dùng chê bản hiện tại "ngôn ngữ dùng rất ngu, không tự nhiên".
- Kết luận chỉ nói về **arXiv** (các ngành định lượng, khoảng 7% số bài khoa học thế giới), không nói về khoa học toàn cầu. **Không** kết luận nhân quả.
- Văn phong trang trọng, trung lập.

---

## 2. Dữ liệu

- **arXiv Dataset** của Cornell University, giấy phép CC0 (bản trên Kaggle là `Cornell-University/arxiv`).
- Tải qua bản sao trên Hugging Face `librarian-bots/arxiv-metadata-snapshot`, cố định revision `c428226b` (27/10/2026). Gồm 11 file parquet, khoảng 2,6 GB, **3.224.635 bản ghi**, 14 cột. Một dòng là một bài báo.
- Dữ liệu phụ, chỉ dùng để kiểm tra:
  - thống kê số bài nộp hằng tháng chính thức của arXiv (arxiv.org/stats)
  - trang phân loại chuyên mục (arxiv.org/category_taxonomy), để đổi mã thành tên chuyên mục
- Các cột dùng:
  - `versions`: ngày của phiên bản đầu tiên, tức ngày nộp
  - `categories`: mã đầu tiên là chuyên mục chính; nếu có từ 2 mã trở lên thì bài được coi là đăng chéo (cross-listed)
  - `authors_parsed`: số tác giả
  - `id`: kiểm tra trùng lặp
  - `comments` và `abstract`: nhận diện bài bị rút

### Làm sạch dữ liệu

| Bước | Số bài còn lại |
|---|---|
| Dữ liệu gốc | 3.224.635 |
| Bỏ 93 id trùng | 3.224.542 |
| Bỏ 6.093 bài bị rút (withdrawn) | 3.218.449 |
| Giữ các bài nộp từ 12/2016 đến 9/2026 | **1.983.132** |

- Tháng 10/2026 bị loại vì chưa đủ tháng; bài mới nhất nộp ngày 22/10/2026.
- 150 mã chuyên mục được gộp thành 4 nhóm:
  - Computer science (CS)
  - Physics
  - Mathematics
  - Other fields: statistics, EESS, economics, q-bio, q-fin
- **Kiểm tra:** số bài theo năm khớp với thống kê chính thức của arXiv ở mức **99,8–100,3%** trong các năm 2017–2025.
- Các cột cần dùng không thiếu giá trị nào.

---

## 3. Câu hỏi nghiên cứu (đã chốt)

ChatGPT ra mắt ngày **30/11/2022**.

- **RQ1 – Volume:** Số bài mới trên arXiv thay đổi thế nào sau ChatGPT?
- **RQ2 – Fields:** Cơ cấu ngành và chuyên mục, gồm cả tỉ lệ đăng chéo, thay đổi thế nào?
- **RQ3 – Authors:** Số tác giả trên mỗi bài thay đổi thế nào?

---

## 4. Kỹ thuật: Family D (Temporal analytics), phân tích chuỗi thời gian mô tả

1. **Chuẩn bị dữ liệu.** Như mục 2.
2. **Đo từng bài:** tháng nộp, ngành, số chuyên mục (có đăng chéo hay không), số tác giả.
3. **Lập chuỗi theo tháng:** 118 tháng × 4 ngành; tính số bài, tỉ trọng và trung bình động 12 tháng.
4. **So sánh các cửa sổ 36 tháng**, cùng các tháng Dec–Nov để triệt tiêu tính mùa vụ:

| Cửa sổ | Khoảng thời gian | Số bài | Vai trò |
|---|---|---|---|
| earlier | 12/2016 – 11/2019 | 416.245 | mốc nền: xu hướng đã có từ trước chưa? |
| before | 12/2019 – 11/2022 | 543.969 | trước ChatGPT |
| after | 12/2022 – 11/2025 | 727.603 | sau ChatGPT |
| extension | 12/2025 – 9/2026 | 295.315 | 10 tháng; thay đổi có tiếp tục không? |

- **Thống kê:** đếm, % kèm mẫu số, pp, median [IQR].
- **Kiểm định:** Mann–Whitney U hai phía, so 36 giá trị theo tháng của cửa sổ trước với 36 giá trị của cửa sổ sau.
- Mỗi cửa sổ có hơn 500 nghìn bài nên p gần như luôn rất nhỏ. Vì vậy cần **đọc độ lớn của thay đổi**, không chỉ nhìn p.
- **Ví dụ minh họa một bài thật:** arXiv 2511.14688, nộp 18/11/2025, chuyên mục `cs.CL cs.AI`, 3 tác giả.
  - Thành một dòng dữ liệu: tháng 2025-11, cửa sổ after, ngành CS, đăng chéo, nhóm 2–3 tác giả.
  - Gộp tất cả các dòng CS: tỉ lệ bài CS có từ 10 tác giả trở lên tăng từ **2,38%** (4.239/178.167) lên **5,61%** (17.335/308.944).

### Hai phát hiện EDA định hình phương pháp

- **Mùa vụ:** tháng 1 chỉ khoảng 85% so với một tháng trung bình, tháng 10 khoảng 114%. Vì vậy phải so sánh các khoảng cùng tháng.
- **Số tác giả lệch phải cực mạnh:** median 3 [IQR 2–5], mean 5,3, max 3.435, độ lệch (skewness) khoảng 36. Vì vậy dùng median và tỉ lệ.
  - Median theo ngành: toán 2, CS 4, vật lý 4.

---

## 5. Kết quả (số đã kiểm tra bằng script)

### RQ1 – Volume

**Số bài theo năm:**

| Năm | Số bài | Tăng so với năm trước |
|---|---|---|
| 2017 | 123.694 | |
| 2018 | 140.314 | +13,4% |
| 2019 | 155.849 | +11,1% |
| 2020 | 178.214 | +14,4% |
| 2021 | 181.548 | +1,9% |
| 2022 | 185.938 | +2,4% |
| 2023 | 209.176 | +12,5% |
| 2024 | 243.624 | +16,5% |
| 2025 | 283.904 | +16,5% |
| 2026 (tháng 1–9) | 271.176 | |

**Trung bình số bài mỗi tháng theo cửa sổ:**

| Cửa sổ | Bài/tháng |
|---|---|
| earlier | 11.562 |
| before | 15.110 |
| after | 20.211 |
| 2026 | 29.532 |

- Tăng trưởng giữa các cửa sổ: earlier → before **+30,7%**, before → after **+33,8%**. Mann–Whitney p < 0,001.
- Tháng 9/2026 có 39.258 bài, cao nhất từ trước tới nay; thống kê chính thức của arXiv ghi 40.363.
- **Cách nói đúng:** tính theo cửa sổ, tốc độ tăng gần như cũ. Điểm mới là sau 2 năm gần như đứng yên (2021–22), số bài tăng vọt trở lại trong 2023–25. Không nói "ChatGPT làm tăng".

### RQ2 – Fields

**Tỉ trọng các ngành theo năm:**

| Ngành | 2017 | 2022 | 2025 | 2026 |
|---|---|---|---|---|
| CS | 21,0% | 34,8% | 45,3% | 47,6% |
| Physics | 48,2% | 37,0% | 30,5% | 27,8% |
| Mathematics | 24,5% | 18,6% | 15,0% | 16,5% |

- Trung bình tháng, before → after: CS +9,3 pp (32,6% → 41,9%), Physics −5,7 pp, Mathematics −2,9 pp, Other −0,7 pp.
- **CS vẫn tăng theo nhịp cũ:** số bài CS +74,0% (earlier → before) và +73,4% (before → after).
- **Chuyên mục:** trong 70 chuyên mục có ít nhất 2.000 bài ở cửa sổ before, **11 chuyên mục tăng nhanh nhất đều thuộc CS**. Dẫn đầu:

| Chuyên mục | Tăng số bài |
|---|---|
| cs.AI | +166% (6.081 → 16.156) |
| cs.HC | +156% |
| cs.CL | +125% (18.832 → 42.289) |
| cs.RO | +105% |
| cs.SE | +99% |

- Tăng tỉ trọng nhiều nhất: cs.CV +2,55 pp, cs.CL +2,35 pp, cs.LG +1,49 pp, cs.AI +1,10 pp.
- Giảm tỉ trọng nhiều nhất: hep-ph −0,54 pp, hep-th −0,47 pp (số bài chỉ +4%), cs.IT (số bài −5%).
- **Đăng chéo (tất cả bài):**

| Năm | 2017 | 2020 | 2022 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| Tỉ lệ đăng chéo | 43,5% | 57,4% (đỉnh) | 55,7% | 55,6% | 53,7% | 50,9% |

  - Giảm ở mọi ngành từ 2024; CS giảm từ 57,4% (2022) xuống 51,7% (2026).
  - So cùng tháng 1–9: 54,4% (2025) so với 50,9% (2026).
  - Theo cửa sổ chỉ giảm −1,1 pp (56,2% → 55,1%, p = 0,006).

### RQ3 – Authors

**Tỉ lệ bài theo số tác giả:**

| Năm | 1 tác giả | 2–3 | 4–9 | 10+ |
|---|---|---|---|---|
| 2017 | 18,0% | 46,9% | 30,2% | 4,8% |
| 2022 | 12,7% | 41,5% | 40,2% | 5,6% |
| 2025 | 11,2% | 36,4% | 44,8% | 7,6% |
| 2026 | 14,8% | 36,4% | 41,4% | 7,4% |

- Median số tác giả: 3 [2–5] trước → 4 [2–5] sau. Mean 5,19 → 5,64. Mann–Whitney p < 0,001.
- **Bài CS có từ 10 tác giả trở lên:**
  - theo năm: 2,8% (2022) → 7,8% (2026), **gấp khoảng 3**
  - theo cửa sổ: 2,38% → 5,61%
  - Ngành vật lý gần như không đổi: 11,3% → 12,5%.
- **Bài một tác giả:** giảm liên tục từ 18,0% (2017) xuống 10,9% (2024), rồi lên **14,8% năm 2026**.
  - So cùng tháng 1–9: 10,8% (2025) so với 14,8% (2026), nên không phải do mùa vụ.
  - Tăng ở mọi ngành (năm 2025 → 2026): CS 5,7 → 9,2%, toán 29,0 → 33,6%, other 10,1 → 14,3%.
  - Đây là **tín hiệu, cần chờ đủ năm** để khẳng định.

### Tổng hợp 6 chỉ số

| Nhóm | Chỉ số |
|---|---|
| Tăng tốc | số bài mỗi tháng; bài CS có từ 10 tác giả trở lên |
| Tiếp tục xu hướng cũ | tỉ trọng CS |
| Đảo chiều | tỉ lệ đăng chéo; tỉ lệ bài một tác giả (2026); tỉ lệ nhóm 4–9 tác giả (đạt đỉnh 2025, giảm 2026) |

### Bảng trả lời (cùng một mốc so sánh)

| | Chỉ số | Before | After | 2026 (tháng 1–9) |
|---|---|---|---|---|
| RQ1 | Bài mới mỗi tháng | 15.110 | 20.211 | 29.532 |
| RQ2 | Tỉ trọng CS (%) | 32,8 | 42,5 | 47,0 |
| RQ2 | Bài cs.AI + cs.CL mỗi tháng | 692 | 1.623 | 3.088 |
| RQ2 | Bài đăng chéo (%) | 56,2 | 55,0 | 51,0 |
| RQ3 | Median số tác giả | 3 | 4 | 3 |
| RQ3 | Bài một tác giả (%) | 13,3 | 11,3 | 14,7 |
| RQ3 | Bài CS có từ 10 tác giả trở lên (%) | 2,4 | 5,6 | 7,8 |

### Giới hạn

- Nghiên cứu mô tả, không nhân quả. Cùng giai đoạn còn có phục hồi sau COVID, tài trợ cho AI tăng, chính sách kiểm duyệt của arXiv thay đổi.
- Chỉ là arXiv: khoảng 6,9% so với tổng số bài S&E thế giới năm 2024 (NSB 2026).
- Năm 2026 mới có tháng 1–9.
- Số lượng bài không phản ánh chất lượng.

---

## 6. Các hình (folder `outputs/figures/`) và ý nghĩa

| File | Phần | Hình cho thấy gì |
|---|---|---|
| P1_cleaning_flow | 1 Profiling | Phễu làm sạch: 3.224.635 → 1.983.132 |
| P2_missing_values | 1 Profiling | % thiếu theo cột; các cột dùng 0% |
| P3_validation | 1 Profiling | Số bài theo năm so với thống kê chính thức (99,8–100,3%) |
| E1_monthly_total | 2 EDA | Số bài theo tháng và trung bình động 12 tháng |
| E2_seasonality | 2 EDA | Boxplot theo tháng: tháng 1 thấp, tháng 10 cao |
| E3_composition | 2 EDA | Cơ cấu 4 ngành và 15 chuyên mục lớn nhất |
| E4_distributions | 2 EDA | Phân bố số tác giả (lệch phải) và độ dài abstract |
| E5_by_field | 2 EDA | Số tác giả và độ dài abstract theo ngành |
| D1_technique_diagram | 3 Kỹ thuật | Sơ đồ quy trình, các cửa sổ, ví dụ một bài (dùng trong bài báo) |
| Q1a_yearly_papers | RQ1 | Cột số bài theo năm và % tăng; năm 2026 gạch chéo |
| Q1b_monthly_windows | RQ1 | Đường số bài theo tháng và đường trung bình mỗi cửa sổ |
| Q2a_field_mix | RQ2 | Cột chồng 100% tỉ trọng 4 ngành theo năm |
| Q2b_category_change | RQ2 | Cột ngang: chuyên mục tăng/giảm tỉ trọng (pp) nhiều nhất |
| Q2c_crosslisting | RQ2 | Đường tỉ lệ đăng chéo theo ngành |
| Q3a_team_size | RQ3 | Cột chồng 100% theo nhóm số tác giả |
| Q3b_solo_and_large_teams | RQ3 | Bên trái: % bài một tác giả; bên phải: % bài có từ 10 tác giả trở lên, theo ngành |
| S1_six_indicators | Tổng hợp | 6 ô nhỏ, mỗi ô một chỉ số theo năm; đoạn sau ChatGPT được tô đậm |

### Quy ước màu

- Xanh dương = CS, xanh lá = Physics, cam = Mathematics, vàng nâu = Other fields.
- Trước/sau ChatGPT: xám/đen.
- Nhóm số tác giả: tông tím.
- Các bảng số nằm trong `outputs/tables/*.csv`, mã tên giống tên hình.

---

## 7. Cấu trúc thư mục và cách chạy

```
main/
  README.md, requirements.txt, context.md
  src/00_download_data.py           # tải dữ liệu (revision cố định + checksum)
  src/10_arxiv_build.py             # 11 file parquet -> bảng gọn, 1 dòng/bài
  src/12_profiling_preparation.py   # phần 1: làm sạch, kiểm tra (P*)
  src/13_eda.py                     # phần 2: EDA (E*)
  src/14_technique_diagram.py       # phần 3: sơ đồ D1
  src/17_rq_volume_fields_authors.py# phần 4: kết quả RQ1-3 + S1
  src/run_all.py                    # chạy 10 -> 12 -> 13 -> 14 -> 17 (~25-30 phút)
  outputs/figures, outputs/tables
  paper/main.tex -> main.pdf        # IEEE, 6 trang, ~2.100 từ
  slides/slides.tex -> slides.pdf   # Beamer 16:9, 24 slide
  slides/make_slide_figs.py         # cắt tiêu đề và dòng Source khỏi hình cho slide
  slides/make_tables.py             # sinh bảng LaTeX + macro số liệu từ CSV
  slides/speaker_script_vi.md       # kịch bản nói + Q&A
```

- Biên dịch bằng **Tectonic** (XeLaTeX): `tectonic main.tex`, `tectonic slides.tex`.
- Font: Liberation Serif cho bài báo, **Lato** cho slide.
- Môi trường: Python 3.14, pandas 2.3, pyarrow, numpy, matplotlib, scipy.
- Code nằm trên GitHub (repo private `thunopro/final_vis`). Dữ liệu gốc không đưa lên repo.

---

## 8. Slide hiện tại (24 slide)

Người dùng **chưa hài lòng**: ngôn ngữ cứng, không tự nhiên.

### Thiết kế hiện tại

- Nền trắng; tiêu đề Lato Black 17pt; chữ thường Lato.
- Trên tiêu đề có dòng xanh nhỏ ghi "RQ1 Volume".
- Ô vàng "Answer RQx" ở slide cuối mỗi RQ.
- Cột tô vàng nhạt là giai đoạn sau ChatGPT.

### Tiêu đề từng slide hiện tại

1. Research on arXiv before and after ChatGPT (tên, MSSV, lớp)
2. Three research questions: bảng RQ1 Volume / RQ2 Fields / RQ3 Authors kèm câu hỏi
3. Preparation: 3.2 million records, 1.98 million papers (hình P1, dòng "0% missing in the columns we use")
4. Our counts match arXiv's: 99.8–100.3% (hình P3)
5. EDA: arXiv grows steadily (E1)
6. EDA: January is quiet, October is busy (E2)
7. EDA: a few papers have thousands of authors (E4)
8. Technique (Family D): from raw records to answers. Sơ đồ TikZ: arXiv Dataset → Prepare → Measure → Monthly series → Compare → RQ1/RQ2/RQ3, kèm 3 ô kiểm tra nét đứt
9. Windows of 36 months, same calendar months. Dòng thời gian Earlier / Before / After / 2026 có vạch ChatGPT; dòng chữ "Main comparison: after vs before"
10. One paper becomes one row; rows become shares. Ví dụ 2511.14688 → một dòng → 2,38% → 5,61%
11. RQ1 Volume (slide chỉ có câu hỏi)
12. Growth: 2% in 2021–22, 16.5% by 2025 (Q1a)
13. Papers per month: 15,110 before, 20,211 after (Q1b). Answer RQ1: "+33.8% papers per month (15,110 → 20,211)"
14. RQ2 Fields (slide chỉ có câu hỏi)
15. Computer science rose from 21% to 48% of papers (Q2a)
16. Inside CS, AI categories gained the most share (Q2b)
17. Cross-listing has fallen since 2024, in every field (Q2c). Answer RQ2: "CS keeps rising, AI categories grow fastest, less cross-listing"
18. RQ3 Authors (slide chỉ có câu hỏi)
19. Teams of 4–9 authors are now the most common (Q3a)
20. Large CS teams tripled; single authors rebounded (Q3b). Answer RQ3: "Bigger teams, and single authors back in 2026"
21. Synthesis: what sped up, carried on, or reversed (S1)
22. Answers to the three research questions (bảng trả lời ở mục 5)
23. Limits: "Not causal. Other things changed too. / arXiv only. Not all of science. / 2026 not complete. January to September."
24. Thank you / Questions welcome

### Việc cần làm tiếp

1. Viết lại toàn bộ chữ trên slide (tiêu đề, dòng Answer, slide Limits) bằng **tiếng Anh tự nhiên, mạch lạc**, như một người thuyết trình giỏi nói. Tránh kiểu gạch đầu dòng cụt, viết tắt khó hiểu, câu ghép dấu chấm phẩy.
2. Mỗi slide vẫn gồm 1 tiêu đề, 1 hình, tối đa 1 câu kết luận; không ghi chú chữ nhỏ.
3. Giữ đúng số liệu ở mục 5; giữ đúng cách nói ở RQ1 (không nói ChatGPT gây ra tăng trưởng).
4. Có thể đề xuất gộp hoặc bỏ các slide chỉ có câu hỏi (11, 14, 18) nếu thấy thừa. Người dùng muốn các RQ được nêu lần lượt, nhưng không thích slide trống.
5. Viết lại kịch bản nói (tiếng Việt) cho khớp, khoảng 10 phút.

---

## 9. Bài báo (paper/main.tex): tóm tắt nội dung hiện có

- **Tiêu đề:** "Research on arXiv Before and After ChatGPT: Volume, Fields and Authorship, 2016–2026".
- **Gồm:** Abstract, Introduction (3 RQ), Data and Methodology (bảng các cột, làm sạch, EDA, kỹ thuật kèm ví dụ), Results (RQ1–3 và tổng hợp, 11 hình), Discussion (các phát hiện, giới hạn), Conclusion, phần dữ liệu và code kèm tuyên bố dùng AI, 15 tài liệu tham khảo.
- **Tài liệu tham khảo chính:**
  - OpenAI 2022 (ChatGPT)
  - Kobak et al. 2025, Science Advances (từ vựng do LLM)
  - Liang et al. 2024 (LLM trong bài báo khoa học)
  - Geng & Trotta 2024
  - Bornmann & Mutz 2015 (tốc độ tăng của khoa học)
  - Wuchty, Jones & Uzzi 2007 (nhóm tác giả)
  - Larivière et al. 2015 (quy mô nhóm)
  - Porter & Rafols 2009 (liên ngành)
  - Clement et al. 2019 (arXiv như một bộ dữ liệu)
  - Kaggle arXiv dataset; thống kê của arXiv
  - Hyndman & Athanasopoulos 2021
  - Mann & Whitney 1947
  - NSB Science & Engineering Indicators 2026
- Đã sửa theo góp ý của reviewer:
  - bỏ cách nói nhân quả
  - RQ1 nói rõ tốc độ theo cửa sổ gần như cũ
  - tín hiệu 2026 được so cùng tháng
  - câu về chuyên mục AI dựa trên xếp hạng cả 70 chuyên mục

---

## 10. Lịch sử góp ý của người dùng (để tránh lặp lỗi)

1. Chỉ dùng thống kê cơ bản; không dùng kỹ thuật phức tạp.
2. Tập trung phân tích và trực quan hóa, không làm phần tự kiểm tra thông tin.
3. RQ do người dùng chốt: số lượng, ngành, số tác giả.
4. Slide đầu tiên "giống AI quá": đổi sang kiểu assertion–evidence, font Lato, ít chữ.
5. Muốn nêu lần lượt từng RQ và trả lời cho rõ.
6. Muốn bảng trả lời RQ, nhưng **môn là trực quan hóa nên cần biểu đồ là chính**.
7. Bỏ các dòng chữ nhỏ dưới hình ("dư, bẩn").
8. Bỏ phụ đề slide đầu; sơ đồ kỹ thuật cắt từ ảnh (còn lộ nhãn a/b/c) trông xấu, nên đã vẽ lại.
9. **Hiện tại:** ngôn ngữ trên slide không tự nhiên; cần viết lại cho tự nhiên.
