# Kịch bản thuyết trình (khoảng 10 phút, 14 slide)

| # | Slide | Thời gian | Nội dung nói |
|---|---|---|---|
| 1 | Tiêu đề | 0:20 | Giới thiệu tên, mã sinh viên và đề tài: nghiên cứu trên arXiv thay đổi thế nào trước và sau ChatGPT. |
| 2 | Vấn đề và RQ | 0:50 | Các nghiên cứu trước chủ yếu đo sự thay đổi về câu chữ (delve, underscore). Đề tài này đo cấu trúc: số lượng bài, lĩnh vực và số tác giả. Có ba câu hỏi RQ1–RQ3. Đây là nghiên cứu mô tả, chỉ kết luận về arXiv và không khẳng định quan hệ nhân quả. |
| 3 | Profiling & chuẩn bị | 0:50 | Dữ liệu gồm 3,22 triệu bản ghi. Sau khi bỏ trùng lặp, bỏ bài bị rút và lọc theo cửa sổ thời gian còn 1,98 triệu bài. Ngày nộp lấy từ phiên bản đầu tiên. Số bài theo năm khớp với thống kê chính thức của arXiv ở mức 99,8–100,3%. |
| 4 | EDA | 0:50 | Có hai phát hiện. Thứ nhất, dữ liệu có tính mùa vụ: tháng 1 thấp, tháng 10 cao, nên phải so sánh các khoảng cùng tháng. Thứ hai, số tác giả lệch phải rất mạnh, nên dùng trung vị [IQR] và tỉ lệ. |
| 5 | Sơ đồ kỹ thuật | 0:50 | Pipeline gồm 4 bước: chuẩn bị, đo từng bài, lập chuỗi theo tháng, so sánh các cửa sổ. Đầu ra là RQ1–RQ3. Các ô nét đứt là kiểm tra và kiểm định. |
| 6 | Cửa sổ + ví dụ | 0:50 | Hai cửa sổ trước và sau, mỗi cửa sổ 36 tháng, cùng tháng Dec–Nov. Có thêm cửa sổ nền 2016–19 và phần mở rộng 2026. Ví dụ bài 2511.14688 đi qua pipeline. Tỉ lệ bài CS có từ 10 tác giả trở lên tăng từ 2,38% lên 5,61%. |
| 7 | RQ1 | 0:50 | Hai năm 2021–22 tăng chậm (khoảng +2%), sau đó tăng nhanh trở lại +12,5% đến +16,5% mỗi năm. Trung bình mỗi tháng tăng từ 15 nghìn lên 20 nghìn, năm 2026 là 29,5 nghìn. |
| 8 | RQ2 lĩnh vực | 0:50 | Tỉ trọng CS tiếp tục tăng với tốc độ như trước (+74% so với +73%). Thay đổi mới nằm bên trong CS: các mảng AI tăng mạnh nhất, cs.CL +125% và cs.AI +166%. |
| 9 | RQ2 cross-list | 0:40 | Tỉ lệ bài đăng chéo nhiều chuyên mục tăng đến năm 2020 rồi đi ngang. Từ 2025 tỉ lệ này giảm, xuống 50,9% năm 2026, và giảm ở mọi lĩnh vực. |
| 10 | RQ3 quy mô nhóm | 0:40 | Trung vị số tác giả tăng từ 3 lên 4. Nhóm 4–9 tác giả trở thành phổ biến nhất (45%). |
| 11 | RQ3 phân hóa | 0:50 | Có hai chiều ngược nhau. Bài CS có từ 10 tác giả trở lên tăng gấp ba. Bài một tác giả giảm liên tục 8 năm, đến 2026 tăng lại lên 14,8% ở mọi lĩnh vực. |
| 12 | Tổng hợp | 0:40 | Sáu chỉ số chia thành ba nhóm. Tăng tốc: số lượng bài, nhóm CS lớn. Tiếp tục xu hướng cũ: tỉ trọng CS, nhóm 4–9 tác giả. Đảo chiều: đăng chéo, bài một tác giả. |
| 13 | Kết luận & giới hạn | 0:50 | Trả lời 3 RQ. Bài học về phương pháp: chuỗi thời gian kết hợp với cửa sổ nền giúp tách thay đổi mới khỏi xu hướng cũ. Giới hạn: không có kết luận nhân quả, chỉ áp dụng cho arXiv, năm 2026 mới có 9 tháng. |
| 14 | Cảm ơn | 0:10 | Mời đặt câu hỏi. |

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
