def hien_thi_thong_ke(danh_sach_phieu):
    if not danh_sach_phieu:
        print("Danh sách phiếu khám đang rỗng.")
        return

    phieu_cao_nhat = max(
        danh_sach_phieu,
        key=lambda phieu: phieu.tinh_tong_chi_phi()
    )

    phieu_tra_nhieu_nhat = max(
        danh_sach_phieu,
        key=lambda phieu: phieu.tinh_tien_benh_nhan_tra()
    )

    tong_doanh_thu = sum(
        phieu.tinh_tong_chi_phi()
        for phieu in danh_sach_phieu
    )

    tong_bao_hiem = sum(
        phieu.tinh_tien_bao_hiem()
        for phieu in danh_sach_phieu
    )

    print("\nKẾT QUẢ THỐNG KÊ")

    print(
        "Phiếu có chi phí cao nhất:",
        phieu_cao_nhat.ma_phieu
    )

    print(
        "Bệnh nhân trả nhiều nhất:",
        phieu_tra_nhieu_nhat.benh_nhan.ho_ten
    )

    print(
        "Tổng doanh thu:",
        f"{tong_doanh_thu:,.0f} đồng"
    )

    print(
        "Tổng tiền bảo hiểm:",
        f"{tong_bao_hiem:,.0f} đồng"
    )