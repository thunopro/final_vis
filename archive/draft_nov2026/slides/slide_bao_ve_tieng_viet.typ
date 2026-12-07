#set page(
  paper: "presentation-16-9",
  margin: (top: 1.8cm, bottom: 1.5cm, left: 2cm, right: 2cm),
  header: context {
    let p = counter(page).get().first()
    if p > 1 [
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        [#text(8pt, fill: rgb("#475569"), font: "DejaVu Serif", weight: "bold")[TRƯỜNG ĐH KINH TẾ QUỐC DÂN --- TRƯỜNG CÔNG NGHỆ --- KHOA DSAI]],
        [#text(8pt, fill: rgb("#1D4ED8"), font: "DejaVu Serif", weight: "bold")[BÁO CÁO BẢO VỆ ĐỒ ÁN TRỰC QUAN HÓA DỮ LIỆU]]
      )
      #v(2pt)
      #line(length: 100%, stroke: 0.5pt + rgb("#CBD5E1"))
    ]
  },
  footer: context {
    let p = counter(page).get().first()
    let total = counter(page).final().first()
    if p > 1 [
      #line(length: 100%, stroke: 0.5pt + rgb("#E2E8F0"))
      #v(3pt)
      #grid(
        columns: (1fr, auto),
        [#text(8pt, fill: rgb("#94A3B8"), font: "DejaVu Serif")[Học viên: Khắc Thụ (MSV: 11215432) | Giảng viên hướng dẫn: ThS. Ngô Thái Hòa]],
        [#text(8.5pt, fill: rgb("#334155"), font: "DejaVu Serif", weight: "bold")[Slide #p / #total]]
      )
    ]
  }
)

#set text(
  font: ("DejaVu Serif", "Times New Roman", "Liberation Serif"),
  size: 11pt,
  lang: "vi"
)

// SLIDE 1: Trang Bìa
#align(center + horizon)[
  #rect(fill: rgb("#EFF6FF"), stroke: 1pt + rgb("#BFDBFE"), radius: 8pt, inset: 24pt)[
    #text(9.5pt, weight: "bold", fill: rgb("#1D4ED8"), tracking: 1.2pt)[
      ĐỒ ÁN TỐT NGHIỆP / THI KẾT THÚC HỌC PHẦN TRỰC QUAN HÓA DỮ LIỆU
    ]
    #v(0.35cm)
    #text(20pt, weight: "bold", fill: rgb("#0F172A"))[
      Trí Tuệ Nhân Tạo Tạo Sinh Đã Thay Đổi Thực Hành\
      Nghiên Cứu Học Thuật Như Thế Nào?\
      Phân Tích Mô Hình Hóa Chủ Đề Trước và Sau Khi ChatGPT Ra Đời
    ]
    #v(0.25cm)
    #text(11.5pt, style: "italic", fill: rgb("#475569"))[
      Nghiên cứu Thực nghiệm trên 4.012 Công trình Khoa học từ OpenAlex & Kỹ thuật BERTopic
    ]
    #v(0.7cm)
    #grid(
      columns: (1fr, 1fr),
      gutter: 1cm,
      align(left)[
        #text(10pt, weight: "bold", fill: rgb("#1E293B"))[Học viên Báo cáo:] Khắc Thụ\
        #text(9pt, fill: rgb("#64748B"))[Mã sinh viên: 11215432]\
        #text(9pt, fill: rgb("#64748B"))[Khoa Khoa học Dữ liệu & Trí tuệ Nhân tạo (DSAI)]
      ],
      align(right)[
        #text(10pt, weight: "bold", fill: rgb("#1E293B"))[Giảng viên Hướng dẫn:] ThS. Ngô Thái Hòa\
        #text(9pt, fill: rgb("#64748B"))[Trường Đại học Kinh tế Quốc dân (NEU)]\
        #text(9pt, fill: rgb("#64748B"))[Nhóm Kỹ thuật: NLP & Text Analytics (Nhóm G)]
      ]
    )
  ]
]

#pagebreak()

// SLIDE 2: Vấn đề & 3 Câu hỏi Nghiên cứu
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[1. Động lực Nghiên cứu & Hệ thống 3 Câu hỏi (RQs)]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Kết nối dữ liệu thực chứng với 3 mục tiêu khám phá, áp dụng kỹ thuật và diễn giải thực tiễn]
#v(0.4cm)

