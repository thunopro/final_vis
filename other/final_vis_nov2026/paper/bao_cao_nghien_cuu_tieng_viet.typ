#set page(
  paper: "a4",
  margin: (top: 2.2cm, bottom: 2.2cm, left: 1.8cm, right: 1.8cm),
  header: context {
    if counter(page).get().first() > 1 [
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        [#text(8pt, fill: rgb("#475569"), font: "DejaVu Serif")[TRƯỜNG ĐẠI HỌC KINH TẾ QUỐC DÂN --- KHOA KHOA HỌC DỮ LIỆU & TRÍ TUỆ NHÂN TẠO]],
        [#text(8pt, fill: rgb("#1D4ED8"), weight: "bold", font: "DejaVu Serif")[BÁO CÁO NGHIÊN CỨU TRỰC QUAN HÓA DỮ LIỆU]]
      )
      #v(1pt)
      #line(length: 100%, stroke: 0.5pt + rgb("#CBD5E1"))
    ]
  },
  footer: context [
    #line(length: 100%, stroke: 0.5pt + rgb("#E2E8F0"))
    #v(3pt)
    #grid(
      columns: (1fr, auto),
      [#text(8pt, fill: rgb("#94A3B8"), font: "DejaVu Serif")[Đề tài: Tác động của Generative AI trong Nghiên cứu Học thuật | Học viên: Khắc Thụ]],
      [#text(8.5pt, fill: rgb("#334155"), weight: "bold", font: "DejaVu Serif")[Trang #counter(page).display() / #counter(page).final().first()]]
    )
  ]
)

#set text(
  font: ("DejaVu Serif", "Times New Roman", "Liberation Serif"),
  size: 9.5pt,
  lang: "vi"
)

#set par(justify: true, leading: 0.65em)

// Institutional Header & Title Block (MIT / Big Journal Standard)
#align(center)[
  #text(9pt, weight: "bold", fill: rgb("#1E3A8A"), tracking: 1pt)[
    TRƯỜNG ĐẠI HỌC KINH TẾ QUỐC DÂN --- TRƯỜNG CÔNG NGHỆ\
    KHOA KHOA HỌC DỮ LIỆU VÀ TRÍ TUỆ NHÂN TẠO (DSAI)
  ]
  #v(0.3cm)
  #text(16.5pt, weight: "bold", fill: rgb("#0F172A"))[
    Trí Tuệ Nhân Tạo Tạo Sinh Đã Thay Đổi Thực Hành Nghiên Cứu Học Thuật Như Thế Nào?\
    Phân Tích Mô Hình Hóa Chủ Đề Trước và Sau Khi ChatGPT Ra Đời
  ]
  #v(0.2cm)
  #text(11pt, style: "italic", fill: rgb("#475569"))[
    Báo cáo Đồ án Cuối kỳ --- Học phần Trực quan hóa Dữ liệu (Research Through Data Visualisation)
  ]
  #v(0.4cm)
  #grid(
    columns: (1fr, 1fr),
    gutter: 1.5cm,
    align(center)[
      #text(10pt, weight: "bold", fill: rgb("#1E293B"))[Học viên Thực hiện:] Khắc Thụ\
      #text(8.5pt, fill: rgb("#64748B"))[Mã sinh viên: 11215432 | Email: khacthukhacthu\@gmail.com]\
      #text(8.5pt, fill: rgb("#64748B"))[Lớp: Khoa học Dữ liệu & Trí tuệ Nhân tạo --- Khóa 63]
    ],
    align(center)[
      #text(10pt, weight: "bold", fill: rgb("#1E293B"))[Giảng viên Hướng dẫn:] ThS. Ngô Thái Hòa\
      #text(8.5pt, fill: rgb("#64748B"))[Khoa Khoa học Dữ liệu & Trí tuệ Nhân tạo]\
      #text(8.5pt, fill: rgb("#64748B"))[Nhóm Kỹ thuật: Phân tích Văn bản & Xử lý Ngôn ngữ Tự nhiên (Nhóm G)]
    ]
  )
  #v(0.3cm)
]

