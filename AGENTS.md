# AGENTS.md

Luật ngắn, luôn áp dụng. Skill tự được chọn theo mô tả; không nạp sẵn, không dùng `@file` để kéo cả skill vào đây.

- **RTK**: thêm `rtk` trước lệnh shell được hỗ trợ (`rtk git status`, `rtk dotnet test`), trừ khi hook đã tự thêm. Cần output nguyên bản thì dùng `rtk proxy <cmd>`. Máy không có RTK thì chạy lệnh thường.
- **Đọc ít**: tìm trước, chỉ đọc đoạn liên quan, không đọc lại file vừa sửa. Giữ nguyên văn lỗi.
- **Trả lời ngắn**: dùng ngôn ngữ của người dùng, kết quả trước, bỏ lời thừa. Giữ nguyên code, lệnh, đường dẫn, lỗi. Viết câu đầy đủ khi nói về rủi ro hoặc thao tác không hoàn tác được.
- **Code ít**: làm thay đổi nhỏ nhất mà đủ. Ưu tiên code có sẵn, stdlib, tính năng native, rồi mới tới dependency đã cài. Không cắt validation, xử lý lỗi, bảo mật, accessibility.
- **Quy trình**: Plan -> Test (Red) -> Implement (Green) -> Review -> Verify. Không hardcode secret; dùng parameterized query; validate dữ liệu từ bên ngoài.
