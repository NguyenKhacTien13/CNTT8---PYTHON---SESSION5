print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")

so_nhan_vien = int(input("Nhập số lượng nhân viên: "))

for i in range(1, so_nhan_vien + 1):
    print(f"\n----- Nhân viên {i} -----")

    ten = input("Nhập tên nhân viên: ")
    so_ngay_lam = int(input("Nhập số ngày làm việc: "))

    if so_ngay_lam < 0 or so_ngay_lam > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if so_ngay_lam == 0:
        print("Nhân viên nghỉ toàn bộ tháng")

    print("Biểu đồ ngày làm việc:")

    for j in range(so_ngay_lam):
        for k in range(1):
            print("*", end="")
    print()

    if so_ngay_lam >= 18:
        print("Xếp loại: Làm việc chăm chỉ")
    elif so_ngay_lam < 10:
        print("Xếp loại: Làm việc ít")
    else:
        print("Xếp loại: Làm việc bình thường")