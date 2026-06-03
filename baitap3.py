product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            i = 1
            for product in product_list:
                print(
                    str(i) + ". Mã SP: " + product["product_id"] +
                    " | Tên: " + product["product_name"] +
                    " | Giá: " + str(product["price"]) +
                    " | Số lượng: " + str(product["quantity"])
                )
                i += 1

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()

        duplicate = False
        for product in product_list:
            if product["product_id"] == product_id:
                duplicate = True

        if duplicate:
            print("Mã sản phẩm bị trùng")
        else:
            product_name = input("Nhập tên sản phẩm: ")

            try:
                price = int(input("Nhập giá sản phẩm: "))
                quantity = int(input("Nhập số lượng sản phẩm: "))

                if price <= 0 or quantity <= 0:
                    print("Giá/Số lượng không hợp lệ")
                else:
                    product_list.append({
                        "product_id": product_id,
                        "product_name": product_name,
                        "price": price,
                        "quantity": quantity
                    })
                    print("Thêm sản phẩm thành công")
            except:
                print("Giá/Số lượng không hợp lệ")

    elif choice == "3":
        update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == update_id:
                found = True

                product_name = input("Nhập tên mới: ")

                try:
                    price = int(input("Nhập giá mới: "))
                    quantity = int(input("Nhập số lượng mới: "))

                    if price <= 0 or quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                    else:
                        product["product_name"] = product_name
                        product["price"] = price
                        product["quantity"] = quantity
                        print("Cập nhật thành công")
                except:
                    print("Giá/Số lượng không hợp lệ")

        if found == False:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == "4":
        delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == delete_id:
                product_list.remove(product)
                found = True
                print("Xóa sản phẩm thành công")
                break

        if found == False:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")