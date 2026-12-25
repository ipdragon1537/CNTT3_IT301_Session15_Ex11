# Phân tích và thiết kế: xếp hạng theo đánh giá

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `summary` | `counts`: `list` gồm 5 số nguyên không âm | `(tổng_sao, số_lượt)` | `[0,0,0,0,0]` → `(0, 0)` |
| `rank_products` | `products`: `list` các bộ `(mã, counts)` | `list[str]` gồm 3 nhóm: có hạng → chưa có đánh giá → bỏ qua | `[]` → `[]`; `[0,0,0,0,0]` vào nhóm chưa có đánh giá (tăng dần theo mã); dữ liệu sai vào nhóm bỏ qua (giữ thứ tự); 1.500 sản phẩm chạy < 3s |

## 2. So hai điểm trung bình không dùng phép chia

Với hai sản phẩm có $t_1 > 0$ và $t_2 > 0$, nhân cả hai vế của $\frac{s_1}{t_1} > \frac{s_2}{t_2}$ với $t_1 \cdot t_2 > 0$ (không đổi chiều bất đẳng thức):

$$\frac{s_1}{t_1} > \frac{s_2}{t_2} \iff s_1 \cdot t_2 > s_2 \cdot t_1$$

Cách này chỉ dùng phép nhân số nguyên nên chính xác tuyệt đối, không bị sai số dấu phẩy động và không chia cho 0.

Thứ tự ưu tiên khi so `a` đứng trước `b`:
1. $s_1 \cdot t_2 > s_2 \cdot t_1$ (điểm trung bình cao hơn).
2. Nếu bằng nhau: $t_1 > t_2$ (nhiều lượt đánh giá hơn).
3. Nếu vẫn bằng: $\text{mã}_1 < \text{mã}_2$ (mã nhỏ hơn).

## 3. Giải thuật từng bước và lưu đồ

- **B1:** Tạo 3 list rỗng: `co_hang`, `chua_co`, `bo_qua`.
- **B2:** Duyệt từng `(ma, counts)` trong `products`:
  - Nếu `not is_valid_counts(counts)` → thêm `ma` vào `bo_qua`.
  - Ngược lại, tính `(sao, luot) = summary(counts)`. Nếu `luot == 0` → thêm `ma` vào `chua_co`; ngược lại thêm `(ma, sao, luot)` vào `co_hang`.
- **B3:** Dùng sắp xếp chèn xếp `co_hang` theo quy tắc ở mục 2, và xếp `chua_co` theo mã tăng dần (`bo_qua` giữ nguyên thứ tự).
- **B4:** Ghép các dòng theo đúng định dạng và trả về.

```mermaid
flowchart TD
    A["Đọc (ma, counts)"] --> B{"Hợp lệ?"}
    B -- "Không" --> C["Thêm vào bo_qua"]
    B -- "Có" --> D["(sao, luot) = summary(counts)"]
    D --> E{"luot == 0?"}
    E -- "Có" --> F["Thêm vào chua_co"]
    E -- "Không" --> G["Thêm vào co_hang"]
    C & F & G --> H["Sắp xếp chèn co_hang và chua_co"]
    H --> I["Xuất chuỗi kết quả 3 nhóm"]
```

## 4. Chọn thuật toán sắp xếp

Chọn **Sắp xếp chèn (Insertion Sort)** vì:
- Cài đặt ngắn gọn, dễ hiểu, đúng trọng tâm bài sắp xếp cơ bản.
- Với 1.500 phần tử ngẫu nhiên (Bẫy 5), chạy thực tế dưới 1 giây (đạt yêu cầu < 3 giây).

## 5. Chạy tay kịch bản

| Mã | Tổng sao | Số lượt | Nhóm |
|---|---|---|---|
| SP201 | 60 | 13 | Có hạng (4.62) |
| SP202 | 9 | 2 | Có hạng (4.50) |
| SP203 | 27 | 6 | Có hạng (4.50) |
| SP204 | 18 | 4 | Có hạng (4.50) |
| SP209 | 0 | 0 | Chưa có đánh giá |
| SP205 | 14 | 3 | Có hạng (4.67) |
| SP210 | - | - | Bỏ qua (`-1 < 0`) |
| SP206 | 2 | 2 | Có hạng (1.00) |
| SP207 | 0 | 0 | Chưa có đánh giá |

Quá trình sắp xếp chèn trên `co_hang` (`[SP201, SP202, SP203, SP204, SP205, SP206]`):
- Bước 1 (`SP202`): `[SP201, SP202]`
- Bước 2 (`SP203`): `[SP201, SP203, SP202]` (203 cùng 4.50 nhưng 6 lượt > 2 lượt)
- Bước 3 (`SP204`): `[SP201, SP203, SP204, SP202]` (4 lượt nằm giữa 6 và 2)
- Bước 4 (`SP205`): `[SP205, SP201, SP203, SP204, SP202]` ($14 \cdot 13 = 182 > 60 \cdot 3 = 180$)
- Bước 5 (`SP206`): `[SP205, SP201, SP203, SP204, SP202, SP206]` (1.00 ở cuối)

Nhóm chưa có đánh giá sau sắp xếp: `[SP207, SP209]`. Nhóm bỏ qua: `[SP210]`.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[]` | `[]` | `[]` |
| `[("A",[0,0,0,0,1]), ("B",[1,0,0,0,0]), ("C",[0,0,1,0,0])]` | Thứ tự: A (5.00), C (3.00), B (1.00) | Đúng (PASS) |
| `[("SP202",[0,0,0,1,1]), ("SP204",[0,0,0,2,2]), ("SP200",[0,0,0,1,1])]` | SP204 → SP200 → SP202 | Đúng (PASS) |
| `[("X",[0,0,0,1,2]), ("Y",[0,0,0,33,67])]` | Y (4.67) đứng trước X (4.67) | Đúng (PASS) |
| `[("P9",[0]*5), ("P2",[0]*5), ("P5",[1,2,-1,0,3]), ("P6",[1,2,3]), ("P1",[0,0,0,0,3])]` | P1 → P2, P9 → bỏ qua P5, P6 | Đúng (PASS) |
| 1.500 sản phẩm ngẫu nhiên (`Random(11)`) | Thời gian < 3s, đúng hạng 1 | Đúng (PASS) |

## 7. Độ phức tạp

- `summary`: Thời gian $O(1)$, bộ nhớ phụ $O(1)$ (mảng luôn có 5 phần tử).
- `rank_products`: Thời gian $O(n^2)$ trong trường hợp xấu nhất do dùng sắp xếp chèn ($n$ là số sản phẩm); bộ nhớ phụ $O(n)$ để lưu các danh sách phân nhóm và kết quả.
