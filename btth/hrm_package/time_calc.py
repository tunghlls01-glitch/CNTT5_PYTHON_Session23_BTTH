from datetime import datetime
def evaluate_flex_time(list_emp):
    for value in list_emp:
        start_time = datetime.strptime(value["times"][0], "%H:%M")
        if value["times"][1] is None:
            print(f"{value['id']} - Chưa chấm công ra.")
            continue
        end_time = datetime.strptime(value["times"][1], "%H:%M")
        total_time = end_time - start_time
        working_hours = total_time.total_seconds() / 3600
        if start_time > datetime.strptime("10:00", "%H:%M"):
            print(f"{value["id"]} - Vi phạm: Đến muộn quá 90 phút")
        else:
            if working_hours < 9:
                print(f"{value["id"]} - Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ")
            else:
                print(f"{value["id"]} - Hợp lệ: Hoàn thành ca làm việc")