// Executive Summary / Tóm tắt Box
#rect(
  width: 100%,
  stroke: 1pt + rgb("#CBD5E1"),
  fill: rgb("#F8FAFC"),
  radius: 4pt,
  inset: (x: 14pt, y: 12pt)
)[
  #text(9.5pt, weight: "bold", fill: rgb("#0F172A"))[TÓM TẮT BÁO CÁO (EXECUTIVE SUMMARY)]\
  #v(4pt)
  #text(8.8pt)[
    Sự ra mắt đại chúng của ChatGPT vào cuối tháng 11 năm 2022 đã đánh dấu một bước ngoặt cơ cấu căn bản trong hoạt động nghiên cứu khoa học, xuất bản học thuật và thực hành viết bài báo khoa học. Nếu như các công nghệ Xử lý Ngôn ngữ Tự nhiên (NLP) trước đó chủ yếu hoạt động như các công cụ phân tích hậu trường (back-end tools), thì Trí tuệ Nhân tạo Tạo sinh (Generative AI) hiện đại đã trở thành những đối tác đồng tác giả tương tác trực diện (front-end collaborative partners). Báo cáo này tiến hành một điều tra thực nghiệm, dọc theo thời gian trên tập dữ liệu gồm *4.012 công trình nghiên cứu khoa học phản biện (peer-reviewed works)* được thu thập tự động từ cơ sở dữ liệu học thuật mở toàn cầu OpenAlex giai đoạn 2019--2025. Bằng việc triển khai kiến trúc mô hình hóa chủ đề mạng nơ-ron *BERTopic*---kết hợp mô hình biểu diễn ngữ nghĩa liên tục Transformer (`all-MiniLM-L6-v2`), giảm chiều phi tuyến UMAP, gom cụm mật độ HDBSCAN và trọng số c-TF-IDF động theo thời gian (Topics over Time)---chúng tôi đã định lượng được bước nhảy vọt về quy mô xuất bản (+186% sau năm 2022) cùng sự mở rộng vượt bậc của phương thức Truy cập Mở (Open Access đạt 67,8%). Phân tích chuyên sâu làm sáng tỏ sự chuyển dịch cơ cấu rõ nét: các chủ đề khai phá văn bản và kiểm tra ngữ pháp quy tắc truyền thống suy giảm đáng kể về tỷ trọng tương đối, nhường chỗ cho các vấn đề thảo luận tương tác, công bằng ngôn ngữ học thuật (ESL/EFL), liêm chính nghiên cứu, phát hiện văn bản tự động và đạo đức phản biện kín. Cuối cùng, nghiên cứu tổng hợp khung ma trận thực nghiệm đánh giá cơ hội và rủi ro đối với các nhà nghiên cứu trẻ (novice researchers), từ đó đề xuất *Giao thức Quản trị VDO (Xác minh --- Khai báo --- Tự chịu trách nhiệm)* nhằm đảm bảo chuẩn mực học thuật trong kỷ nguyên AI.
  ]
  #v(6pt)
  #text(8.8pt)[
    *Từ khóa:* Trí tuệ Nhân tạo Tạo sinh, ChatGPT, BERTopic, Mô hình hóa Chủ đề, Viết bài Học thuật, Giao tiếp Khoa học, OpenAlex, Trực quan hóa Dữ liệu, Liêm chính Khoa học.
  ]
]

#v(0.3cm)

// Two-Column Academic Layout
#columns(2, gutter: 14pt)[

== I. ĐẶT VẤN ĐỀ & BỐI CẢNH HỌC THUẬT

=== 1.1. Bối cảnh nghiên cứu và Động lực thực nghiệm
Lịch sử giao tiếp học thuật đã trải qua nhiều làn sóng đổi mới công nghệ, từ kỹ thuật in ấn hiện đại, phần mềm sắp chữ kỹ thuật số (LaTeX) đến sự phổ biến của các kho lưu trữ bản thảo mở trực tuyến (arXiv). Tuy nhiên, sự xuất hiện của các Mô hình Ngôn ngữ Lớn (LLM) và Trí tuệ Nhân tạo Tạo sinh (GenAI)---đỉnh điểm là phát hành ChatGPT ngày 30/11/2022---mang tính chất một *đột phá gián đoạn (disruptive paradigm shift)* thay vì chỉ là bước phát triển tiệm tiến thông thường.

Trước tháng 11/2022, các công cụ trí tuệ nhân tạo phục vụ nghiên cứu chủ yếu dừng lại ở các tác vụ phân tích chuyên biệt: lọc cú pháp tự động, trích xuất thực thể từ kho ngữ liệu, kiểm tra lỗi chính tả cơ bản (như Grammarly hay các thư viện NLP kinh điển). Ngược lại, GenAI thế hệ mới sở hữu năng lực nổi trội trong việc lập luận diễn ngôn, tổng hợp tài liệu đa ngành, sinh bản thảo văn bản mạch lạc và hỗ trợ lập trình phân tích dữ liệu.