#grid(
  columns: (1fr, 1fr, 1fr),
  gutter: 14pt,
  rect(fill: rgb("#F8FAFC"), stroke: 1pt + rgb("#CBD5E1"), radius: 6pt, inset: 12pt)[
    #text(11pt, weight: "bold", fill: rgb("#1D4ED8"))[RQ1 --- Thăm dò Quy mô]
    #v(4pt)
    #text(9pt, fill: rgb("#334155"))[
      *Tiến trình Xuất bản:*\
      Quy mô xuất bản và mức độ Truy cập Mở (Open Access) đã bùng nổ như thế nào giữa 2019 và 2025?
    ]
    #v(6pt)
    #text(8pt, fill: rgb("#64748B"))[
      *Mục tiêu bằng chứng:*\
      Xác minh bước nhảy vọt tháng 11/2022 và sự dịch chuyển diễn đàn học thuật.
    ]
  ],
  rect(fill: rgb("#F8FAFC"), stroke: 1pt + rgb("#CBD5E1"), radius: 6pt, inset: 12pt)[
    #text(11pt, weight: "bold", fill: rgb("#0D9488"))[RQ2 --- Ứng dụng Kỹ thuật]
    #v(4pt)
    #text(9pt, fill: rgb("#334155"))[
      *Tái cấu trúc Chủ đề:*\
      Mô hình BERTopic phát hiện những cụm chủ đề tiềm ẩn nào, và tỷ trọng dịch chuyển ra sao trước/sau ChatGPT?
    ]
    #v(6pt)
    #text(8pt, fill: rgb("#64748B"))[
      *Mục tiêu bằng chứng:*\
      Vector nhúng Transformer, cụm mật độ HDBSCAN và c-TF-IDF động theo thời gian.
    ]
  ],
  rect(fill: rgb("#F8FAFC"), stroke: 1pt + rgb("#CBD5E1"), radius: 6pt, inset: 12pt)[
    #text(11pt, weight: "bold", fill: rgb("#BE123C"))[RQ3 --- Diễn giải Thực tiễn]
    #v(4pt)
    #text(9pt, fill: rgb("#334155"))[
      *Tác động Nhà nghiên cứu Trẻ:*\
      Sự trỗi dậy của GenAI mang lại những thời cơ công bằng nào và tiềm ẩn những bẫy phương pháp luận nào?
    ]
    #v(6pt)
    #text(8pt, fill: rgb("#64748B"))[
      *Mục tiêu bằng chứng:*\
      Ma trận cơ hội (ESL, gợi ý dàn ý, code) vs rủi ro (ảo giác trích dẫn, từ chối bài).
    ]
  ]
)

#v(0.5cm)
#rect(fill: rgb("#EFF6FF"), stroke: 0.5pt + rgb("#93C5FD"), radius: 4pt, inset: 9pt, width: 100%)[
  #text(9pt, fill: rgb("#1E3A8A"))[
    *Luận điểm Trung tâm:* ChatGPT không chỉ đơn thuần làm gia tăng sản lượng công bố, mà đã tạo ra một cuộc tái phân bổ cơ cấu sâu sắc trong nghị trình nghiên cứu toàn cầu.
  ]
]

#pagebreak()

// SLIDE 3: Kiến trúc BERTopic
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[2. Phương pháp Luận: Quy trình 5 Giai đoạn của BERTopic]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Minh họa trực quan kiến trúc mô hình hóa chủ đề nơ-ron cho hội đồng đánh giá]
#v(0.3cm)

#grid(
  columns: (1.35fr, 1fr),
  gutter: 16pt,
  [
    #image("../figures/fig2_methodology_pipeline.png", width: 100%)
  ],
  [
    #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Lý do Lựa chọn BERTopic:]
    #v(4pt)
    - *Vượt trội so với LDA:* Biểu diễn ngữ cảnh phong phú thông qua mô hình Transformer `all-MiniLM-L6-v2` (384 chiều).
    - *Giảm chiều UMAP:* Bảo toàn mối quan hệ phi tuyến và cấu trúc cụm cục bộ trước khi phân cụm.
    - *Gom cụm Mật độ HDBSCAN:* Nhận diện cụm hình thái phức tạp, tự động cách ly nhiễu (Topic -1) giúp cụm chủ đề không bị bóp méo.
    - *Từ khóa c-TF-IDF Minh bạch:* Coi mỗi cụm là một siêu văn bản để trích xuất từ khóa đặc trưng, minh bạch tuyệt đối.
    #v(6pt)
    #rect(fill: rgb("#F1F5F9"), radius: 4pt, inset: 6pt)[
      #text(8pt, fill: rgb("#475569"))[
        *Đảm bảo Tính Tái lập (Reproducibility):*\
        Cố định `random_state=42`, lưu trữ vector nhúng cục bộ (`document_embeddings.npy`).
      ]
    ]
  ]
)

