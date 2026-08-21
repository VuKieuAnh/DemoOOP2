from abc import ABC, abstractmethod


class DichVuYTe(ABC):
    def __init__(self, ma_dv, ten_dv, don_gia):
        self.ma_dv = ma_dv
        self.ten_dv = ten_dv
        self.don_gia = don_gia

    @property
    def don_gia(self):
        return self.__don_gia

    @don_gia.setter
    def don_gia(self, gia_tri):
        if not isinstance(gia_tri, (int, float)):
            raise TypeError("Đơn giá phải là số.")

        if gia_tri <= 0:
            raise ValueError("Đơn giá phải lớn hơn 0.")

        self.__don_gia = gia_tri

    @abstractmethod
    def tinh_chi_phi(self):
        pass

    @abstractmethod
    def tinh_chi_phi_bao_hiem(self):
        pass

    def hien_thi(self):
        print(
            f"{self.ma_dv:<8}"
            f"{self.ten_dv:<30}"
            f"{self.tinh_chi_phi():>15,.0f}"
        )


class KhamBenh(DichVuYTe):
    def __init__(
        self,
        ma_dv,
        ten_dv,
        don_gia,
        chuyen_khoa,
        cap_cuu=False
    ):
        super().__init__(ma_dv, ten_dv, don_gia)

        self.chuyen_khoa = chuyen_khoa
        self.cap_cuu = cap_cuu

    def tinh_chi_phi(self):
        if self.cap_cuu:
            return self.don_gia * 1.5

        return self.don_gia

    def tinh_chi_phi_bao_hiem(self):
        return self.don_gia


class XetNghiem(DichVuYTe):
    def __init__(
        self,
        ma_dv,
        ten_dv,
        don_gia,
        so_luong,
        lay_mau_tai_nha=False
    ):
        super().__init__(ma_dv, ten_dv, don_gia)

        if not isinstance(so_luong, int) or so_luong <= 0:
            raise ValueError(
                "Số lượng xét nghiệm phải là số nguyên dương."
            )

        self.so_luong = so_luong
        self.lay_mau_tai_nha = lay_mau_tai_nha

    def tinh_chi_phi(self):
        chi_phi = self.don_gia * self.so_luong

        if self.lay_mau_tai_nha:
            chi_phi += 50000

        return chi_phi

    def tinh_chi_phi_bao_hiem(self):
        return self.don_gia * self.so_luong


class DieuTriNoiTru(DichVuYTe):
    def __init__(
        self,
        ma_dv,
        ten_dv,
        don_gia,
        so_ngay,
        loai_phong
    ):
        super().__init__(ma_dv, ten_dv, don_gia)

        if not isinstance(so_ngay, int) or so_ngay <= 0:
            raise ValueError(
                "Số ngày điều trị phải là số nguyên dương."
            )

        if loai_phong not in ["Thường", "VIP"]:
            raise ValueError(
                'Loại phòng phải là "Thường" hoặc "VIP".'
            )

        self.so_ngay = so_ngay
        self.loai_phong = loai_phong

    def tinh_chi_phi(self):
        chi_phi = self.don_gia * self.so_ngay

        if self.loai_phong == "VIP":
            chi_phi *= 1.3

        return chi_phi

    def tinh_chi_phi_bao_hiem(self):
        don_gia_bao_hiem = min(
            self.don_gia,
            500000
        )

        return don_gia_bao_hiem * self.so_ngay

if __name__ == "__main__":
    dv1 = KhamBenh(
        "KB01",
        "Khám tim mạch",
        300000,
        "Tim mạch",
        True
    )

    dv2 = XetNghiem(
        "XN01",
        "Xét nghiệm máu",
        150000,
        2,
        True
    )

    dv3 = DieuTriNoiTru(
        "NT01",
        "Điều trị nội trú",
        800000,
        3,
        "VIP"
    )

    danh_sach = [dv1, dv2, dv3]

    for dich_vu in danh_sach:
        dich_vu.hien_thi()    