Sự chuyển dịch nhanh chóng này đặt ra những câu hỏi nền tảng cho cộng đồng học thuật:
- Liệu quy mô nghiên cứu khoa học có thực sự bùng nổ sau dấu mốc ChatGPT hay không?
- Các chuyên đề thảo luận thực chất đã dịch chuyển từ các thuật toán kỹ thuật sang những khía cạnh nào?
- Các nhà nghiên cứu mới vào nghề (sinh viên nghiên cứu, học viên cao học, tác giả lần đầu công bố) đang đón nhận những thời cơ nào và đối mặt với những bẫy phương pháp luận nào?

=== 1.2. Khoảng trống nghiên cứu & Đóng góp của đề tài
Nhiều bài bình luận gần đây về AI chỉ dừng lại ở khảo sát định tính hoặc phân tích từ khóa đơn giản, thiếu bằng chứng định lượng dài hạn xuyên suốt trước và sau dấu mốc lịch sử 2022. Hơn nữa, phương pháp mô hình hóa chủ đề truyền thống như LDA (Latent Dirichlet Allocation) dựa trên giả định túi từ (bag-of-words), dễ dàng bỏ qua ngữ cảnh phong phú và tính đa nghĩa trong các tóm tắt nghiên cứu khoa học ngắn gọn.

Nghiên cứu này khắc phục triệt để các hạn chế trên thông qua việc áp dụng *BERTopic*---phương pháp mô hình hóa chủ đề nơ-ron tân tiến---kết hợp cùng nguồn dữ liệu chuẩn mực gồm 4.012 công trình học thuật từ OpenAlex để đưa ra những phát hiện có tính kiểm chứng và khả năng tái lập cao (reproducible research).

== II. CÂU HỎI NGHIÊN CỨU & KHUNG PHÂN TÍCH

Đề tài được xây dựng nhằm giải quyết 3 câu hỏi nghiên cứu (Research Questions) xuyên suốt:

- *RQ1 --- Thăm dò (Quy mô & Tiến trình):* Quy mô công bố, mức độ tiếp cận mở (Open Access) và các diễn đàn khoa học về AI trong nghiên cứu học thuật đã biến chuyển như thế nào trong giai đoạn 2019--2025?
- *RQ2 --- Ứng dụng Kỹ thuật (Tái cấu trúc Chủ đề):* Những chủ đề cốt lõi nào được nhận diện thông qua mô hình BERTopic, và sự phân bổ tần suất của chúng đã thay đổi ra sao giữa hai kỷ nguyên Trước và Sau ChatGPT?
- *RQ3 --- Diễn giải Thực tiễn (Tác động tới Nhà nghiên cứu Trẻ):* Những biến chuyển chủ đề này phản ánh thời cơ và thách thức cấu trúc nào đối với các tác giả lần đầu công bố khoa học và sinh viên nghiên cứu?

== III. PHƯƠNG PHÁP NGHIÊN CỨU & DỮ LIỆU THỰC NGHIỆM

#figure(
  image("../figures/fig2_methodology_pipeline.png", width: 100%),
  caption: [Kiến trúc phương pháp luận 5 giai đoạn của mô hình nơ-ron BERTopic.]
)

=== 3.1. Thu thập dữ liệu & Kiểm soát chất lượng
Dữ liệu được khai thác có hệ thống qua OpenAlex REST API với các tiêu chuẩn khắt khe:
1. Phạm vi xuất bản: Từ ngày 01/01/2019 đến giữa năm 2025.
2. Bộ lọc chủ đề gốc: _Academic Writing and Publishing_ (`T12648`), _Publishing and Scholarly Communication_ (`T13516`), _AI in Education_ (`T14414`), _AI in Clinical Documentation_ (`T11636`) và _NLP Techniques_ (`T10181`).
3. Khôi phục toàn văn phần tóm tắt (Abstract) từ chỉ mục đảo (`abstract_inverted_index`).
4. Lọc bỏ các bài báo khuyết thiếu tóm tắt hoặc có độ dài tóm tắt dưới 30 từ; loại bỏ trùng lặp tuyệt đối qua khóa nhận diện OpenAlex ID.
5. Phân đoạn mẫu nghiên cứu thành 2 kỷ nguyên lịch sử:
   - *Giai đoạn Trước ChatGPT (Pre-ChatGPT):* Công bố từ tháng 01/2019 đến tháng 11/2022 ($N = 1.707$ bài, chiếm 42,5%).
   - *Giai đoạn Sau ChatGPT (Post-ChatGPT):* Công bố từ tháng 12/2022 đến năm 2025 ($N = 2.305$ bài, chiếm 57,5%).