#pagebreak()

// SLIDE 4: Bằng chứng RQ1
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[3. Bằng chứng RQ1: Đột phá Quy mô & Chuyển dịch Mở (2019--2025)]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Xác minh thực nghiệm bước ngoặt cấu trúc sau dấu mốc tháng 11/2022]
#v(0.3cm)

#grid(
  columns: (1.4fr, 1fr),
  gutter: 14pt,
  [
    #image("../figures/fig1_rq1_publication_evolution.png", width: 100%)
  ],
  [
    #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Phát hiện Thực nghiệm Then chốt:]
    #v(4pt)
    - *Giai đoạn 2019--2022 Ổn định:* Sản lượng trung bình $436 plus.minus 16$ bài/năm.
    - *Bước nhảy vọt năm 2023:* Tăng vọt *+110,3% đạt 881 bài*, tiếp tục duy trì 810 bài năm 2024.
    - *Ưu thế Sau ChatGPT:* Chiếm *57,5% ($N = 2.305$ bài)* trong tổng mẫu nghiên cứu 7 năm.
    - *Truy cập Mở (Open Access):* Tỷ lệ OA đạt *67,8%*, xuất phát từ nhu cầu chia sẻ nhanh chóng các phát hiện qua bản thảo mở và tạp chí vàng.
    #v(6pt)
    #text(8.5pt, fill: rgb("#0369A1"), style: "italic")[
      "Dữ liệu khẳng định dấu mốc tháng 11/2022 đã tạo ra một cuộc đứt gãy lịch sử trong hoạt động công bố khoa học."
    ]
  ]
)

#pagebreak()

// SLIDE 5: Bằng chứng RQ2 - Các chủ đề cốt lõi
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[4. Bằng chứng RQ2: Các Cụm Chủ Đề Tiềm Ẩn Được Nhận Diện]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Phát hiện các chủ đề thực chất thông qua gom cụm mật độ HDBSCAN]
#v(0.3cm)

#grid(
  columns: (1.3fr, 1.1fr),
  gutter: 14pt,
  [
    #image("../figures/fig3_rq2_top_topics.png", width: 100%)
  ],
  [
    #text(10pt, weight: "bold", fill: rgb("#1E293B"))[Bản đồ Chuyên đề Chính:]
    #v(4pt)
    - *T0: Quản trị Tạp chí & Phản biện ($N = 1.692$):*\
      _Từ khóa:_ journals, peer review, editors, publishing. Đóng vai trò khung khổ thể chế thẩm định.
    - *T1: Giáo dục, Giảng dạy & GenAI ($N = 1.199$):*\
      _Từ khóa:_ education, students, teaching, genai. Trọng tâm là viết luận học thuật và phản hồi sinh viên.
    - *T2: Dịch máy & Cú pháp NLP ($N = 472$):*\
      _Từ khóa:_ machine translation, multilingual, sentence. Công cụ ngôn ngữ học tính toán truyền thống.
    - *T4: Hỏi đáp RAG & Độ chính xác ($N = 124$):*\
      _Từ khóa:_ answers, rag, retrieval, accuracy, bard. Đánh giá tính xác thực của thông tin trích xuất.
  ]
)

#pagebreak()

// SLIDE 6: Bằng chứng RQ2 - Quỹ đạo động theo thời gian
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[5. Bằng chứng RQ2: Quỹ Đạo Động của Chuyên Đề (2019--2025)]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Theo dõi độ dịch chuyển từ khóa và sự tiến hóa của chủ đề qua 14 mốc thời gian]
#v(0.3cm)

