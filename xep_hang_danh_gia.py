"""Xếp hạng sản phẩm theo điểm đánh giá trung bình trên Lazada."""


def is_valid_counts(counts):
    """Có sẵn. Hợp lệ khi là list đúng 5 số nguyên không âm (số lượt 1 sao đến 5 sao)."""
    return isinstance(counts, list) and len(counts) == 5 and all(isinstance(c, int) and c >= 0 for c in counts)


def summary(counts):
    """Trả về (tổng số sao, số lượt đánh giá) từ 5 số đếm."""
    tong_sao = counts[0] * 1 + counts[1] * 2 + counts[2] * 3 + counts[3] * 4 + counts[4] * 5
    so_luot = sum(counts)
    return (tong_sao, so_luot)


def dung_truoc(a, b):
    """Trả về True nếu sản phẩm a đứng trước sản phẩm b."""
    ma_a, sao_a, luot_a = a
    ma_b, sao_b, luot_b = b

    # Nhân chéo s1*t2 và s2*t1 để so điểm trung bình không cần chia, tránh sai số thực
    if sao_a * luot_b != sao_b * luot_a:
        return sao_a * luot_b > sao_b * luot_a
    if luot_a != luot_b:
        return luot_a > luot_b
    return ma_a < ma_b


def sap_xep_chen(ds, so_sanh):
    """Sắp xếp chèn theo hàm so_sanh(a, b)."""
    kq = ds[:]
    for i in range(1, len(kq)):
        x = kq[i]
        j = i - 1
        while j >= 0 and so_sanh(x, kq[j]):
            kq[j + 1] = kq[j]
            j -= 1
        kq[j + 1] = x
    return kq


def rank_products(products):
    """Các dòng xếp hạng: sản phẩm có đánh giá, rồi sản phẩm chưa có đánh giá, rồi dòng bỏ qua."""
    co_hang = []
    chua_co = []
    bo_qua = []

    for ma, counts in products:
        if not is_valid_counts(counts):
            bo_qua.append(ma)
        else:
            sao, luot = summary(counts)
            if luot == 0:
                chua_co.append(ma)
            else:
                co_hang.append((ma, sao, luot))

    co_hang = sap_xep_chen(co_hang, dung_truoc)
    chua_co = sap_xep_chen(chua_co, lambda a, b: a < b)

    ket_qua = []
    for i, (ma, sao, luot) in enumerate(co_hang, 1):
        ket_qua.append(f"{i}. {ma} | {sao / luot:.2f} sao | {luot} đánh giá")
    for ma in chua_co:
        ket_qua.append(f"- {ma} | chưa có đánh giá")
    for ma in bo_qua:
        ket_qua.append(f"Bỏ qua {ma}: số đánh giá không hợp lệ")
    return ket_qua


if __name__ == "__main__":
    products = [("SP201", [0, 0, 1, 3, 9]), ("SP202", [0, 0, 0, 1, 1]), ("SP203", [0, 0, 1, 1, 4]),
                ("SP204", [0, 0, 0, 2, 2]), ("SP209", [0, 0, 0, 0, 0]), ("SP205", [0, 0, 0, 1, 2]),
                ("SP210", [1, 2, -1, 0, 3]), ("SP206", [2, 0, 0, 0, 0]), ("SP207", [0, 0, 0, 0, 0])]
    for line in rank_products(products):
        print(line)