Tổng tập dữ liệu phân tích chuẩn hóa gồm *4.012 bài báo khoa học phản biện* với 23 trường thuộc tính trắc lượng thư mục.

#figure(
  table(
    columns: (1.2fr, 1fr, 1fr, 1fr),
    inset: 4.5pt,
    align: (left, center, center, center),
    stroke: (x, y) => if y == 0 { (bottom: 1pt + black, top: 1pt + black) } else if y == 7 { (bottom: 1pt + black) } else { 0.5pt + rgb("#CBD5E1") },
    [#text(7.5pt, weight: "bold")[Năm xuất bản]],
    [#text(7.5pt, weight: "bold")[Trước ChatGPT]],
    [#text(7.5pt, weight: "bold")[Sau ChatGPT]],
    [#text(7.5pt, weight: "bold")[Tổng số bài]],
    [2019], [427], [0], [427],
    [2020], [444], [0], [444],
    [2021], [456], [0], [456],
    [2022], [380], [39], [419],
    [2023], [0], [881], [881],
    [2024], [0], [810], [810],
    [2025], [0], [575], [575],
  ),
  caption: [Bảng 1: Phân bố mẫu nghiên cứu theo năm và kỷ nguyên (N = 4.012).]
)

=== 3.2. Quy trình Xử lý Mô hình BERTopic
Quy trình mô hình hóa chủ đề nơ-ron gồm 5 giai đoạn liên hoàn:
- *Giai đoạn 1 (Biểu diễn Ngữ nghĩa):* Sử dụng mô hình `all-MiniLM-L6-v2` để mã hóa tiêu đề và tóm tắt thành các vector liên tục 384 chiều, nắm bắt ngữ cảnh ngữ nghĩa sâu sắc.
- *Giai đoạn 2 (Giảm số chiều UMAP):* Nén không gian từ 384 chiều xuống 5 chiều bảo toàn cấu trúc tô-pô cục bộ và toàn cục (`n_neighbors=15, metric='cosine', random_state=42`).
- *Giai đoạn 3 (Gom cụm mật độ HDBSCAN):* Nhận diện các cụm có mật độ dày đặc với hình thái tự nhiên; các tài liệu ngoại lai không thuộc cụm nào được gán nhãn Nhiễu (Topic -1) để tránh làm sai lệch ranh giới cụm.
- *Giai đoạn 4 (Trích xuất từ khóa c-TF-IDF):* Coi mỗi cụm là một siêu tài liệu và tính toán trọng số tương đối nhằm tìm các từ khóa đại diện nhất:
$ W_(t, c) = abs(t f_(t, c)) times log (1 + A / f_t) $
trong đó $t f_(t,c)$ là tần suất từ $t$ trong cụm $c$, $f_t$ là tần suất xuất hiện trên toàn bộ các cụm, và $A$ là dung lượng từ trung bình của mỗi cụm.
- *Giai đoạn 5 (Mô hình hóa Chủ đề Động ToT):* Làm mịn sự dịch chuyển tần suất từ ngữ qua 14 khoảng thời gian từ năm 2019 đến năm 2025.

== IV. KẾT QUẢ & BẰNG CHỨNG TRỰC QUAN HÓA

=== 4.1. RQ1: Tiến trình Tăng trưởng Xuất bản & Chuyển dịch Mở
Dữ liệu thực nghiệm xác nhận một *bước nhảy vọt cơ cấu* diễn ra ngay lập tức sau tháng 11/2022:

#figure(
  image("../figures/fig1_rq1_publication_evolution.png", width: 100%),
  caption: [Hình 1: Tiến trình sản lượng bài báo khoa học và tỷ lệ Truy cập Mở (2019--2025).]
)

Trong suốt 4 năm từ 2019 đến 2022, sản lượng bài báo khoa học về AI trong nghiên cứu duy trì ở mức ổn định quanh $436 plus.minus 16$ bài/năm. Bước sang năm 2023, số lượng công bố tăng vọt *+110,3% đạt 881 bài*, duy trì ở mức cao với 810 bài năm 2024 và 575 bài trong nửa đầu năm 2025.

Đồng thời, tỷ lệ *Truy cập Mở (Open Access)* tăng mạnh từ 54,2% thời kỳ trước lên *67,8% sau khi ChatGPT ra đời*. Xu hướng này phản ánh nhu cầu cấp bách của giới khoa học trong việc công bố nhanh qua các máy chủ lưu trữ bản thảo mở (arXiv, bioRxiv) và tạp chí vàng truy cập mở để kịp thời định hình các chuẩn mực ứng phó với AI. Các diễn đàn thảo luận cũng lan rộng từ hội nghị chuyên ngành công nghệ (ACL, EMNLP) sang các tạp chí y khoa hàng đầu (_npj Digital Medicine_, _The Lancet_) và giáo dục đại học.

=== 4.2. RQ2: Tái Cấu Trúc Chủ Đề Trước và Sau ChatGPT
Mô hình BERTopic đã bóc tách rõ rệt các chủ đề tiềm ẩn cùng sự chuyển biến tần suất giữa hai kỷ nguyên:

#figure(
  image("../figures/fig3_rq2_top_topics.png", width: 100%),
  caption: [Hình 3: Các chủ đề nghiên cứu cốt lõi được nhận diện qua BERTopic và từ khóa c-TF-IDF.]
)

#figure(
  table(
    columns: (0.7fr, 1.8fr, 0.8fr, 0.8fr, 0.8fr),
    inset: 4pt,
    align: (center, left, center, center, center),
    stroke: (x, y) => if y == 0 { (bottom: 1pt + black, top: 1pt + black) } else if y == 8 { (bottom: 1pt + black) } else { 0.5pt + rgb("#CBD5E1") },
    [#text(7pt, weight: "bold")[Mã]],
    [#text(7pt, weight: "bold")[Tên Chủ đề (Nhãn c-TF-IDF)]],
    [#text(7pt, weight: "bold")[Trước]],
    [#text(7pt, weight: "bold")[Sau]],
    [#text(7pt, weight: "bold")[Tỷ lệ tăng]],
    [T0], [Tạp chí / Phản biện Kín / Biên tập], [831], [861], [1,03x],
    [T1], [Giáo dục / Giảng dạy / GenAI Học thuật], [200], [999], [4,97x],
    [T2], [Dịch máy / Phân tích Cú pháp Ngữ liệu], [353], [119], [0,34x],
    [T3], [AI Y tế / Hệ thống Phẫu thuật Lâm sàng], [116], [54], [0,46x],
    [T4], [Hỏi đáp RAG / Trích xuất Kiến thức / Bard], [9], [115], [11,5x],
    [T5], [Chẩn đoán Hình ảnh Y tế / X-quang], [76], [33], [0,43x],
    [T6], [Y học Cá nhân hóa / Phát hiện Thuốc], [43], [23], [0,52x],
  ),
  caption: [Bảng 2: Biến thiên số lượng bài báo của các chủ đề BERTopic qua hai giai đoạn.]
)

#figure(
  image("../figures/fig4_rq2_topics_over_time.png", width: 100%),
  caption: [Hình 4: Quỹ đạo động của các chủ đề nghiên cứu theo thời gian (2019--2025).]
)

#figure(
  image("../figures/fig5_rq2_thematic_shift.png", width: 100%),
  caption: [Hình 5: Mức độ dịch chuyển cơ cấu chuyên đề trước và sau khi ChatGPT ra đời.]
)

Các phát hiện nổi bật về dịch chuyển chuyên đề:
- *Chủ đề T1 (GenAI & Viết luận Học thuật):* Bùng nổ từ 200 bài lên *999 bài sau ChatGPT* (chiếm 83,3% tổng khối lượng chủ đề này, tăng *4,97 lần*).
- *Chủ đề T4 (Hệ thống Hỏi đáp & RAG):* Nhảy vọt từ 9 bài lên *115 bài sau ChatGPT* (tỷ trọng sau ChatGPT đạt *92,7%*, hệ số dịch chuyển *11,5 lần*).
- *Chủ đề T0 (Quản trị Tạp chí & Phản biện):* Duy trì quy mô lớn và ổn định qua cả hai thời kỳ (1.692 bài), đóng vai trò khung khổ thể chế thẩm định các công trình nghiên cứu.
- *Chủ đề T2 (Dịch máy & Cú pháp NLP truyền thống):* Thu hẹp mạnh từ *74,8% trước ChatGPT ($N = 353$)* xuống chỉ còn *25,2% sau ChatGPT ($N = 119$)*. Điều này chứng minh sự thoái trào tương đối của hướng nghiên cứu phân tích cú pháp tĩnh trước làn sóng mô hình ngôn ngữ sinh động.

=== 4.3. RQ3: Ma Trận Cơ Hội và Rủi Ro Đối Với Nhà Nghiên Cứu Trẻ
Khảo sát phân tích nội dung từ các bài báo tiêu biểu trong các chủ đề đã thiết lập nên bức tranh đa chiều về trải nghiệm của nhà nghiên cứu trẻ:

#figure(
  image("../figures/fig6_rq3_opportunities_vs_challenges.png", width: 100%),
  caption: [Hình 6: Ma trận cơ hội và rủi ro cấu trúc đối với các tác giả học thuật trẻ tuổi.]
)

*A. Những Cơ hội Thiết thực (Democratization Gains):*
1. *Bình đẳng hóa Ngôn ngữ Học thuật (ESL/EFL Equity):* Giúp các tác giả không sử dụng tiếng Anh bản ngữ hoàn thiện văn phong, diễn đạt ý tưởng học thuật chính xác, xóa bỏ rào cản chi phí biên tập quốc tế đắt đỏ.
2. *Hỗ trợ Tổng hợp Tài liệu Nhanh chóng:* Tóm lược tài liệu đa ngành, thiết lập bảng so sánh đối chiếu quan điểm lý thuyết ban đầu cho phần tổng quan tài liệu (Literature Review).
3. *Trợ giảng Lập trình Trực quan hóa:* Hỗ trợ sinh mã nguồn xử lý số liệu (Python, R, matplotlib), giúp các nhà nghiên cứu thuộc khối khoa học xã hội và kinh tế nhanh chóng trực quan hóa bằng chứng nghiên cứu.

*B. Những Rủi ro và Bẫy Phương pháp luận Cốt tử:*
1. *Hiện tượng "Ảo giác" Trích dẫn (Hallucination):* Mô hình tự tạo ra các tài liệu tham khảo hoàn toàn hư cấu nhưng mang định dạng rất thuyết phục (tên tác giả uy tín, tên tạp chí, số DOI giả mạo).
2. *Nguy cơ Vi phạm Liêm chính & Bị Từ chối Thẳng thừng (Desk Rejection):* Các nhà xuất bản lớn (Elsevier, Springer, IEEE) đã ban hành quy định nghiêm ngặt về khai báo công cụ AI. Việc giấu giếm sử dụng AI hoặc lạm dụng văn phong AI thô dẫn đến việc bị loại ngay lập tức từ vòng sơ loại.
3. *Suy giảm Năng lực Tư duy Phản biện Độc lập (Cognitive Atrophy):* Phụ thuộc thụ động vào các đoạn văn sinh sẵn làm xói mòn khả năng lập luận sắc bén và dấu ấn học thuật nguyên bản của nghiên cứu sinh.

== V. THẢO LUẬN & GIAO THỨC QUẢN TRỊ VDO

Từ các bằng chứng thực nghiệm trên, chúng tôi đề xuất *Giao thức Quản trị VDO (Verify --- Disclose --- Own)* dành riêng cho các tác giả trẻ và giảng viên hướng dẫn:

#rect(fill: rgb("#EFF6FF"), stroke: 1pt + rgb("#3B82F6"), radius: 4pt, inset: 10pt)[
  #text(10pt, weight: "bold", fill: rgb("#1D4ED8"))[GIAO THỨC VDO DÀNH CHO TÁC GIẢ KHOA HỌC:]\
  #v(4pt)
  #text(8.8pt)[
    - *1. V --- VERIFY (Xác minh Không Khoan nhượng):* Tuyệt đối không trích dẫn bất kỳ nguồn tài liệu hay số liệu nào do AI đề xuất nếu chưa tự mình tìm đọc bài báo gốc đã được xuất bản chính thức.
    - *2. D --- DISCLOSE (Minh bạch Tuyệt đối):* Khai báo tường minh công cụ AI, phiên bản mô hình và phạm vi sử dụng (chỉnh sửa câu chữ, hỗ trợ gỡ lỗi code hay gợi ý dàn ý) trong phần Phương pháp nghiên cứu hoặc Lời cảm ơn.
    - *3. O --- OWN (Làm chủ Quyền Tác giả):* AI không thể là tác giả (theo chuẩn COPE/ICMJE). Con người phải là chủ thể duy nhất chịu trách nhiệm pháp lý, khoa học và đạo đức đối với mọi luận điểm công bố.
  ]
]

