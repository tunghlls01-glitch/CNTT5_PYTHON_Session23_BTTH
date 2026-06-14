from hrm_package.ui_display import display_records
from hrm_package.attendance_logic import clock_in, Clock_out
from hrm_package.time_calc import evaluate_flex_time
attendance_book = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)}, # Đang làm việc, chưa chấm công ra
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
]

def main():
    while True:
        try:
            choice = int(input("""
            === HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===
            1. Xem bảng chấm công ngày
            2. Chấm công Vào (Clock-in)
            3. Chấm công Ra (Clock-out)
            4. Đánh giá vi phạm
            5. Thoát chương trình 
            ================================================= 
            Chọn chức năng (1-5):
            """))
        except ValueError:
            print("Nhập sai định dạng")
        match choice:
            case 1:
                display_records(attendance_book)
            case 2:
                clock_in(attendance_book)
            case 3:
                Clock_out(attendance_book)
            case 4:
                evaluate_flex_time(attendance_book)
            case 5:
                print("Tạm biệt")
                break
            case _:
                print("Không có chức năng hợp lệ")
main()