students = []

def tinh_diem_trung_binh(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)

def xep_loai(dtb):
    if dtb < 5:
        return "Yeu"
    elif dtb < 7:
        return "Trung binh"
    elif dtb < 8:
        return "Kha"
    else:
        return "Gioi"

def tim_sv_theo_ma(ma_sv):
    for sv in students:
        if sv["ma_sv"] == ma_sv:
            return sv
    return None

def nhap_diem(mon_hoc):
    while True:
        try:
            diem = float(input(f"Nhap diem {mon_hoc}: "))
            if 0 <= diem <= 10:
                return diem
            else:
                print("Diem phai tu 0 den 10!")
        except:
            print("Nhap sai! Vui long nhap lai.")

def hien_thi_danh_sach():

    if len(students) == 0:
        print("Danh sach rong!")
        return

    print("\n===== DANH SACH SINH VIEN =====")

    print(f"{'Ma SV':<10}{'Ho Ten':<25}{'Toan':<10}{'Ly':<10}{'Hoa':<10}{'DTB':<10}{'Hoc Luc':<15}")

    for sv in students:
        print(f"{sv['ma_sv']:<10}{sv['ho_ten']:<25}{sv['toan']:<10}{sv['ly']:<10}{sv['hoa']:<10}{sv['dtb']:<10}{sv['xep_loai']:<15}")

def them_sinh_vien():

    while True:
        ma_sv = input("Nhap ma sinh vien: ").strip()

        if ma_sv == "":
            print("Ma sinh vien khong duoc rong!")
            continue

        if tim_sv_theo_ma(ma_sv):
            print("Ma sinh vien da ton tai!")
            continue

        break

    while True:
        ho_ten = input("Nhap ho ten: ").strip()

        if ho_ten == "":
            print("Ho ten khong duoc rong!")
        else:
            break

    toan = nhap_diem("Toan")
    ly = nhap_diem("Ly")
    hoa = nhap_diem("Hoa")

    dtb = tinh_diem_trung_binh(toan, ly, hoa)
    hoc_luc = xep_loai(dtb)

    sv = {
        "ma_sv": ma_sv,
        "ho_ten": ho_ten,
        "toan": toan,
        "ly": ly,
        "hoa": hoa,
        "dtb": dtb,
        "xep_loai": hoc_luc
    }

    students.append(sv)

    print("Them sinh vien thanh cong!")

def cap_nhat_sinh_vien():

    ma_sv = input("Nhap ma sinh vien can cap nhat: ")

    sv = tim_sv_theo_ma(ma_sv)

    if sv is None:
        print("Khong tim thay sinh vien!")
        return

    sv["toan"] = nhap_diem("Toan")
    sv["ly"] = nhap_diem("Ly")
    sv["hoa"] = nhap_diem("Hoa")

    sv["dtb"] = tinh_diem_trung_binh(
        sv["toan"],
        sv["ly"],
        sv["hoa"]
    )

    sv["xep_loai"] = xep_loai(sv["dtb"])

    print("Cap nhat thanh cong!")

def xoa_sinh_vien():

    ma_sv = input("Nhap ma sinh vien can xoa: ")

    sv = tim_sv_theo_ma(ma_sv)

    if sv is None:
        print("Khong tim thay sinh vien!")
        return

    xac_nhan = input("Ban co chac muon xoa? (y/n): ")

    if xac_nhan.lower() == "y":
        students.remove(sv)
        print("Xoa thanh cong!")
    else:
        print("Da huy!")

def tim_kiem_sinh_vien():

    print("1. Tim theo ma")
    print("2. Tim theo ten")

    lua_chon = input("Nhap lua chon: ")

    ket_qua = []

    if lua_chon == "1":

        ma_sv = input("Nhap ma sinh vien: ")

        sv = tim_sv_theo_ma(ma_sv)

        if sv:
            ket_qua.append(sv)

    elif lua_chon == "2":

        ten = input("Nhap ten sinh vien: ").lower()

        for sv in students:
            if ten in sv["ho_ten"].lower():
                ket_qua.append(sv)

    else:
        print("Lua chon khong hop le!")
        return

    if len(ket_qua) == 0:
        print("Khong tim thay sinh vien!")
        return

    print("\n===== KET QUA TIM KIEM =====")

    print(f"{'Ma SV':<10}{'Ho Ten':<25}{'DTB':<10}{'Hoc Luc':<15}")

    for sv in ket_qua:
        print(f"{sv['ma_sv']:<10}{sv['ho_ten']:<25}{sv['dtb']:<10}{sv['xep_loai']:<15}")

def thong_ke_hoc_luc():

    gioi = 0
    kha = 0
    trung_binh = 0
    yeu = 0

    for sv in students:

        if sv["xep_loai"] == "Gioi":
            gioi += 1

        elif sv["xep_loai"] == "Kha":
            kha += 1

        elif sv["xep_loai"] == "Trung binh":
            trung_binh += 1

        else:
            yeu += 1

    print("\n===== THONG KE =====")

    print("Gioi:", gioi)
    print("Kha:", kha)
    print("Trung binh:", trung_binh)
    print("Yeu:", yeu)

def menu():

    while True:

        print("\n========== QUAN LY SINH VIEN ==========")

        print("1. Hien thi danh sach")
        print("2. Them sinh vien")
        print("3. Cap nhat sinh vien")
        print("4. Xoa sinh vien")
        print("5. Tim kiem sinh vien")
        print("6. Thong ke hoc luc")
        print("7. Thoat")

        lua_chon = input("Nhap lua chon: ")

        if lua_chon == "1":
            hien_thi_danh_sach()

        elif lua_chon == "2":
            them_sinh_vien()

        elif lua_chon == "3":
            cap_nhat_sinh_vien()

        elif lua_chon == "4":
            xoa_sinh_vien()

        elif lua_chon == "5":
            tim_kiem_sinh_vien()

        elif lua_chon == "6":
            thong_ke_hoc_luc()

        elif lua_chon == "7":
            print("Thoat chuong trinh!")
            break

        else:
            print("Lua chon khong hop le!")

menu()