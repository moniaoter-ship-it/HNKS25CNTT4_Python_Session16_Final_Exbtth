blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total = 0

    for blood in inventory:
        data = blood.rsplit("-", 4)

        print(
            f"Mã: {data[0]} | Người hiến: {data[1]} | "
            f"Nhóm máu: {data[2]} | Thể tích: {data[3]} ml | "
            f"HSD: {data[4]}"
        )

        total += int(data[3])

    print("Tổng thể tích máu:", total, "ml")


def add_blood_bag(inventory):
    bag_id = input("Nhập mã túi máu: ").strip().upper()

    if bag_id == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for blood in inventory:
        if blood.rsplit("-", 4)[0] == bag_id:
            print("Lỗi: Mã túi máu đã tồn tại!")
            return

    donor = input("Nhập tên người hiến: ").strip().title()

    if donor == "":
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích: ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn: ").strip()

    inventory.append(
        "-".join([bag_id, donor, blood_type, volume, expiry])
    )

    print("Thêm túi máu thành công!")


def update_expiry(inventory):
    bag_id = input("Nhập mã túi máu: ").strip().upper()

    for i in range(len(inventory)):
        data = inventory[i].rsplit("-", 4)

        if data[0] == bag_id:
            data[4] = input("Nhập ngày hết hạn mới: ").strip()

            inventory[i] = "-".join(data)

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy túi máu!")


def remove_blood_bag(inventory):
    bag_id = input("Nhập mã túi máu: ").strip().upper()

    for i in range(len(inventory)):
        if inventory[i].rsplit("-", 4)[0] == bag_id:
            inventory.pop(i)

            print("Đã xuất/hủy túi máu!")
            return

    print("Không tìm thấy túi máu!")


while True:
    print("\n1. Xem kho máu")
    print("2. Nhập túi máu")
    print("3. Sửa ngày hết hạn")
    print("4. Xuất/Hủy túi máu")
    print("5. Thoát")

    choice = input("Chọn: ")

    if choice == "1":
        display_inventory(blood_inventory)

    elif choice == "2":
        add_blood_bag(blood_inventory)

    elif choice == "3":
        update_expiry(blood_inventory)

    elif choice == "4":
        remove_blood_bag(blood_inventory)

    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ!")