raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
running = True

while running:
    select = input("""
        ===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
        1. Hiển thị chuỗi dữ liệu gốc
        2. Chuẩn hóa dữ liệu và in báo cáo
        3. Tìm kiếm nhân viên theo mã ID
        4. Thoát chương trình
    Lựa chọn của bạn: """) # Thêm dòng này cho dễ nhìn khi nhập
    
    match select:
        case "1":
            print(raw_data)
        case "2":
            listData = raw_data.split("|")
            for emp in listData:
                empData = emp.split(";")
                empData[0] = empData[0].strip().upper()
                empData[1] = empData[1].strip().title()
                phoneFormat = empData[2].strip().replace("-","")
                if phoneFormat.isdigit():
                    empData[2] = "******" + phoneFormat[6:]
                else:
                    empData[2] = "Invalid Format"
                empData[3] = empData[3].strip().upper()
                print(f"""
                ID: {empData[0]}
                Họ tên: {empData[1]}
                Phòng ban: {empData[3]}
                Số điện thoại: {empData[2]}
                """)
        case "3":
            idIn = input("Nhập id nhân viên bạn muốn tìm: ").upper().strip()
            listData = raw_data.split("|")
            isFound = False
            for emp in listData:
                empData = emp.split(";")
                current_id = empData[0].strip().upper()
                if current_id == idIn:
                    empData[1] = empData[1].strip().title()
                    phoneFormat = empData[2].strip().replace("-","")
                    if phoneFormat.isdigit():
                        empData[2] = "******" + phoneFormat[6:]
                    else:
                        empData[2] = "Invalid Format"
                    empData[3] = empData[3].strip().upper()
                    print(f"""
                [Kết quả tìm thấy]
                ID: {current_id}
                Họ tên: {empData[1]}
                Phòng ban: {empData[3]}
                Số điện thoại: {empData[2]}
                    """)
                    isFound = True
                    break
            if not isFound:
                print("Không tìm thấy nhân viên")
        case "4":
            running = False
            print("Thoát chương trình")
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")