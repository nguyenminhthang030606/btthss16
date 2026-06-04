blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def normalize_code(code):
    return code.strip().upper()

def normalize_name(name):
    return " ".join(word.capitalize() for word in name.strip().split())

def normalize_blood(blood):
    return blood.strip().upper()

def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<8}|{'Người Hiến':<20}|{'Nhóm Máu':<8}|{'Thể Tích':<10}|{'Hết Hạn':<12}")
    print("-" * 80)

    total = 0

    for item in inventory:
        data = item.split("-")

        ma = data[0]
        name = data[1]
        blood = data[2]
        volume = int(data[3])
        date = data[4]

        total += volume

        print(f"{ma:<8}|{name:<20}|{blood:<8}|{str(volume)+' ml':<10}|{date:<12}")

    print("-" * 80)
    print(f"Tổng thể tích máu trong kho: {total} ml")

def add_blood_bag(inventory):
    code = normalize_code(input("Nhập mã túi máu: "))
    if code == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for item in inventory:
        if item.split("-")[0].upper() == code:
            print(f"Lỗi: Mã túi máu {code} đã tồn tại!")
            return

    name = input("Nhập tên người hiến: ").strip()
    if name == "":
        print("Lỗi: Tên người hiến không được để trống!")
        return
    name = normalize_name(name)

    blood = normalize_blood(input("Nhập nhóm máu: "))
    if blood == "":
        print("Lỗi: Nhóm máu không được để trống!")
        return

    volume = input("Nhập thể tích (ml): ")
    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    inventory.append(f"{code}-{name}-{blood}-{volume}-{date}")
    print(f"Thành công: Đã nhập túi máu {code} vào kho!")

def update_expiry(inventory):
    code = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if code == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for i in range(len(inventory)):
        data = inventory[i].split("-")

        if data[0].upper() == code:
            new_date = input("Nhập ngày hết hạn mới: ").strip()
            data[4] = new_date
            inventory[i] = "-".join(data)
            print(f"Thành công: Đã cập nhật ngày hết hạn cho {code}!")
            return

    print(f"Lỗi: Không tìm thấy túi máu {code} trong kho!")

def remove_blood_bag(inventory):
    code = input("Nhập mã túi máu cần xóa: ").strip().upper()
    if code == "":
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for i in range(len(inventory)):
        if inventory[i].split("-")[0].upper() == code:
            inventory.pop(i)
            print(f"Thành công: Đã xuất túi máu {code} khỏi kho!")
            return

    print(f"Lỗi: Không tìm thấy túi máu {code} trong kho!")

def main():
    while True:
        choice = input("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
========================================
Chọn chức năng (1-5): """)

        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()