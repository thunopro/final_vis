# Kịch bản thuyết trình (khoảng 10 phút, 16 slide)

Cách trình bày: nêu lần lượt từng câu hỏi nghiên cứu (slide chữ lớn), sau đó đưa bảng trả lời. Trong mọi bảng, cột tô vàng nhạt là giai đoạn sau ChatGPT, ô vàng đậm là con số chính. Mọi số trong bảng do `make_tables.py` lấy thẳng từ `outputs/tables/*.csv`.

| # | Slide | Thời gian | Nói gì |
|---|---|---|---|
| 1 | Tiêu đề | 0:15 | Giới thiệu tên và đề tài. |
| 2 | Three research questions | 0:40 | Đọc lần lượt RQ1, RQ2, RQ3. So sánh 36 tháng trước và 36 tháng sau ChatGPT (30/11/2022). |
| 3 | Data and method | 0:40 | Nguồn dữ liệu: 3,2 triệu bản ghi, làm sạch còn 1,98 triệu bài, khớp 99,8–100,3% với số chính thức. Nêu cửa sổ so sánh, các chỉ số và phép thống kê. |
| 4 | Sơ đồ phương pháp | 0:40 | 4 bước: chuẩn bị, đo từng bài, lập chuỗi theo tháng, so sánh cửa sổ. |
| 5 | RQ1 Volume | 0:10 | Đọc câu hỏi RQ1. |
| 6 | Bảng số bài theo năm | 0:45 | Năm 2021–22 chỉ tăng khoảng 2% (chữ cam). Từ 2023 tăng +12,5%, rồi +16,5% năm 2024 và 2025. |
| 7 | Bảng các cửa sổ | 0:45 | Trung bình mỗi tháng: 15.110 bài trước, 20.211 bài sau ChatGPT (Mann–Whitney p < 0,001), 29.532 bài năm 2026. Đọc câu trả lời RQ1. |
| 8 | RQ2 Fields | 0:10 | Đọc câu hỏi RQ2. |
| 9 | Bảng tỉ trọng lĩnh vực | 0:40 | CS từ 21% (2017) lên 47,6% (2026), tăng +9,3 điểm phần trăm; vật lý −5,7, toán −2,9. |
| 10 | Bảng các danh mục | 0:40 | Tăng mạnh nhất là các mảng AI: cs.AI +165,7%, cs.CL +124,6%. Vật lý gần như đứng yên. |
| 11 | Bảng bài đăng chéo | 0:40 | Tỉ lệ bài đăng chéo giảm từ 55,7% (2022) xuống 50,9% (2026), giảm ở mọi lĩnh vực. Đọc câu trả lời RQ2. |
| 12 | RQ3 Authors | 0:10 | Đọc câu hỏi RQ3. |
| 13 | Bảng quy mô nhóm theo năm | 0:40 | Nhóm 4–9 tác giả lên 44,8% (2025). Bài một tác giả giảm đến 2024 rồi lên 14,8% năm 2026. |
| 14 | Bảng theo lĩnh vực | 0:45 | Trung vị tăng từ 3 lên 4. Bài CS từ 10 tác giả trở lên: 2,4% → 5,6%. Bài một tác giả năm 2026 tăng ở mọi lĩnh vực. Đọc câu trả lời RQ3. |
| 15 | Answers to the three research questions | 1:00 | Chốt lại 3 câu trả lời kèm con số chính, sau đó nêu giới hạn. |
| 16 | Thank you | 0:10 | Mời đặt câu hỏi. |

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
