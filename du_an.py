def nhap_diem() -> dict[str, float]:
    """
    Nhập tên môn học và điểm của sinh viên.

    Args:
        Không có.

    Returns:
        dict: Từ điển môn học và điểm số.
    """
    danh_sach = {}
    so_mon = int(input("Nhập số môn học: "))

    for i in range(so_mon):
        ten = input("Tên môn: ")
        diem = float(input("Điểm: "))
        danh_sach[ten] = diem

    return danh_sach


def tinh_trung_binh(danh_sach: dict[str, float]) -> float:
    """
    Tính điểm trung bình các môn học.

    Args:
        danh_sach (dict): Từ điển chứa điểm.

    Returns:
        float: Điểm trung bình.
    """
    if not danh_sach:
        return 0.0

    return sum(danh_sach.values()) / len(danh_sach)


def xep_loai(diem_tb: float) -> str:
    """
    Xếp loại học lực theo điểm trung bình.

    Args:
        diem_tb (float): Điểm trung bình.

    Returns:
        str: Kết quả xếp loại.
    """
    if diem_tb >= 8.5:
        return "Giỏi"
    elif diem_tb >= 7:
        return "Khá"
    elif diem_tb >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def main() -> None:
    """
    Chạy chương trình tính điểm sinh viên.

    Args:
        Không có.

    Returns:
        None: Không trả về giá trị.
    """
    danh_sach = nhap_diem()
    diem_tb = tinh_trung_binh(danh_sach)

    print("Điểm trung bình:", diem_tb)
    print("Xếp loại:", xep_loai(diem_tb))


if __name__ == "__main__":
    main()