#grid(
  columns: (1.4fr, 1fr),
  gutter: 14pt,
  [
    #image("../figures/fig4_rq2_topics_over_time.png", width: 100%)
  ],
  [
    #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Đặc điểm Quỹ đạo Thời gian:]
    #v(4pt)
    - *Thời kỳ Tiền ChatGPT:* Các đường cong đi ngang thoải; tập trung vào khai phá dữ liệu thư mục và dịch máy.
    - *Thời kỳ Hậu ChatGPT:* Đường quỹ đạo của chủ đề viết học thuật và liêm chính tăng thẳng đứng.
    - *Biến thiên Ngữ nghĩa Từ ngữ:* Ngay trong chủ đề xuất bản, thuật ngữ chuyển dịch từ "thuật toán xếp hạng" sang "AI tạo sinh và xung đột lợi ích phản biện".
  ]
)

#pagebreak()

// SLIDE 7: Bằng chứng RQ2 - Chuyển dịch trước vs sau
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[6. Bằng chứng RQ2: Dịch Chuyển Cơ Cấu Chuyên Đề Trước và Sau ChatGPT]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Tái phân bổ tương đối nguồn lực nghiên cứu giữa hai kỷ nguyên]
#v(0.3cm)

#grid(
  columns: (1.35fr, 1.05fr),
  gutter: 14pt,
  [
    #image("../figures/fig5_rq2_thematic_shift.png", width: 100%)
  ],
  [
    #text(10.5pt, weight: "bold", fill: rgb("#1E293B"))[Định lượng Mức Dịch chuyển:]
    #v(4pt)
    - *T1 (GenAI Giáo dục):* Tăng từ 16,7% ($N = 200$) trước ChatGPT lên *83,3% ($N = 999$)* sau ChatGPT (*tăng 4,97 lần*).
    - *T4 (Hỏi đáp RAG):* Nhảy vọt từ 7,3% lên *92,7% sau ChatGPT* (*hệ số dịch chuyển 11,5 lần*).
    - *T2 (NLP Truyền thống):* Thu hẹp từ *74,8% trước ChatGPT* xuống chỉ còn *25,2% sau ChatGPT*.
    #v(6pt)
    #rect(fill: rgb("#FEF2F2"), stroke: 0.5pt + rgb("#FECACA"), radius: 4pt, inset: 6pt)[
      #text(8pt, fill: rgb("#991B1B"))[
        *Ý nghĩa:* Nghiên cứu lý thuyết ngôn ngữ tính toán bị lấn át bởi các nghiên cứu ứng dụng thực hành và quy chuẩn đạo đức.
      ]
    ]
  ]
)

#pagebreak()

// SLIDE 8: Bằng chứng RQ3 - Ma trận Nhà nghiên cứu trẻ
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[7. Bằng chứng RQ3: Ma Trận Cơ Hội & Bẫy Cấu Trúc cho Tác Giả Trẻ]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Cân đối giữa lợi ích bình đẳng hóa và các nguy cơ phương pháp luận cốt tử]
#v(0.3cm)

#grid(
  columns: (1.35fr, 1.05fr),
  gutter: 14pt,
  [
    #image("../figures/fig6_rq3_opportunities_vs_challenges.png", width: 100%)
  ],
  [
    #text(10pt, weight: "bold", fill: rgb("#065F46"))[Thời cơ Bình đẳng hóa:]
    #text(8.5pt)[
      - *Xóa bỏ Rào cản Tiếng Anh (ESL):* Hoàn thiện cấu trúc ngữ pháp và diễn đạt ý tưởng học thuật chuẩn mực quốc tế.
      - *Trợ giảng Tổng hợp:* Tóm tắt nhanh hàng trăm tài liệu để xây dựng khung lý thuyết.
      - *Tự động hóa Sinh Code:* Hỗ trợ lập trình phân tích và vẽ biểu đồ khoa học.
    ]
    #v(4pt)
    #text(10pt, weight: "bold", fill: rgb("#991B1B"))[Cạm bẫy Phương pháp Luận:]
    #text(8.5pt)[
      - *Ảo giác Trích dẫn (Hallucination):* Trích dẫn tài liệu giả mạo dẫn đến hủy hoại uy tín học thuật.
      - *Nguy cơ Từ chối Bài (Desk Rejection):* Vi phạm quy định khai báo minh bạch của IEEE/Elsevier/Nature.
      - *Xói mòn Tư duy Phản biện:* Suy giảm năng lực phân tích nguyên bản của nghiên cứu sinh.
    ]
  ]
)

