from datetime import datetime


class BenhNhan:
    def __init__(
        self,
        ma_bn,
        ho_ten,
        nam_sinh,
        ty_le_bao_hiem
    ):
        self.ma_bn = ma_bn
        self.ho_ten = ho_ten
        self.nam_sinh = nam_sinh
        self.ty_le_bao_hiem = ty_le_bao_hiem

    @property
    def ty_le_bao_hiem(self):
        return self.__ty_le_bao_hiem

    @ty_le_bao_hiem.setter
    def ty_le_bao_hiem(self, gia_tri):
        if not isinstance(gia_tri, (int, float)):
            raise TypeError("Tỷ lệ bảo hiểm phải là số.")

        if gia_tri < 0 or gia_tri > 100:
            raise ValueError(
                "Tỷ lệ bảo hiểm phải từ 0 đến 100."
            )

        self.__ty_le_bao_hiem = gia_tri

    def tinh_tuoi(self):
        return datetime.now().year - self.nam_sinh

    def hien_thi(self):
        print(
            f"{self.ma_bn} - {self.ho_ten} - "
            f"{self.tinh_tuoi()} tuổi - "
            f"Bảo hiểm {self.ty_le_bao_hiem}%"
        )

    def to_dict(self):
        return {
            "ma_bn": self.ma_bn,
            "ho_ten": self.ho_ten,
            "nam_sinh": self.nam_sinh,
            "ty_le_bao_hiem": self.ty_le_bao_hiem
        }
        
if __name__ == "__main__":
    bn = BenhNhan(
        "BN01",
        "Nguyễn Văn An",
        1985,
        80
    )

    bn.hien_thi()        