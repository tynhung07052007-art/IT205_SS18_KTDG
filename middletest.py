def main():
    inventory = [
        {"id": "G01", "name": "Gạo tẻ", "quantity": 50},
        {"id": "G02", "name": "Mì tôm", "quantity": 120}
    ]
    while True:
        menu()
        choice = input("Nhập vào lựa chọn của bạn (1-4): ")
        match choice:
            case "1":
                show_inventory(inventory)
            case "2":
                add_item(inventory)
            case "3":
                update_quantity(inventory)
            case "4":
                print("Thoát chương trình. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4!")

def menu():
    print("=" * 50)
    print("   HỆ THỐNG QUẢN LÝ KHO HÀNG TẠP HÓA")
    print("=" * 50)
    print("1. Xem danh sách hàng tồn kho\n" +
          "2. Nhập thêm hàng hóa mới\n" +
          "3. Cập nhật số lượng tồn kho\n" +
          "4. Thoát chương trình")
    print("=" * 50)

def validate_input(prompt: str, input_type: str = "string"):
    while True:
        user_input = input(prompt)
        if not user_input.strip():
            print("Dữ liệu không được để trống, nhập lại!")
            continue

        if input_type == "int":
            try:
                value = int(user_input)
                if value <= 0:
                    print("Số lượng phải là số nguyên lớn hơn 0, nhập lại!")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ, nhập lại!")
                continue

        return user_input.strip()

def show_inventory(inventory_list: list[dict]):
    if not inventory_list:
        print("Kho hàng hiện đang trống!")
        return
    print("\n====== Danh sách hàng tồn kho ======")
    print(f"{'ID':<10} | {'Tên hàng hóa':<25} | {'Số lượng tồn':<15}")
    print("-" * 55)
    for item in inventory_list:
        print(f"{item.get('id').upper():<10} | {item.get('name'):<25} | {item.get('quantity'):<15}")
    print("=" * 55)

def add_item(inventory_list: list[dict]):
    while True:
        id_item = validate_input("Nhập vào ID hàng hóa: ")
        for item in inventory_list:
            if id_item.lower() == item.get("id").lower():
                print("ID hàng hóa đã tồn tại, nhập lại!")
                break
        else:
            name_item = validate_input("Nhập vào tên hàng hóa: ")
            quantity_item = validate_input("Nhập vào số lượng: ", "int")

            new_item = {
                "id": id_item,
                "name": name_item,
                "quantity": quantity_item
            }
            inventory_list.append(new_item)
            print("Thêm hàng hóa vào kho thành công!")
            break

def update_quantity(inventory_list: list[dict]):
    if not inventory_list:
        print("Kho hàng hiện đang trống!")
        return
    id_update = validate_input("Nhập vào ID hàng hóa cần cập nhật: ")
    for item in inventory_list:
        if id_update.lower() == item.get("id").lower():
            print(f"Đã tìm thấy: {item.get('name')} - Số lượng hiện tại: {item.get('quantity')}")
            new_quantity = validate_input("Nhập vào số lượng mới: ", "int")
            item["quantity"] = new_quantity
            print("Cập nhật số lượng thành công!")
            return
    print(f"Không tìm thấy hàng hóa có mã [{id_update}]!")
main()