#pagebreak()

// SLIDE 9: Khuyến nghị Thực tiễn - Giao thức VDO
#text(16pt, weight: "bold", fill: rgb("#0F172A"))[8. Khuyến Nghị Thực Tiễn: Giao Thức Quản Trị VDO]
#v(0.1cm)
#text(10pt, fill: rgb("#64748B"))[Khung hướng dẫn hành động chuẩn mực dành cho nhà nghiên cứu mới vào nghề]
#v(0.5cm)

#grid(
  columns: (1fr, 1fr, 1fr),
  gutter: 14pt,
  rect(fill: rgb("#EFF6FF"), stroke: 1pt + rgb("#93C5FD"), radius: 6pt, inset: 14pt)[
    #text(13pt, weight: "bold", fill: rgb("#1D4ED8"))[1. VERIFY\ (Xác minh)]
    #v(6pt)
    #text(9pt, fill: rgb("#1E293B"))[
      *Nguyên tắc Không Tin tưởng Tuyệt đối*\
      Không bao giờ trích dẫn tài liệu do AI gợi ý nếu chưa tự mình tải về và đọc trực tiếp bài báo gốc từ nhà xuất bản.
    ]
  ],
  rect(fill: rgb("#F0FDF4"), stroke: 1pt + rgb("#86EFAC"), radius: 6pt, inset: 14pt)[
    #text(13pt, weight: "bold", fill: rgb("#15803D"))[2. DISCLOSE\ (Khai báo)]
    #v(6pt)
    #text(9pt, fill: rgb("#1E293B"))[
      *Minh bạch Phương pháp Luận*\
      Khai báo rõ ràng tên công cụ, phiên bản mô hình và mục đích sử dụng trong phần Phương pháp hoặc Lời cảm ơn.
    ]
  ],
  rect(fill: rgb("#FFFBEB"), stroke: 1pt + rgb("#FDE68A"), radius: 6pt, inset: 14pt)[
    #text(13pt, weight: "bold", fill: rgb("#B45309"))[3. OWN\ (Làm chủ)]
    #v(6pt)
    #text(9pt, fill: rgb("#1E293B"))[
      *Trách nhiệm Thuộc về Con người*\
      AI không thể là tác giả. Tác giả con người chịu toàn bộ trách nhiệm pháp lý, khoa học và đạo đức đối với mọi luận điểm.
    ]
  ]
)

#v(0.5cm)
#text(9.5pt, fill: rgb("#475569"))[
  *Tổng kết Sản phẩm Nghiên cứu của Đề tài:*\
  - Tập dữ liệu sạch OpenAlex: 4.012 bài báo (2019--2025) đầy đủ trường trắc lượng thư mục\
  - Bộ 6 hình đồ họa nghiên cứu đạt chuẩn in ấn xuất bản (300 DPI)\
  - Bảng điều khiển tương tác trực tiếp (Interactive Dashboard) tại cổng `http://localhost:8088/dashboard/`\
  - Hai bản Báo cáo Toàn văn (Tiếng Việt & Tiếng Anh chuẩn IEEE) sẵn sàng in ấn nộp thi
]

#pagebreak()

// SLIDE 10: Kết luận & Hỏi đáp
#align(center + horizon)[
  #text(22pt, weight: "bold", fill: rgb("#0F172A"))[KẾT LUẬN & PHIÊN HỎI ĐÁP BẢO VỆ]
  #v(0.4cm)
  #text(12pt, fill: rgb("#475569"))[
    "Trí tuệ Nhân tạo Tạo sinh đã tạo ra một cuộc đứt gãy lịch sử trong giao tiếp học thuật: tăng gấp đôi sản lượng công bố, thúc đẩy Truy cập Mở và định hình lại căn bản mối quan hệ giữa nhà nghiên cứu và công nghệ."
  ]
  #v(0.8cm)
  #rect(fill: rgb("#F8FAFC"), stroke: 1pt + rgb("#E2E8F0"), radius: 6pt, inset: 14pt)[
    #text(11pt, weight: "bold", fill: rgb("#1E293B"))[
      Xin trân trọng cảm ơn Quý Thầy Cô trong Hội đồng Đánh giá!\
      Kính mong nhận được các câu hỏi và ý kiến đóng góp của Hội đồng.
    ]
  ]
]
