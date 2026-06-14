from tabulate import tabulate

def display_records(list_emp):
    if len(list_emp) == 0:
        print("Danh sách trống")
        return
    print("--- BẢNG CHẤM CÔNG ---")
    list_new = []
    for value in list_emp:
        id = value["id"]
        name = value["name"]
        times = value["times"]
        if times[1] == None:
            times = (f"{value["times"][0]}", "[Đang làm việc]")
        list_new.append(
            {
                "id": id, 
                "name": name, 
                "times": times
            }
        )
    print(tabulate(list_new, headers= "keys", tablefmt= "github"))