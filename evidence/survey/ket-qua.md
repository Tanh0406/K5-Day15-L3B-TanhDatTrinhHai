# Kết quả khảo sát — ôn tập cuối ngày trên pre-class

## Mục tiêu

Kiểm tra phần khảo sát của giả thuyết 2: sau khi làm sai câu ôn tập, học viên có còn chưa hiểu dù đã đọc lời giải và có quay lại video để tìm đoạn giảng hay không.

## Nguồn và phương pháp

Nguồn là tab **Câu trả lời biểu mẫu 1** của Google Sheet “Khảo sát 2 phút: phần ôn tập cuối ngày trên pre-class (Câu trả lời)”, spreadsheet ID 1_7D4mso0IQGTMVFKb3XWpeILviLJP1pmVLUS0Q_lqPM, GID 582832945. Range đọc lại ngày 28/11/2026 có 22 dòng trả lời và 10 câu hỏi; bản lưu trong repo đã bỏ cột Dấu thời gian và không có cột nhận dạng cá nhân. Phiếu L3A lúc 13:23:57 đã xuất hiện trong nguồn; không thêm trùng. Phiếu “Khác” lúc 14:16:50 cũng được giữ nguyên theo yêu cầu giữ toàn bộ phiếu.

Đếm bằng Python từ evidence/survey/results.csv, không sửa nội dung câu trả lời. Giữ toàn bộ 20 phiếu, kể cả phiếu “Khác” và phiếu 0 ngày.

## Số lượng và tập phân tích

| Chỉ số | Kết quả |
|---|---:|
| Tổng số phiếu | 22 |
| Phiếu L3 hợp lệ | 20 (13 L3A, 7 L3B) |
| Người ngoài L3 | 2 |
| Tập n theo hypothesis | 11 |
| Tập n7 sau khi bỏ “Không đọc lời giải” và “Không nhớ” | 9 |

Tập n gồm câu 1 là L3A/L3B, câu 2 khác “0 ngày”, và câu 5 thuộc 1, 2, 3, 4 trở lên. Có 20 dòng L3 trong nguồn, nên khảo sát **đạt ngưỡng số lượng nguồn ≥20 phiếu L3**. Tuy nhiên, dữ liệu không cung cấp bằng chứng độc lập để xác minh 20 dòng là 20 học viên khác nhau.

## Kết quả định lượng

| Chỉ số theo ngưỡng đã chốt | Tử số / mẫu số | Kết quả | Đối chiếu |
|---|---:|---:|---|
| Q7: “Hiểu một phần” + “Chưa hiểu” trên n7 | 8/9 | 88,9% | Đạt ngưỡng ≥50% |
| Q6: không chọn “Quay lại xem video bài đó” trên n | 9/11 | 81,8% | Đạt ngưỡng ≥60% |
| Q6: có chọn “Bấm Hỏi Snoop” trên n | 3/11 | 27,3% | Mô tả, không phải ngưỡng |

Vì các mẫu đều từ 10 trở lên, báo cáo phần trăm theo quy ước. Phân bố mô tả:

- Thời gian tìm lại video ở n: dưới 1 phút 1, 1–3 phút 2, 3–5 phút 4, trên 5 phút 1, không tìm được 2, không quay lại video 1.
- Mức hiểu vào hôm sau ở n: đã hiểu 5, vẫn chưa chắc 4, quên mất 1, không nhớ 1.
- Hành vi sau câu sai: Hỏi ChatGPT/AI khác 2 phiếu; đọc lời giải rồi làm câu tiếp 2; đọc lời giải + Hỏi ChatGPT/AI khác 2; các tổ hợp còn lại mỗi loại 1.

## Trích dẫn nguyên văn từ Q10

Các câu dưới đây được chép từ phiếu khảo sát, đã bỏ timestamp và không kèm thông tin nhận dạng:

1. “Sai câu lý thuyết, sửa lại và học lý thuyết.”
2. “Sai câu cơ bản.”
3. “Sai nhưng mà quên rồi.”
4. “Sai câu bài tập, quên công thức tính toán và logic.”

## Phát hiện, bằng chứng trái chiều và hạn chế

- Phần lớn người thuộc n7 không chọn “Hiểu rõ”; đây là bằng chứng ủng hộ nhánh “đọc lời giải vẫn chưa đủ” trong mẫu này.
- Tuy vậy, có 1/9 người trong n7 chọn “Hiểu rõ”, và 5/11 người nói đến hôm sau đã hiểu. Vì vậy không nên diễn giải thành mọi học viên đều gặp pain.
- Có 20 dòng phiếu L3 trong nguồn, đạt ngưỡng số lượng; mẫu vẫn chưa chứng minh chắc chắn người trả lời là 20 cá nhân khác nhau ngoài cấu hình biểu mẫu được ghi trong tài liệu.
- Không có dữ liệu phỏng vấn trực tiếp trong repo để kiểm tra phần “vì sao” và không được dùng các câu trả lời khảo sát thay cho phỏng vấn.

## Kết luận cho giả thuyết 2

**Khảo sát ủng hộ một phần giả thuyết 2:** cả hai ngưỡng định lượng đã chốt đều đạt (8/9 và 9/11), nhưng nguồn khảo sát chưa đạt điều kiện tối thiểu 20 học viên L3 và chưa có phỏng vấn trực tiếp để kiểm tra nguyên nhân. Kết luận chung của nhóm cần giữ trạng thái chưa đủ bằng chứng cho phần “vì sao”.
