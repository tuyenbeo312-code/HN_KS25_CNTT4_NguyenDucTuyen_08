car_list = [
    {
        "id": "XE001",
        "plate_name_owner": "29C-12345 (Tài A)",
        "dinh_muc": 12,
        "total_km": 500,
        "liter": 65,
        "chi_so_chenh_lech": 5.0,
        "status": "Tiêu hao cao",
    }
]


def display_car(cars):
    print("============ Danh sách phương tiện ============")
    print("=" * 120)
    print(
        f"{"Mã Xe"} | {"Biển Số (Tài xế)":<20} | {"Định mức":<10} | {"Số km chạy":<15} | {"Nhiên liệu tiêu thụ":20} | {"Chênh lệch":<10} | {"Trạng thái hiệu suất"}"
    )
    for car in cars:
        print(
            "{id} | {plate_name_owner:<20} | {dinh_muc:<10} | {total_km:<15} | {liter:<20} | {chi_so_chenh_lech:<10} | {status}".format_map(
                car
            )
        )
    print("=" * 120)


def check_status(chi_so_chenh_lech):
    if chi_so_chenh_lech < 0:
        return "Tiết kiệm"
    elif 0 <= chi_so_chenh_lech < 2:
        return "Tiêu chuẩn"
    elif 2 <= chi_so_chenh_lech < 8:
        return "Tiêu hao cao"
    else:
        return "Quá tải / Thất thoát"


def add_car(cars):
    print("======== Thêm xe mới ========")
    while True:
        new_id = input("Nhập mã xe muốn thêm: ").strip().upper()
        if new_id == "":
            print("Mã xe muốn thêm không được để trống!")
            continue
        found = False
        for car in cars:
            if car["id"] == new_id:
                print("Mã xe này đã tồn tại!")
                found = True
                break
        if not found:
            break
    while True:
        new_plate_name_owner = input("Nhập vào Tên biển số(Tài xế): ").strip()
        if new_plate_name_owner == "":
            print("Tên biển số(Tài xế) Không được để trống")
            continue
        else:
            break
    while True:
        try:
            dinh_muc = float(input("Nhập vào định mức lý thuyết của xe(lít/100km): "))
            if dinh_muc <= 0:
                print("Định mức phải lớn hơn 0")
                continue
        except:
            print("Định mức vừa nhập không hợp lệ!")
        else:
            break
    while True:
        try:
            kilometer = float(input("Nhập vào số km ban đầu: "))
            if kilometer <= 0:
                print("Số km phải lớn hơn 0")
                continue
        except:
            print("Số km vừa nhập không hợp lệ!")
        else:
            break
    while True:
        try:
            liter = float(input("Nhập vào số nhiên liệu tiêu thụ: "))
            if liter <= 0:
                print("Số nhiên liệu tiêu thụ phải lớn hơn 0")
                continue
        except:
            print("Số nhiên liệu tiêu thụ vừa nhập không hợp lệ!")
        else:
            break

    luong_tieu_thu_ly_thuyet = (kilometer * dinh_muc) / 100
    chi_so_chenh_lech_tieu_hao = float(liter - luong_tieu_thu_ly_thuyet)
    status = check_status(chi_so_chenh_lech_tieu_hao)

    new_car = {
        "id": new_id,
        "plate_name_owner": new_plate_name_owner,
        "dinh_muc": dinh_muc,
        "total_km": kilometer,
        "liter": liter,
        "chi_so_chenh_lech": chi_so_chenh_lech_tieu_hao,
        "status": status,
    }

    cars.append(new_car)
    print(f"Thêm xe vào đội thành công")


