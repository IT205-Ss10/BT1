
# Dữ liệu input mẫu để chạy thử:
# Mã sản phẩm: SP01
# Lựa chọn menu: 2

products = {
    "SP01": {"name": "Áo thun", "price": 120000, "quantity": 10},
    "SP02": {"name": "Quần jean", "price": 250000, "quantity": 5},
    "SP03": {"name": "Giày thể thao", "price": 500000, "quantity": 3}
}

print("1. Xem sản phẩm")
print("2. Cập nhật giá sản phẩm")
print("3. Cập nhật số lượng sản phẩm")
print("4. Xóa sản phẩm")
print("5. Thoát")

choice = int(input("Chọn chức năng (1-5): "))

if choice < 1 or choice > 5:
    print("Lựa chọn không hợp lệ.")
else:
    if choice == 1:
        print(products)
    elif choice == 2:
        code = input("Nhập mã sản phẩm: ")
        if code in products:
            new_price = float(input("Nhập giá mới: "))
            products[code]["price"] = new_price
            print("Cập nhật giá thành công.")
            print(products)
        else:
            print("Mã sản phẩm không tồn tại.")
    elif choice == 3:
        code = input("Nhập mã sản phẩm: ")
        if code in products:
            new_quantity = int(input("Nhập số lượng mới: "))
            products[code]["quantity"] = new_quantity
            print("Cập nhật số lượng thành công.")
            print(products)
        else:
            print("Mã sản phẩm không tồn tại.")
    elif choice == 4:
        code = input("Nhập mã sản phẩm cần xóa: ")
        if code in products:
            del products[code]
            print("Đã xóa sản phẩm.")
            print(products)
        else:
            print("Mã sản phẩm không tồn tại.")
    elif choice == 5:
        print("Thoát chương trình.")