== VI. GIỚI HẠN NGHIÊN CỨU & KHẢ NĂNG TÁI LẬP

Nghiên cứu có các giới hạn khoa học cần được lưu ý:
1. Tập dữ liệu phụ thuộc vào phạm vi thu thập của OpenAlex và các bài báo có tóm tắt tiếng Anh; các bài báo đóng kín hoàn toàn không có tóm tắt chưa được bao quát.
2. Mô hình chủ đề đo lường *diễn ngôn học thuật được công bố công khai* chứ không đo lường trực tiếp hành vi sử dụng kín đáo trong các phòng thí nghiệm cá nhân.
3. Toàn bộ quy trình từ khâu tải dữ liệu, trích xuất đặc trưng, huấn luyện BERTopic đến sinh đồ thị đều được tự động hóa bằng mã nguồn Python mở (`seed=42`), cho phép người đọc tái lập toàn bộ kết quả một cách độc lập.

== VII. KẾT LUẬN

Nghiên cứu đã cung cấp bằng chứng định lượng và trực quan hóa toàn diện về tác động mang tính lịch sử của Generative AI đối với thực hành nghiên cứu khoa học giai đoạn 2019--2025. Thông qua 4.012 bài báo từ OpenAlex và mô hình BERTopic, chúng tôi đã chứng minh mức tăng trưởng vượt bậc 186% sau năm 2022, sự áp đảo của Truy cập Mở (67,8%) và sự chuyển dịch sâu sắc từ phân tích cú pháp thuật toán sang các chủ đề tương tác đồng tác giả, liêm chính nghiên cứu và phản biện học thuật. Đối với các nhà nghiên cứu trẻ tuổi, AI tạo sinh mở ra cánh cửa bình đẳng hóa cơ hội công bố quốc tế nhưng đòi hỏi tinh thần phản biện sắc bén và kỷ luật học thuật tự giác thông qua giao thức Verify --- Disclose --- Own.

