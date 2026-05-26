# Danh sach don hang ban dau
order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:

    # Hien thi menu chinh
    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    # Validate menu
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:

        # Chuc nang 1: Hien thi danh sach
        case "1":

            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")

            else:
                print("\nDanh sách đơn hàng hiện tại:")

                for i in range(len(order_list)):
                    print(i + 1, ".", order_list[i])

        # Chuc nang 2: Gan tai xe
        case "2":

            order_code = input("Nhập mã đơn hàng: ").strip().upper()

            # Validate rong
            if order_code == "":
                print("Mã đơn hàng không được bỏ trống!")
                continue

            found = False

            for i in range(len(order_list)):

                parts = order_list[i].split(" - ")

                code = parts[0]
                status = parts[1]

                if code == order_code:

                    found = True

                    if status == "PENDING":
                        order_list[i] = code + " - ASSIGNED"
                        print("Đã gán tài xế thành công!")

                    else:
                        print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")

                    break

            if found == False:
                print("Không tìm thấy mã đơn hàng.")

        # Chuc nang 3: Cap nhat trang thai
        case "3":

            order_code = input("Nhập mã đơn hàng: ").strip().upper()

            # Validate rong
            if order_code == "":
                print("Mã đơn hàng không được bỏ trống!")
                continue

            found = False

            for i in range(len(order_list)):

                parts = order_list[i].split(" - ")

                code = parts[0]
                status = parts[1]

                if code == order_code:

                    found = True

                    if status == "ASSIGNED":
                        order_list[i] = code + " - DELIVERING"
                        print("Đã cập nhật sang DELIVERING")

                    elif status == "DELIVERING":
                        order_list[i] = code + " - COMPLETED"
                        print("Đã cập nhật sang COMPLETED")

                    elif status == "PENDING":
                        print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")

                    elif status == "COMPLETED":
                        print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")

                    elif status == "CANCELLED":
                        print("Đơn hàng đã bị hủy, không thể cập nhật.")

                    break

            if found == False:
                print("Không tìm thấy mã đơn hàng.")

        # Chuc nang 4: Huy don
        case "4":

            order_code = input("Nhập mã đơn hàng: ").strip().upper()

            # Validate rong
            if order_code == "":
                print("Mã đơn hàng không được bỏ trống!")
                continue

            found = False

            for i in range(len(order_list)):

                parts = order_list[i].split(" - ")

                code = parts[0]
                status = parts[1]

                if code == order_code:

                    found = True

                    if status == "PENDING" or status == "ASSIGNED":
                        order_list[i] = code + " - CANCELLED"
                        print("Đã hủy đơn hàng.")

                    elif status == "DELIVERING":
                        print("Đơn hàng đang được giao, không thể hủy.")

                    elif status == "COMPLETED":
                        print("Đơn hàng đã hoàn tất, không thể hủy.")

                    elif status == "CANCELLED":
                        print("Đơn hàng đã được hủy trước đó.")

                    break

            if found == False:
                print("Không tìm thấy mã đơn hàng.")

        # Chuc nang 5: Thoat
        case "5":

            print("Thoát chương trình")
            break

        # Truong hop sai menu
        case _:

            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")