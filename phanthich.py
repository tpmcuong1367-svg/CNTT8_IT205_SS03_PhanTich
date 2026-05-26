print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI (TỰ ĐỘNG SỬA SAI) ---")

# Người dùng chỉ cần nhập DUY NHẤT 1 lần, không có vòng lặp gõ lại
so_luong = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

# Xử lý triệt để dữ liệu lỗi mà không bắt nhập lại
if so_luong < 0:
    so_luong = abs(so_luong) # Biến số âm thành số dương (Ví dụ: -5 thành 5)
    print(f"[HỆ THỐNG]: Phát hiện số âm, tự động chuyển đổi thành: {so_luong}")

elif so_luong == 0:
    so_luong = 1 # Quy ước nếu nhập 0 thì tối thiểu là 1 người
    print("[HỆ THỐNG]: Số lượng không thể bằng 0, tự động đặt mức tối thiểu là: 1")

# In kết quả thành công ngay lập tức
print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {so_luong} nhân sự mới!")
print("--- CHƯƠNG TRÌNH KẾT THÚC ---")