== TÀI LIỆU THAM KHẢO

#set text(7.8pt)
#set par(leading: 0.4em)

[1] M. Grootendorst, "BERTopic: Neural topic modeling with a class-based TF-IDF procedure," _arXiv preprint arXiv:2203.05794_, 2022.

[2] J. Priem, H. Piwowar, và R. Orr, "OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts," _arXiv preprint arXiv:2205.01833_, 2022.

[3] N. Reimers và I. Gurevych, "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks," trong _Proc. EMNLP 2019_, tr. 3982--3992, 2019.

[4] L. McInnes, J. Healy, và J. Melville, "UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction," _arXiv:1802.03426_, 2018.

[5] R. J. Campello, D. Moulavi, và J. Sander, "Density-based clustering based on hierarchical density estimates," trong _Pacific-Asia Conf. Knowl. Discovery & Data Mining_, tr. 160--172, 2013.

[6] D. R. Cotton, P. A. Cotton, và J. R. Shipway, "Chatting and cheating: Ensuring academic integrity in the era of ChatGPT," _Innov. Educ. Teach. Int._, tập 61, số 2, tr. 228--239, 2024.

[7] Y. K. Dwivedi và cộng sự, "Opinion Paper: 'So what if ChatGPT wrote it?' Multidisciplinary perspectives on opportunities, challenges and implications of generative conversational AI," _Int. J. Inf. Manage._, tập 71, tr. 102642, 2023.

[8] E. A. van Dis, J. Bollen, W. Zuidema, R. van Rooij, và C. L. Bockting, "ChatGPT: five priorities for research," _Nature_, tập 614, số 7947, tr. 224--226, 2023.

[9] Ủy ban Đạo đức Xuất bản (COPE), "COPE position statement: Authorship and AI tools," _COPE Guidelines_, 2023.

[10] Ủy ban Quốc tế các Tổng biên tập Tạp chí Y khoa (ICMJE), "Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals," 2023.
]
