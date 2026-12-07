# Kịch bản thuyết trình 10 phút — 14 slide chính (+8 slide dự phòng)

> Bám đúng 4 phần thầy yêu cầu: **1 Data profiling & preparation → 2 EDA → 3 Technique diagram/architecture → 4 Results, findings & kiểm định**. Thanh lộ trình góc phải mỗi slide cho giám khảo biết đang ở phần nào.
> Mỗi biểu đồ đọc theo khung Week 11: **Describe → Notice → Limit → Check next**. Nói chậm, 1 thông điệp/slide, không flex.

| # | Phần | Slide | Thời gian | Nói gì |
|---|---|---|---|---|
| 1 | — | Tiêu đề | 0:15 | "Em nghiên cứu sinh viên dùng ChatGPT cho **những việc nào cùng nhau**." |
| 2 | — | Vấn đề + 3 RQ + lộ trình | 0:40 | Khảo sát chỉ cho 1 cột/việc → không thấy tổ hợp. RQ1 mô tả → RQ2 kỹ thuật mạng → RQ3 giải thích & kiểm định. Bài đi qua 4 phần như thanh bên dưới. |
| 3 | **1** | Dataset card & semantic types | 0:40 | Nguồn công khai, 2 đợt, mỗi dòng = 1 phản hồi, **không có ID**. Q18 lưu dạng số nhưng là **thang thứ bậc** → em không lấy trung bình mã, mà dùng "% ít nhất Thỉnh thoảng". |
| 4 | **1** | 8 kiểm tra profiling | 0:50 | Đi nhanh theo 8 tiêu chí của thầy. Nhấn 3 điểm in đậm: không có ID (không xác nhận được tính duy nhất); tuổi có giá trị 2 và 2006 (gõ năm sinh) → bỏ biến tuổi; 4–5% trả lời giống hệt cả 12 câu → sẽ kiểm định. |
| 5 | **1** | Preparation | 0:35 | Mỗi quyết định có lý do và số dòng bị ảnh hưởng. Không điền khuyết vì thiếu < 1%. Còn 15.633 và 19.176 người dùng; sau làm sạch: 0 trùng, 0 thiếu, 0 sai mã. |
| 6 | **2** | RQ1 dumbbell | 0:45 | Đọc theo 4 bước trên slide. **Tất cả 12 việc đều tăng**. Giới hạn: hai nhóm SV khác nhau. Câu hỏi tiếp: việc nào đi *cùng nhau*? |
| 7 | **2** | Đa biến theo ngành | 0:40 | Thêm đúng **một** biến bối cảnh có lý do: ngành. Coding 51% ở khối kỹ thuật so với 24% ở khối xã hội → một cụm "lập trình" có thể chỉ do cơ cấu ngành → em kiểm tra lại ở V3d. |
| 8 | **3** | 5 câu hỏi kỹ thuật | 0:50 | Trả lời đúng 5 câu thầy yêu cầu. Câu chốt: "Việc phổ biến gặp nhau do may rủi – em chỉ giữ những cặp gặp nhau **nhiều hơn may rủi**." |
| 9 | **3** | Sơ đồ kiến trúc | 0:40 | Trái → phải: dữ liệu (xám) → 4 bước phương pháp (xanh) → đầu ra (cam); 4 ô kiểm định nét đứt (xanh lá). Số trên mũi tên là kích thước dữ liệu. |
| 10 | **3** | Ví dụ 5 SV × 4 việc | 0:35 | Write & Proof: trong 3 người dùng ít nhất một việc, 2 người dùng cả hai → J = 0,67. Xáo trộn 1.000 lần giữ nguyên tổng hàng/cột → nếu J thật cao hơn hẳn thì giữ cạnh. |
| 11 | **4** | RQ2 mạng 3 cụm | 0:50 | 3 cụm, **giống hệt ở 2 đợt** (ARI = 1): kỹ năng viết (chặt nhất), giải bài & học tập, học thuật & nghiên cứu (lỏng nhất). Đợt 2 dày hơn chứ không đổi cấu trúc. |
| 12 | **4** | V1 null model | 0:35 | Độ phổ biến giải thích phần lớn đồng sử dụng thô (r = 0,91/0,95). Chỉ 20/21 trên 66 cặp vượt mức ngẫu nhiên → đó là xương sống tạo ra các cụm. |
| 13 | **4** | V2–V4 | 0:50 | Bootstrap: 2 cụm lõi giữ 96–100%. Brainstorming là cầu nối. Ngưỡng chặt: cụm học thuật tách. Bỏ straight-liner: không đổi. Chỉ Social Sciences: cụm giải bài vẫn còn → **không phải do cơ cấu ngành**. 100 seed: y hệt. |
| 14 | — | Kết luận & giới hạn | 0:40 | Bảng RQ → phương pháp → bằng chứng → phát hiện. 4 giới hạn. Thông điệp: 3 kiểu dùng ổn định; hướng dẫn chỉ nhắm "AI viết bài" có thể bỏ sót kiểu giải bài & học tập. |

**Tổng ≈ 9:45.**

---

## Câu hỏi phản biện có thể gặp

1. **Sao không dùng K-means/PCA/hồi quy?** Câu hỏi là quan hệ giữa các *việc*, không phải phân nhóm *sinh viên* hay dự báo. Mạng đồng xuất hiện trả lời trực tiếp và trực quan.
2. **Null model làm gì?** Giữ tổng cột (việc phổ biến vẫn phổ biến) và tổng hàng (người dùng nhiều vẫn dùng nhiều). Phần còn dư mới là "ưa kết hợp" thật. Đây là cách chuẩn trong sinh thái học (Gotelli 2000; Strona 2014).
3. **Sao z = 3,29?** Tương ứng p < 0,001 hai phía, gần với Bonferroni cho 66 cặp. Ngưỡng này chốt trước khi xem kết quả.
4. **Sao ≥ 3?** Chốt trước. Ngưỡng ≥ 4 được báo cáo trung thực: cụm học thuật thay đổi, hai cụm còn lại giữ nguyên.
5. **ARI là gì?** Mức giống nhau giữa hai cách chia cụm: 1 = y hệt, 0 = như ngẫu nhiên.
6. **Có kết luận nhân quả "ChatGPT làm SV dùng nhiều hơn" không?** Không. Hai đợt là hai nhóm SV khác nhau, đều sau khi ChatGPT ra đời, mẫu thuận tiện.
7. **Mẫu có đại diện thế giới không?** Không. Vì vậy em giới hạn 300 SV/nước: cụm gần như giữ nguyên (ARI 0,74, chỉ brainstorming đổi chỗ).
8. **Vì sao bỏ biến tuổi?** Profiling cho thấy tuổi có giá trị 2 và 2006 (gõ năm sinh). Tuổi không cần cho RQ, nên em không dùng thay vì đoán cách sửa.
9. **Straight-liner là gì, có ảnh hưởng không?** Người chọn cùng một mức cho cả 12 câu (4–5%). Loại họ đi thì kết quả y hệt (ARI = 1,00).
10. **Hạn chế của bootstrap?** Bootstrap dùng lại trung bình/độ lệch null của mẫu đầy đủ, nên hơi đánh giá thấp độ bất định ở các cạnh sát ngưỡng. Điều này đã ghi trong paper.
