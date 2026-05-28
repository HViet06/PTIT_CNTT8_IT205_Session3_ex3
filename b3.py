# input: employee_id,employee_name,department
# output: trả ra mã nhân viên, họ tên và phòng ban, trường hợp không hợp lệ thì cảnh báo
# giải pháp: dùng vòng lặp for và dùng .strip() để loại bỏ khoảng trắng


for employee_number in range(1, 4):
    print(f"\n----- Nhập thông tin nhân viên số {employee_number} -----")
    # Nhập dữ liệu từ HR
    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")
    employee_id = employee_id.strip()
    employee_name = employee_name.strip()
    department = department.strip()
    if employee_id == "" or employee_name == "":
        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!")
        print("Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
    print("\n========= HỒ SƠ NHÂN SỰ =========")
    print(f"Mã nhân viên:{employee_id}")
    print(f"Họ và tên:{employee_name}")
    print(f"Phòng ban:{department}")
    print("=================================")
print("\nĐã hoàn tất onboarding cho 3 nhân viên")