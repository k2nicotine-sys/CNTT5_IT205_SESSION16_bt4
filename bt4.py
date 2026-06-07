CURRENT_YEAR = 2026

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def find_patient_index(records, patient_id):
    """
    Tìm vị trí bệnh nhân theo mã.
    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    patient_id = patient_id.strip().upper()

    for index in range(len(records)):
        info = records[index].split("-")

        if info[0] == patient_id:
            return index

    return -1


def display_records(records):
    """
    Hiển thị danh sách hồ sơ bệnh nhân.
    """
    print("\n---------------- DANH SÁCH BỆNH NHÂN ----------------")

    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    for index in range(len(records)):
        info = records[index].split("-")

        print(
            f"{index + 1}. [{info[0]}] "
            f"{info[1]:<20} | "
            f"Năm sinh: {info[2]} | "
            f"Chẩn đoán: {info[3]}"
        )

    print("----------------------------------------------------")


def add_patient(records):
    """
    Thêm mới hồ sơ bệnh nhân.
    """
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    patient_name = " ".join(
        input("Nhập tên bệnh nhân: ")
        .replace("-", " ")
        .split()
    ).title()

    if patient_name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    try:
        birth_year = int(input("Nhập năm sinh: "))

        if birth_year < 1900 or birth_year > CURRENT_YEAR:
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            return

    except ValueError:
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return

    diagnosis = input("Nhập chẩn đoán: ").strip()

    if diagnosis == "":
        print("Chẩn đoán không được để trống!")
        return

    diagnosis = diagnosis.replace("-", " ").capitalize()

    new_record = (
        f"{patient_id}-{patient_name}-"
        f"{birth_year}-{diagnosis}"
    )

    records.append(new_record)

    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu đã lưu:")
    print(new_record)


def update_diagnosis(records):
    """
    Cập nhật chẩn đoán theo mã bệnh nhân.
    """
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    ).strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    info = records[index].split("-")

    print(f"Tìm thấy bệnh nhân: {info[1]}")
    print(f"Chẩn đoán hiện tại: {info[3]}")

    new_diagnosis = input(
        "Nhập chẩn đoán mới: "
    ).strip()

    if new_diagnosis == "":
        print("Chẩn đoán không được để trống!")
        return

    info[3] = new_diagnosis.replace("-", " ").capitalize()

    records[index] = "-".join(info)

    print("\nCập nhật chẩn đoán thành công!")


def generate_age_report(records):
    """
    Thống kê bệnh nhân theo nhóm tuổi.
    """
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")

    child_count = 0
    adult_count = 0
    elder_count = 0

    for record in records:
        info = record.split("-")

        age = CURRENT_YEAR - int(info[2])

        if age < 16:
            child_count += 1

        elif age <= 60:
            adult_count += 1

        else:
            elder_count += 1

    print(f"Trẻ em: {child_count} bệnh nhân")
    print(f"Trưởng thành: {adult_count} bệnh nhân")
    print(f"Người cao tuổi: {elder_count} bệnh nhân")
    print("--------------------------------------")


def display_menu():
    """
    Hiển thị menu chính.
    """
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")
    print("====================================================")


while True:
    display_menu()

    choice = input("Chọn chức năng (1-5): ").strip()

    match choice:
        case "1":
            display_records(patient_records)

        case "2":
            add_patient(patient_records)

        case "3":
            update_diagnosis(patient_records)

        case "4":
            generate_age_report(patient_records)

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng chọn từ 1 đến 5!"
            )