def update_car(cars):
    print("======== Cập nhật ========")
    while True:
        update_car_id = input("Nhập mã xe muốn cập nhật: ").strip().upper()
        if update_car_id == "":
            print("Mã xe muốn cập nhật không được để trống!")
            continue
        found = False
        for car in cars:
            if car["id"] == update_car_id:
                print(
                    "{id} | {plate_name_owner:<20} | {dinh_muc:<10} | {total_km:<15} | {liter:<20} | {chi_so_chenh_lech:<10} | {status}".format_map(
                        car
                    )
                )
                found = True
                break
        if not found:
            print(f"Không tìm thấy xe có mã {update_car_id}")
            continue
        while True:
            try:
                dinh_muc = float(
                    input("Nhập vào định mức lý thuyết của xe(lít/100km): ")
                )
                if dinh_muc <= 0:
                    print("Định mức phải lớn hơn 0")
                    continue
            except:
                print("Định mức vừa nhập không hợp lệ!")
            else:
                break
        while True:
            try:
                kilometer = float(input("Nhập vào số km ban đầu: "))
                if kilometer <= 0:
                    print("Số km phải lớn hơn 0")
                    continue
            except:
                print("Số km vừa nhập không hợp lệ!")
            else:
                break
        while True:
            try:
                liter = float(input("Nhập vào số nhiên liệu tiêu thụ: "))
                if liter <= 0:
                    print("Số nhiên liệu tiêu thụ phải lớn hơn 0")
                    continue
            except:
                print("Số nhiên liệu tiêu thụ vừa nhập không hợp lệ!")
            else:
                break
        luong_tieu_thu_ly_thuyet = (kilometer * dinh_muc) / 100
        chi_so_chenh_lech_tieu_hao = float(liter - luong_tieu_thu_ly_thuyet)
        status = check_status(chi_so_chenh_lech_tieu_hao)

        car["dinh_muc"] = dinh_muc
        car["total_km"] = kilometer
        car["liter"] = liter
        car["chi_so_chenh_lech"] = chi_so_chenh_lech_tieu_hao
        car["status"] = status
        print("Cập nhật thành công!")
        break


def delete_car(cars):
    print("======== Xóa ========")
    while True:
        delete_car_id = input("Nhập mã xe muốn xóa: ").strip().upper()
        if delete_car_id == "":
            print("Mã xe muốn xóa không được để trống!")
            continue
        found = False
        for car in cars:
            if car["id"] == delete_car_id:
                print(
                    "{id} | {plate_name_owner:<20} | {dinh_muc:<10} | {total_km:<15} | {liter:<20} | {chi_so_chenh_lech:<10} | {status}".format_map(
                        car
                    )
                )
                found = True
                break
        if not found:
            print(f"Không tìm thấy xe có mã {delete_car_id}")
            continue
        while True:
            confirm = (
                input(
                    f"Bạn có chắc muốn xóa phương tiện này khỏi đội xe không? (Y/N): "
                )
                .strip()
                .upper()
            )
            if confirm == "":
                print("Lựa chọn không được để trống!")
                continue
            elif confirm == "Y":
                cars.remove(car)
                print(f"Đa xóa xe {delete_car_id} thành công")
                return
            elif confirm == "N":
                print("Hủy thao tác")
                return
            else:
                print("lựa chọn không hợp lệ")
                break


def search_car(cars):
    print("======== Tìm kiếm ========")
    while True:
        key_word = input("Nhập từ khóa để tìm kiếm: ").strip().upper()
        if key_word == "":
            print("Từ khóa không được để trống!")
            continue
        found = False
        for car in cars:
            if car["id"] == key_word or key_word in car["plate_name_owner"].upper():
                print(
                    "{id} | {plate_name_owner:<20} | {dinh_muc:<10} | {total_km:<15} | {liter:<20} | {chi_so_chenh_lech:<10} | {status}".format_map(
                        car
                    )
                )
                found = True
                break
        if not found:
            print(f"Không tìm thấy xe có {key_word}")
            continue
        else:
            break


def thong_ke(cars):
    count_tiet_kiem = 0
    count_tieu_chuan = 0
    count_tieu_hao_cao = 0
    count_qua_tai = 0
    for car in cars:
        if car["status"] == "Tiết kiệm":
            count_tiet_kiem += 1
        elif car["status"] == "Tiêu chuẩn":
            count_tieu_chuan += 1
        elif car["status"] == "Tiêu hao cao":
            count_tieu_hao_cao += 1
        else:
            count_qua_tai += 1

    print(f"Số xe trạng thái tiết kiệm là: {count_tiet_kiem}")
    print(f"Số xe trạng thái tiêu chuẩn là: {count_tieu_chuan}")
    print(f"Số xe trạng thái tiêu hao cao là : {count_tieu_hao_cao}")
    print(f"Số xe trạng thái quá tải / thất thoát là: {count_qua_tai}")


while True:
    print("""
=========== Quản Lý Danh Sách Phương Tiện ===========
    1. Hiển thị danh sách đội xe
    2. Bổ sung xe mới vào đội
    3. Cập nhật nhật ký hành trình
    4. Xóa xe khỏi đội quản lý
    5. Tìm kiếm phương tiện
    6. Thống kê hiệu suất hạm đội
    7. Phân loại hiệu suất tự động
    8. Thoát chương trình
=====================================================
""")
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            display_car(car_list)
        case "2":
            add_car(car_list)
        case "3":
            update_car(car_list)
        case "4":
            delete_car(car_list)
        case "5":
            search_car(car_list)
        case "6":
            thong_ke(car_list)
        case "8":
            print("Thoát chương trình")
        case _:
            print("Lựa chọn không hợp lệ!")
