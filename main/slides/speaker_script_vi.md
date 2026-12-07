# Kịch bản thuyết trình (10 phút, 18 slide)

Mạch: vì sao hỏi → 3 câu hỏi → dữ liệu → khám phá dữ liệu → phương pháp → trả lời RQ1, RQ2, RQ3 → bảng tổng kết → giới hạn.
Tiêu đề mỗi slide là một câu kết luận: đọc tiêu đề trước, rồi chỉ vào hình để chứng minh.

| # | Slide | Thời gian | Nói gì (gợi ý) |
|---|---|---|---|
| 1 | Tiêu đề | 0:15 | "Em là Thụ, đề tài là arXiv trước và sau ChatGPT." |
| 2 | Why this question | 0:40 | "Đã có nghiên cứu cho thấy sau 2022 các từ như *delve* xuất hiện nhiều hơn hẳn trong abstract, tức là ChatGPT đã thay đổi cách viết. Nhưng chưa rõ lượng bài, lĩnh vực và nhóm tác giả có đổi không." |
| 3 | Three questions | 0:30 | Đọc 3 câu hỏi: số lượng, lĩnh vực, tác giả. |
| 4 | Our data | 0:30 | "Dữ liệu là toàn bộ arXiv, 3,2 triệu bài; mỗi bài có ngày nộp, chuyên mục và danh sách tác giả, như bài ví dụ này." |
| 5 | Cleaning | 0:35 | "Bỏ trùng và bài bị rút, giữ từ 12/2016 đến 9/2026, còn khoảng 2 triệu bài. Số theo năm khớp số chính thức của arXiv, sai lệch dưới 0,3%." |
| 6 | Seasonality | 0:30 | "Tháng 1 luôn ít, tháng 10 luôn nhiều. Vì vậy em luôn so sánh các khoảng có cùng các tháng." |
| 7 | Authors skew | 0:30 | "Đa số bài có 2–5 tác giả, nhưng có bài vài nghìn tác giả, nên em dùng trung vị và tỉ lệ thay cho trung bình." |
| 8 | Method | 0:40 | "Kỹ thuật Family D: làm sạch, mô tả từng bài, đếm theo tháng, rồi so sánh trước và sau. Các ô nét đứt là bước kiểm tra." |
| 9 | Windows | 0:30 | "Ba năm trước ChatGPT so với ba năm sau. Thêm ba năm sớm hơn để xem xu hướng có từ trước không. 2026 chỉ để tham khảo." |
| 10 | RQ1 | 0:50 | "Năm 2021–22 gần như đứng yên, sau đó tăng khoảng 16% mỗi năm. Mỗi tháng nhiều hơn khoảng một phần ba, nhưng ba năm trước đó cũng tăng gần như vậy, nên không thể nói ChatGPT gây ra." |
| 11 | Field mix | 0:35 | "Khoa học máy tính tăng từ khoảng 1/5 lên gần một nửa số bài; vật lý và toán giảm tỉ trọng." |
| 12 | AI topics | 0:35 | "Trong khoa học máy tính, các chuyên mục AI, xử lý ngôn ngữ và thị giác máy tính tăng tỉ trọng nhiều nhất." |
| 13 | Cross-listing | 0:40 | "Từ 2024, tỉ lệ bài đăng ở hơn một lĩnh vực giảm ở mọi ngành. Trả lời RQ2." |
| 14 | Team size | 0:30 | "Nhóm 4–9 tác giả giờ phổ biến nhất." |
| 15 | Solo and big teams | 0:50 | "Bài khoa học máy tính có từ 10 tác giả tăng gấp ba. Nhưng năm 2026 bài một tác giả tăng lại ở mọi ngành, kể cả khi so cùng tháng; đây là tín hiệu, cần chờ đủ năm. Trả lời RQ3." |
| 16 | Answers table | 0:40 | Đi theo từng dòng: trước, sau, 2026. |
| 17 | Limits | 0:25 | "Nghiên cứu cho biết cái gì đổi và khi nào, không cho biết vì sao. Chỉ là arXiv. 2026 chưa đủ năm." |
| 18 | Thank you | 0:05 | Mời đặt câu hỏi. |

Tổng khoảng 9 phút 50 giây.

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
