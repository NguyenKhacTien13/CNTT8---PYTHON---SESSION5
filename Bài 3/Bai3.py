print("===== HỆ THỐNG THỐNG KÊ HỌC VIÊN =====")

for chi_nhanh in range(1, 4):
    total_students = 0

    print(f"\nChi nhánh {chi_nhanh}")

    for lop in range(1, 4):
        students = int(input(f"Nhập số học viên lớp {lop}: "))
        total_students += students

    print(f"Tổng học viên Chi nhánh {chi_nhanh}: {total_students}")