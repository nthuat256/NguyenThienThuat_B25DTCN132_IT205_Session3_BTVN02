print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

# Vòng lặp xử lý 3 nhân viên
for employee_number in range(1, 4):

    print("--- Đang xử lý nhân viên số", employee_number, "---")

    # Nhập số ngày công
    working_days = int(input("Nhập số ngày công trong tháng: "))
# nguyên nhân lỗi code là do điều kiện if==0 mà không có dòng bỏ qua day dừng code lại dẫn đến code vẫn chạy hết từ đầu dến cuối
#  nếu muốn chuyển qua vòng lặp tiếp theo ta cần sử dụng continue để bỏ qua phần còn lại 
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")

        # Bỏ qua phần còn lại và sang nhân viên tiếp theo
        continue

    # Tính thưởng
    bonus_amount = working_days * 200000

    # Gửi email
    print("→ Đã gửi Email: Chúc mừng nhận được",bonus_amount,"VNĐ tiền thưởng!")

    print("------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")
