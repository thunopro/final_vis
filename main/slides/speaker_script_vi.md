# Kịch bản thuyết trình (khoảng 10–11 phút, 24 slide)

Nêu lần lượt từng RQ, rồi trả lời bằng biểu đồ. Tiêu đề slide là câu trả lời; slide cuối mỗi RQ có ô vàng "Answer".

| # | Slide | Thời gian | Nói gì |
|---|---|---|---|
| 1 | Tiêu đề | 0:15 | Giới thiệu. |
| 2 | Three research questions | 0:35 | Đọc RQ1–RQ3. Đây là so sánh mô tả trước và sau 30/11/2022, không kết luận nhân quả. |
| 3 | Preparation | 0:30 | Làm sạch: 3,2 triệu bản ghi còn 1,98 triệu bài (bỏ trùng lặp, bỏ bài bị rút, cắt theo khoảng thời gian). Các cột dùng không thiếu giá trị nào. |
| 4 | Validation | 0:20 | Số bài theo năm khớp thống kê chính thức của arXiv: 99,8–100,3%. |
| 5 | EDA growth | 0:20 | Số bài tăng đều; đường trung bình động 12 tháng. |
| 6 | EDA seasonality | 0:25 | Tháng 1 thấp, tháng 10 cao, nên so sánh cùng tháng. |
| 7 | EDA authors | 0:25 | Số tác giả lệch rất mạnh, nên dùng trung vị và tỉ lệ. |
| 8 | Technique | 0:35 | Family D: 5 bước dẫn đến RQ1–RQ3; ô nét đứt là bước kiểm tra. |
| 9 | Windows | 0:25 | Ba cửa sổ 36 tháng; so sánh chính là sau với trước. |
| 10 | Example | 0:25 | Một bài thành một dòng; gộp lại: 2,38% → 5,61%. |
| 11 | RQ1 | 0:05 | Đọc câu hỏi. |
| 12 | Growth by year | 0:30 | Năm 2021–22 tăng khoảng 2%, đến 2025 tăng 16,5%. Cột 2026 gạch chéo vì mới có tháng 1–9. |
| 13 | Monthly windows | 0:35 | Trả lời RQ1: trung bình 15.110 → 20.211 bài/tháng (+33,8%), gần bằng mức +30,7% của giai đoạn trước. |
| 14 | RQ2 | 0:05 | Đọc câu hỏi. |
| 15 | Field mix | 0:30 | CS từ 21% lên 48% số bài. |
| 16 | Categories | 0:30 | Các danh mục AI tăng tỉ trọng nhiều nhất. |
| 17 | Cross-listing | 0:35 | Tỉ lệ đăng chéo giảm từ 2024. Trả lời RQ2. |
| 18 | RQ3 | 0:05 | Đọc câu hỏi. |
| 19 | Team size | 0:30 | Nhóm 4–9 tác giả chiếm nhiều nhất. |
| 20 | Solo and large teams | 0:40 | Nhóm CS từ 10 tác giả trở lên tăng gấp ba; bài một tác giả tăng lại năm 2026. Trả lời RQ3. |
| 21 | Synthesis | 0:30 | Sáu chỉ số: tăng tốc, tiếp tục xu hướng cũ, hoặc đảo chiều. |
| 22 | Answers table | 0:45 | Cùng mốc so sánh cho mọi chỉ số: giai đoạn trước, giai đoạn sau, 2026. |
| 23 | Limits | 0:20 | Không kết luận nhân quả; chỉ là arXiv; năm 2026 chưa đủ. |
| 24 | Thank you | 0:05 | Mời đặt câu hỏi. |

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
