from benh_nhan import BenhNhan
from dich_vu import DichVuYTe


class PhieuKham:
    def __init__(self, ma_phieu, ngay_kham, benh_nhan):
        if not isinstance(benh_nhan, BenhNhan):
            raise TypeError(
                "Bệnh nhân phải là đối tượng BenhNhan."
            )

        self.ma_phieu = ma_phieu
        self.ngay_kham = ngay_kham
        self.benh_nhan = benh_nhan
        self.danh_sach_dich_vu = []

    def them_dich_vu(self, dich_vu):
        if not isinstance(dich_vu, DichVuYTe):
            raise TypeError(
                "Chỉ được thêm đối tượng DichVuYTe."
            )

        self.danh_sach_dich_vu.append(dich_vu)

    def tinh_tong_chi_phi(self):
        return sum(
            dich_vu.tinh_chi_phi()
            for dich_vu in self.danh_sach_dich_vu
        )

    def tinh_chi_phi_duoc_bao_hiem(self):
        return sum(
            dich_vu.tinh_chi_phi_bao_hiem()
            for dich_vu in self.danh_sach_dich_vu
        )

    def tinh_tien_bao_hiem(self):
        ty_le = self.benh_nhan.ty_le_bao_hiem / 100

        return (
            self.tinh_chi_phi_duoc_bao_hiem()
            * ty_le
        )

    def tinh_tien_benh_nhan_tra(self):
        return (
            self.tinh_tong_chi_phi()
            - self.tinh_tien_bao_hiem()
        )

    def hien_thi_hoa_don(self):
        print("\n" + "=" * 70)
        print("HÓA ĐƠN VIỆN PHÍ")
        print("=" * 70)

        print("Mã phiếu:", self.ma_phieu)
        print("Ngày khám:", self.ngay_kham)
        print("Bệnh nhân:", self.benh_nhan.ho_ten)

        print("-" * 70)

        for dich_vu in self.danh_sach_dich_vu:
            dich_vu.hien_thi()

        print("-" * 70)

        print(
            "Tổng chi phí:",
            f"{self.tinh_tong_chi_phi():,.0f} đồng"
        )

        print(
            "Bảo hiểm thanh toán:",
            f"{self.tinh_tien_bao_hiem():,.0f} đồng"
        )

        print(
            "Bệnh nhân thanh toán:",
            f"{self.tinh_tien_benh_nhan_tra():,.0f} đồng"
        )