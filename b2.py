print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1,4) : 
    try:
        print("--- Đang Xử lý nhân viên số",employee_number,"---")
        working_days = int(input("Nhập số ngày công trong tháng: "))
        if working_days == 0 :
            raise ValueError("Cảnh báo: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.\n")
        bonus_amount = working_days * 200000
        print("-> Đã gửi Email: Chức mừng nhận được", bonus_amount, "VND tiền thưởng!")
        print("-------------------------------------------\n")
    except ValueError as e:
        print(f"{e}")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")