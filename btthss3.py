while True:
    # Nhập số lượng nhân viên
    so_nhan_vien = int(input("Nhập số lượng nhân viên: "))

    # Vòng lặp nhập thông tin nhân viên
    for i in range(1, so_nhan_vien + 1):
        print(f"\nNhập thông tin nhân viên thứ {i}")

        ten = input("Nhập tên nhân viên: ")
        so_ngay_lam = int(input("Nhập số ngày đi làm: "))

        # Hiển thị thông tin vừa nhập
        print("\n--- Thông tin nhân viên ---")
        print("Tên nhân viên:", ten)
        print("Số ngày đi làm:", so_ngay_lam)

        # Đánh giá chuyên cần
        if so_ngay_lam < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")

    # Hỏi tiếp tục hay kết thúc
    tiep_tuc = input("\nBạn có muốn tiếp tục không? (y/n): ")

    # Kết thúc chương trình
    if tiep_tuc == "n":
        print("Chương trình kết thúc!")
        break