def clock_in(list_emp):
    id = input("Nhập mã nhân viên: ").strip().upper()
    for value in list_emp:
        if value["id"] == id:
            print("Đã tồn tại id")
            return
    name = input("Nhập tên nhân viên: ").strip().title()
    start_a = input("Nhập giờ vào (HH:MM): ")
    list_emp.append(
        {
            "id": id, 
            "name": name, 
            "times": (start_a, None)
        }
    )
    print(f"Thành công: Đã ghi nhận NV04 chấm công vào lúc: {start_a}!")

def Clock_out(list_emp):
    id = input("Nhập mã nhân viên: ").strip().upper()
    time_out = input("Nhập giờ ra (HH:MM): ")
    flag = False
    for value in list_emp:
        if value["id"] == id:
            flag = True
            value["times"] = (f"{value["times"][0]}", f"{time_out}")
    if not flag:
        print("Không có nhân viên này")