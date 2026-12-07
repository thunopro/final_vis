# Kịch bản thuyết trình (khoảng 10 phút, 15 slide)

Nguyên tắc: dòng xanh trên mỗi slide kết quả cho biết slide đó trả lời RQ nào; tiêu đề chính là câu trả lời, chỉ cần đọc to tiêu đề rồi chỉ vào hình và con số tô vàng.

| # | Tiêu đề slide | Thời gian | Nói gì |
|---|---|---|---|
| 1 | arXiv after ChatGPT | 0:20 | Giới thiệu tên và đề tài. |
| 2 | We know AI changed how papers are written… | 0:50 | Các nghiên cứu trước đo câu chữ. Đề tài này đo 3 thứ: Volume, Fields, Authors. So sánh trước và sau 30/11/2022 trên toàn bộ arXiv. |
| 3 | 3.2 million records become 1.98 million clean papers | 0:50 | Đi qua các bước làm sạch dữ liệu. Số liệu khớp thống kê chính thức 99,8–100,3%. |
| 4 | Two things to handle… | 0:50 | Tháng 1 ít bài nên so sánh các khoảng cùng tháng. Số tác giả lệch rất mạnh nên dùng trung vị và tỉ lệ. |
| 5 | Method: monthly series… | 0:50 | Sơ đồ 4 bước. Cửa sổ trước và sau, mỗi cửa sổ 36 tháng, có thêm cửa sổ nền và phần mở rộng 2026. Kiểm định Mann–Whitney. |
| 6 | One paper becomes one row… | 0:40 | Ví dụ bài 2511.14688. Gộp lại thì tỉ lệ bài CS từ 10 tác giả tăng từ 2,38% lên 5,61%. |
| 7 | Growth stalled in 2021–22… | 0:45 | Tăng khoảng +2%/năm, rồi +16,5%/năm. Trung bình mỗi tháng: 15 nghìn, 20 nghìn, 29,5 nghìn. |
| 8 | Computer science is now half of arXiv… | 0:40 | CS chiếm 48% năm 2026, nhưng tốc độ tăng giống trước ChatGPT. |
| 9 | Inside computer science, AI categories… | 0:40 | cs.AI +166%, cs.CL +125%, trong khi hep-th chỉ +4%. |
| 10 | Fewer papers now span several fields | 0:40 | Tỉ lệ bài đăng chéo từ 57,4% xuống 50,9%, giảm ở mọi lĩnh vực. |
| 11 | Four to nine authors… | 0:30 | Trung vị số tác giả tăng từ 3 lên 4. |
| 12 | Big CS teams tripled… | 0:50 | Hai chiều ngược nhau: nhóm lớn trong CS tăng gấp ba, còn bài một tác giả tăng trở lại năm 2026. |
| 13 | Two trends sped up… | 0:40 | Sáu chỉ số chia thành 3 nhóm: tăng tốc, tiếp tục xu hướng cũ, đảo chiều. |
| 14 | Answers to the three questions | 1:00 | RQ1: số bài tăng tốc trở lại (15.110 → 20.211 bài/tháng). RQ2: CS giữ nhịp tăng cũ, phần tăng dồn vào AI, bài đăng chéo giảm. RQ3: nhóm tác giả lớn hơn (trung vị 3 → 4), nhóm CS lớn tăng gấp ba, bài một tác giả quay lại. Cuối cùng nêu giới hạn. |
| 15 | Thank you | 0:10 | Mời đặt câu hỏi. |

## Câu hỏi có thể gặp

**Q: Làm sao biết thay đổi là do ChatGPT?**
Không khẳng định được. Thiết kế nghiên cứu là mô tả. Cùng giai đoạn còn có các sự kiện khác: phục hồi sau COVID, tài trợ cho AI tăng, chính sách kiểm duyệt của arXiv thay đổi. Đề tài chỉ ra *khi nào* và *ở đâu* thay đổi diễn ra.

**Q: Vì sao chọn cửa sổ 36 tháng Dec–Nov?**
Hai cửa sổ có độ dài bằng nhau và gồm cùng các tháng, nên ảnh hưởng mùa vụ (tháng 1 thấp, tháng 10 cao) triệt tiêu. Cửa sổ "sau" bắt đầu ngay tháng ChatGPT ra mắt.

**Q: Vì sao dùng Mann–Whitney mà không dùng t-test?**
Số tác giả lệch phải rất mạnh (skewness khoảng 36), và 36 giá trị theo tháng không chắc có phân phối chuẩn. Mann–Whitney dựa trên thứ hạng, nên không cần giả định phân phối chuẩn.

**Q: p-value gần 0 thì có ý nghĩa gì?**
Với hơn 500 nghìn bài mỗi cửa sổ, gần như mọi chênh lệch đều có ý nghĩa thống kê. Vì vậy đề tài đọc độ lớn của thay đổi (pp, %), không chỉ đọc p.

**Q: arXiv có đại diện cho khoa học thế giới không?**
Không. arXiv chỉ gồm các ngành định lượng, khoảng 6,9% số bài S&E toàn cầu (NSB 2026), nên kết luận chỉ áp dụng cho arXiv.

**Q: Số liệu năm 2026 có đáng tin không?**
Năm 2026 mới có tháng 1 đến tháng 9. Tháng 10 bị loại vì chưa đủ tháng. Tháng 9/2026 có 39.258 bài, khớp với thống kê chính thức (40.363). Đây là dấu hiệu sớm và cần dữ liệu đủ năm để khẳng định.

**Q: Tại sao lĩnh vực lấy theo primary category?**
Primary category là mã đầu tiên trong cột `categories`, do tác giả chọn làm chuyên mục chính. Các mã còn lại được dùng để đo tỉ lệ đăng chéo.
