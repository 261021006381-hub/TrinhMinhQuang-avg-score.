def nhap_diem() -> list[float]:
    """
    Nhập điểm các môn học.

    Args:
        Không có.

    Returns:
        list: Danh sách điểm.
    """
    ds = []
    n = int(input("Số môn học: "))

    for i in range(n):
        diem = float(input("Nhập điểm: "))
        ds.append(diem)

    return ds


def tinh_trung_binh(ds: list[float]) -> float:
    """
    Tính điểm trung bình.

    Args:
        ds (list): Danh sách điểm.

    Returns:
        float: Điểm trung bình.
    """
    if not ds:
        return 0.0

    return sum(ds) / len(ds)


def main() -> None:
    """
    Chạy chương trình.

    Args:
        Không có.

    Returns:
        None: Không trả về giá trị.
    """
    ds = nhap_diem()
    tb = tinh_trung_binh(ds)
    print("Điểm trung bình:", tb)


if __name__ == "__main__":
    main()
