from benh_nhan import BenhNhan
from dich_vu import KhamBenh, XetNghiem, DieuTriNoiTru
from phieu_kham import PhieuKham


def nhap_benh_nhan():
    print("\nNHẬP THÔNG TIN BỆNH NHÂN")

    ma_bn = input("Mã bệnh nhân: ")
    ho_ten = input("Họ tên: ")
    nam_sinh = int(input("Năm sinh: "))
    ty_le_bao_hiem = float(
        input("Tỷ lệ bảo hiểm: ")
    )

    return BenhNhan(
        ma_bn,
        ho_ten,
        nam_sinh,
        ty_le_bao_hiem
    )


def nhap_dich_vu():
    print("\nCHỌN LOẠI DỊCH VỤ")
    print("1. Khám bệnh")
    print("2. Xét nghiệm")
    print("3. Điều trị nội trú")

    loai = input("Chọn loại dịch vụ: ")

    ma_dv = input("Mã dịch vụ: ")
    ten_dv = input("Tên dịch vụ: ")
    don_gia = float(input("Đơn giá: "))

    if loai == "1":
        chuyen_khoa = input("Chuyên khoa: ")

        cap_cuu = input(
            "Có phải cấp cứu không? (C/K): "
        ).upper() == "C"

        return KhamBenh(
            ma_dv,
            ten_dv,
            don_gia,
            chuyen_khoa,
            cap_cuu
        )

    elif loai == "2":
        so_luong = int(
            input("Số lượng xét nghiệm: ")
        )

        lay_mau_tai_nha = input(
            "Có lấy mẫu tại nhà không? (C/K): "
        ).upper() == "C"

        return XetNghiem(
            ma_dv,
            ten_dv,
            don_gia,
            so_luong,
            lay_mau_tai_nha
        )

    elif loai == "3":
        so_ngay = int(
            input("Số ngày điều trị: ")
        )

        loai_phong = input(
            'Loại phòng ("Thường" hoặc "VIP"): '
        )

        return DieuTriNoiTru(
            ma_dv,
            ten_dv,
            don_gia,
            so_ngay,
            loai_phong
        )

    else:
        print("Loại dịch vụ không hợp lệ.")
        return None


def them_phieu_kham(danh_sach_phieu):
    print("\nTHÊM PHIẾU KHÁM")

    ma_phieu = input("Mã phiếu: ")
    ngay_kham = input("Ngày khám: ")

    benh_nhan = nhap_benh_nhan()

    phieu = PhieuKham(
        ma_phieu,
        ngay_kham,
        benh_nhan
    )

    so_dich_vu = int(
        input("Nhập số dịch vụ đã sử dụng: ")
    )

    for i in range(so_dich_vu):
        print(f"\nNhập dịch vụ thứ {i + 1}")

        dich_vu = nhap_dich_vu()

        if dich_vu is not None:
            phieu.them_dich_vu(dich_vu)

    danh_sach_phieu.append(phieu)

    print("Đã thêm phiếu khám thành công.")


def hien_thi_danh_sach(danh_sach_phieu):
    if len(danh_sach_phieu) == 0:
        print("\nDanh sách phiếu khám đang rỗng.")
        return

    for phieu in danh_sach_phieu:
        phieu.hien_thi_hoa_don()


def main():
    danh_sach_phieu = []

    while True:
        print("\n" + "=" * 40)
        print("QUẢN LÝ VIỆN PHÍ")
        print("=" * 40)
        print("1. Thêm phiếu khám")
        print("2. Hiển thị các phiếu khám")
        print("0. Thoát")

        lua_chon = input("Chọn chức năng: ")

        try:
            if lua_chon == "1":
                them_phieu_kham(
                    danh_sach_phieu
                )

            elif lua_chon == "2":
                hien_thi_danh_sach(
                    danh_sach_phieu
                )

            elif lua_chon == "0":
                print("Đã kết thúc chương trình.")
                break

            else:
                print("Lựa chọn không hợp lệ.")

        except (ValueError, TypeError) as loi:
            print("Dữ liệu không hợp lệ:", loi)


if __name__ == "__main__":
    main()