# Kịch bản thuyết trình (khoảng 10–11 phút, 22 slide)

Cách trình bày: nêu lần lượt từng RQ, sau đó trả lời bằng biểu đồ. Tiêu đề slide chính là câu trả lời; dòng chữ xanh phía trên cho biết slide thuộc RQ nào. Slide cuối mỗi RQ có ô vàng "Answer". Bảng số chỉ xuất hiện một lần, ở slide tổng kết.

| # | Slide | Thời gian | Nói gì |
|---|---|---|---|
| 1 | Tiêu đề | 0:15 | Giới thiệu. |
| 2 | Three research questions | 0:35 | Đọc RQ1–RQ3. Đây là so sánh mô tả, không kết luận nhân quả. |
| 3 | Preparation | 0:35 | Phễu làm sạch: 3,2 triệu bản ghi → 1,98 triệu bài. Các cột dùng không bị thiếu giá trị. |
| 4 | Validation | 0:25 | Số bài theo năm khớp thống kê chính thức của arXiv ở mức 99,8–100,3%. |
| 5 | EDA: growth & seasonality | 0:35 | Số bài tăng đều; tháng 1 thấp, tháng 10 cao nên phải so sánh cùng tháng. |
| 6 | EDA: skew & fields | 0:30 | Số tác giả lệch mạnh (trung vị 3, tối đa 3.435) nên dùng trung vị và tỉ lệ; các lĩnh vực khác nhau. |
| 7 | Technique pipeline | 0:35 | Family D, 4 bước. Các ô nét đứt là kiểm tra và kiểm định. |
| 8 | Windows + example | 0:35 | Các cửa sổ 36 tháng; bài 2511.14688 đi qua pipeline. |
| 9 | RQ1 | 0:05 | Đọc câu hỏi. |
| 10 | Yearly growth | 0:30 | +2% năm 2021–22, rồi lên 16,5%. Cột 2026 gạch chéo vì mới có tháng 1–9. |
| 11 | Monthly windows | 0:40 | 15.110 → 20.211 bài/tháng. Trả lời RQ1: tốc độ theo cửa sổ gần như cũ (+33,8% so với +30,7%); điểm mới là tăng vọt sau giai đoạn chững 2021–22. |
| 12 | RQ2 | 0:05 | Đọc câu hỏi. |
| 13 | Field mix | 0:30 | CS từ 21% lên 48%, nhịp tăng như trước (+74% so với +73%). |
| 14 | Categories | 0:35 | Xét 70 danh mục, 11 danh mục tăng nhanh nhất đều thuộc CS, dẫn đầu cs.AI (+166%) và cs.CL (+125%). |
| 15 | Cross-listing | 0:35 | Tỉ lệ đăng chéo giảm từ 2024. So cùng tháng: 54,4% → 50,9%. Trả lời RQ2. |
| 16 | RQ3 | 0:05 | Đọc câu hỏi. |
| 17 | Team size | 0:30 | Nhóm 4–9 tác giả phổ biến nhất. |
| 18 | Solo & large teams | 0:40 | Nhóm CS từ 10 tác giả trở lên tăng gấp ba. Bài một tác giả, so cùng tháng: 10,8% → 14,8%, cần cả năm để khẳng định. Trả lời RQ3. |
| 19 | Synthesis | 0:30 | Sáu chỉ số chia 3 nhóm: tăng tốc, tiếp tục, đảo chiều. |
| 20 | Answers table | 0:50 | Đọc bảng: cùng mốc trước, sau và 2026 cho mọi chỉ số. |
| 21 | Limits & sources | 0:30 | Không kết luận nhân quả; arXiv khoảng 6,9% sản lượng thế giới; năm 2026 chưa đủ; số lượng không phản ánh chất lượng. |
| 22 | Thank you | 0:05 | Mời đặt câu hỏi. |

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
