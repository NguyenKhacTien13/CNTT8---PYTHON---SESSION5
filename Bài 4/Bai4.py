print("===== HỆ THỐNG IN SƠ ĐỒ CHỖ HỌC =====")
number_of_rooms = int(input("Nhập số lượng phòng học: "))

if number_of_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for room in range(1, number_of_rooms + 1):
        print(f"\n----- Phòng học {room} -----")

        number_of_rows = int(input("Nhập số hàng ghế: "))
        number_of_seats = int(input("Nhập số ghế mỗi hàng: "))

        if number_of_rows <= 0 or number_of_seats <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if number_of_rows > 10 or number_of_seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        print("Sơ đồ chỗ ngồi:")

        for i in range(number_of_rows):
            for j in range(number_of_seats):
                print("*", end="")
            print()