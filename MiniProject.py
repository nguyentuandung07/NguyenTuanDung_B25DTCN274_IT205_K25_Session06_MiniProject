laptop = 0
phone = 0
tablet = 0

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ KHO =====")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        print("\n--- Báo cáo tồn kho ---")
        print(f"Laptop ({laptop}): " + "*" * laptop)
        print(f"Điện thoại ({phone}): " + "*" * phone)
        print(f"Máy tính bảng ({tablet}): " + "*" * tablet)

    elif choice == "2":
        print("\n--- Nhập kho ---")
        item = input("Chọn mặt hàng để nhập (1-Laptop, 2-Phone, 3-Tablet): ")
        if item not in ["1", "2", "3"]:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")
            continue

        while True:
            try:
                amount = int(input("Nhập số lượng cần thêm: "))
                if amount < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                    continue
                break
            except ValueError:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")

        if item == "1":
            laptop += amount
        elif item == "2":
            phone += amount
        else:
            tablet += amount

        print("Nhập kho thành công.")

    elif choice == "3":
        print("\n--- Xuất kho ---")
        item = input("Chọn mặt hàng để xuất (1-Laptop, 2-Phone, 3-Tablet): ")
        if item not in ["1", "2", "3"]:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")
            continue

        while True:
            try:
                amount = int(input("Nhập số lượng cần xuất: "))
                if amount < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                    continue
                break
            except ValueError:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")

        if item == "1":
            if amount > laptop:
                print("Không đủ hàng")
            else:
                laptop -= amount
                print("Xuất kho thành công.")
        elif item == "2":
            if amount > phone:
                print("Không đủ hàng")
            else:
                phone -= amount
                print("Xuất kho thành công.")
        else:
            if amount > tablet:
                print("Không đủ hàng")
            else:
                tablet -= amount
                print("Xuất kho thành công.")

    elif choice == "4":
        print("\n--- Cảnh báo hàng tồn kho thấp ---")
        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {phone} sản phẩm)")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {tablet} sản phẩm)")
        if laptop >= 10 and phone >= 10 and tablet >= 10:
            print("Tất cả mặt hàng đều còn đủ.")

    elif choice == "5":
        print("Thoát chương trình. Xin chào!")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")
