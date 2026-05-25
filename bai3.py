# Lặp vô hạn:
#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu chọn 1:
#         Hiển thị dữ liệu gốc

#     Nếu chọn 2:
#         Tách nhân viên
#         Chuẩn hóa dữ liệu
#         In bảng báo cáo

#     Nếu chọn 3:
#         Nhập mã nhân viên
#         Chuẩn hóa mã tìm kiếm
#         Tìm trong danh sách
#         Nếu thấy:
#             In thông tin
#         Ngược lại:
#             Không tìm thấy

#     Nếu chọn 4:
#         Thoát chương trình

#     Nếu nhập sai:
#         Báo lỗi

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn: ").strip()
    match choice:
        case "1":
            print("\nDỮ LIỆU GỐC:")
            print(raw_data)
        case "2":
            employees = raw_data.split("|")
            print("\n{:<12} {:<20} {:<20} {:<10}".format(
                "ID", "HỌ TÊN", "SỐ ĐIỆN THOẠI", "PHÒNG BAN"
            ))
            print("-" * 65)
            for employee in employees:
                parts = employee.split(";")
                emp_id = parts[0].strip().upper()
                full_name = parts[1].strip().title()
                phone = parts[2].strip().replace("-", "")
                department = parts[3].strip().upper()
                if phone.isdigit():
                    hidden_phone = "******" + phone[-4:]
                else:
                    hidden_phone = "Invalid Format"
                print("{:<12} {:<20} {:<20} {:<10}".format(
                    emp_id,
                    full_name,
                    hidden_phone,
                    department
                ))
        case "3":
            search_id = input("Nhập mã nhân viên cần tìm: ")
            search_id = search_id.strip().upper()
            employees = raw_data.split("|")
            found = False
            for employee in employees:
                parts = employee.split(";")
                emp_id = parts[0].strip().upper()
                full_name = parts[1].strip().title()
                phone = parts[2].strip().replace("-", "")
                department = parts[3].strip().upper()
                if phone.isdigit():
                    hidden_phone = "******" + phone[-4:]
                else:
                    hidden_phone = "Invalid Format"
                if search_id == emp_id:
                    found = True
                    print("\nTHÔNG TIN NHÂN VIÊN")
                    print(f"ID: {emp_id}")
                    print(f"Họ tên: {full_name}")
                    print(f"SĐT: {hidden_phone}")
                    print(f"Phòng ban: {department}")
                    break
            if not found:
                print("Không tìm thấy nhân viên")
        case "4":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")