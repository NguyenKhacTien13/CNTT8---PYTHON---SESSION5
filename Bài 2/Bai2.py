print("===== HỆ THỐNG BÁO CÁO DOANH THU =====")

doanh_thu = []

for chi_nhanh in range(1, 4):
    ds_thang = []

    print(f"\nNhập doanh thu cho Chi nhánh {chi_nhanh}")

    for thang in range(1, 4):
        tien = int(input(f"Tháng {thang}: "))
        ds_thang.append(tien)

    doanh_thu.append(ds_thang)

print("\n===== KẾT QUẢ BÁO CÁO =====")

for chi_nhanh in range(1, 4):
    for thang in range(1, 4):
        print(
            f"Chi nhánh {chi_nhanh}, tháng {thang}:",
            doanh_thu[chi_nhanh - 1][thang - 1],
            "triệu đồng"
        )