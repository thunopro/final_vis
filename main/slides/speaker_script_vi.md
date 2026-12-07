# Kịch bản thuyết trình (10 phút, 15 slide)

Mạch: vì sao hỏi → 3 câu hỏi → dữ liệu → khám phá → phương pháp → RQ1, RQ2, RQ3 → bảng tổng kết → giới hạn.
Đọc tiêu đề (là câu kết luận) trước, rồi chỉ vào hình để chứng minh.

| # | Slide | Thời gian | Nói gì (gợi ý) |
|---|---|---|---|
| 1 | Tiêu đề | 0:15 | "Em là Thụ, đề tài là arXiv trước và sau ChatGPT." |
| 2 | Why this question | 0:40 | "Sau ChatGPT, các từ như *delve* xuất hiện nhiều hơn hẳn trong abstract, nghĩa là cách viết đã đổi. Nhưng chưa ai xem số lượng bài, lĩnh vực và quy mô nhóm có đổi không." |
| 3 | Three questions | 0:30 | Đọc 3 câu hỏi. |
| 4 | Our data | 0:35 | "Toàn bộ arXiv, 3,2 triệu bài; mỗi bài có ngày nộp, chuyên mục, danh sách tác giả, như bài này." |
| 5 | Cleaning | 0:35 | "Bỏ trùng, bỏ bài bị rút, giữ 12/2016–9/2026, còn khoảng 2 triệu bài. Số theo năm khớp số chính thức của arXiv, lệch dưới 0,3%." |
| 6 | Two patterns | 0:45 | "Tháng 1 luôn ít, tháng 10 luôn nhiều, nên em so sánh cùng các tháng. Có bài vài nghìn tác giả, nên em dùng tỉ lệ và trung vị thay cho trung bình." |
| 7 | Method | 0:50 | "Kỹ thuật Family D: làm sạch, mô tả từng bài, đếm theo tháng, rồi so sánh 3 năm trước với 3 năm sau ChatGPT. Ba năm sớm hơn để xem xu hướng có từ trước không; 2026 chỉ để tham khảo. Kiểm định Mann–Whitney." |
| 8 | RQ1 | 0:50 | "2021–22 gần như đứng yên, sau đó tăng 12–17% mỗi năm. Tính theo cửa sổ, tăng khoảng một phần ba, nhưng giai đoạn trước cũng tăng gần như vậy, nên không thể nói ChatGPT gây ra." |
| 9 | Field mix | 0:35 | "Khoa học máy tính từ khoảng 1/5 lên gần một nửa, nhưng xu hướng này có từ trước ChatGPT." |
| 10 | Categories | 0:35 | "Trong khoa học máy tính, thị giác máy tính và xử lý ngôn ngữ tăng tỉ trọng nhiều nhất." |
| 11 | Cross-listing | 0:40 | "Từ 2024, bài gắn từ hai chuyên mục trở lên giảm ở mọi ngành. Trả lời RQ2." |
| 12 | Team size | 0:30 | "Từ 2023, nhóm 4–9 tác giả phổ biến nhất." |
| 13 | Solo and big teams | 0:50 | "Bài khoa học máy tính có từ 10 tác giả tăng từ 3% lên 8%. Nhưng 2026 bài một tác giả tăng lại ở mọi ngành, kể cả khi so cùng tháng. Trả lời RQ3." |
| 14 | Answers table | 0:45 | Đọc theo hàng: trước, sau, 2026. "Các thay đổi năm 2026 mới là tín hiệu." |
| 15 | Limits + Thank you | 0:30 | "Đây là thay đổi của arXiv, không chứng minh ChatGPT gây ra; arXiv chỉ khoảng 7% số bài khoa học; 2026 chưa đủ năm. Em cảm ơn." |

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
