# Toán Học Sống — Sách toán sống thời AI

**S.S. DUYMT · Dr.rer.nat Mai Thế Duy**

Một cuốn sách điện tử "sống": độc giả lật trang như sách thật, tác giả thêm bài mới ngay trên trình duyệt.

## 📖 Cặp liên kết

| | Liên kết |
|---|---|
| **Độc giả đọc sách** | https://maitheduy.github.io/livingmath/ |
| **Tác giả soạn bài** | https://maitheduy.github.io/livingmath/#tac-gia |
| Bài 1 — Hàm sin và hàm cos | https://maitheduy.github.io/livingmath/#bai-ham-sin-cos |

Liên kết tới một trang bất kỳ: `https://maitheduy.github.io/livingmath/#trang-7`.

## Bật GitHub Pages (làm một lần)

1. Vào https://github.com/maitheduy/livingmath/settings/pages
2. Source: *Deploy from a branch* → Branch `main`, thư mục `/ (root)` → Save.
3. Sau 1–2 phút, sách có ở https://maitheduy.github.io/livingmath/

## Tạo mã truy cập để xuất bản từ bàn viết (làm một lần)

1. GitHub → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → Generate new token.
2. Repository access: *Only select repositories* → chọn `maitheduy/livingmath`.
3. Permissions → Repository permissions → **Contents: Read and write**.
4. Sao chép mã (`github_pat_…`), mở https://maitheduy.github.io/livingmath/#tac-gia, dán vào mục **Kết nối GitHub**.

Mã chỉ được lưu trong trình duyệt của tác giả, không nằm trong sách và không ai đọc được từ trang web.

## Viết bài mới

1. Mở `…/#tac-gia` → **＋ Thêm bài mới**.
2. Thêm các khối: Đoạn văn, Hộp ghi nhớ, Câu hỏi (có gợi ý ẩn), Âm thanh (Vocaroo / .mp3 / Google Drive), Video YouTube, Hình ảnh, Hình động đường tròn đơn vị.
3. Mọi thay đổi tự lưu nháp trong trình duyệt. Bấm **👁 Xem thử trong sách** để đọc bản nháp như độc giả.
4. Bấm **🚀 Xuất bản lên GitHub**. Độc giả thấy bài mới sau khoảng 1–2 phút.

Không muốn dùng mã truy cập? Bấm **⬇ Tải book.json**, rồi tải tệp đó lên kho GitHub để thay tệp cũ.

## Cách viết trong khối Đoạn văn

```
## Tiêu đề mục
Đoạn văn thường, **chữ đậm**, *chữ nghiêng*, [liên kết](https://...).
- gạch đầu dòng
> trích dẫn
Công thức trong dòng $\sin^2\alpha + \cos^2\alpha = 1$
$$\sin(\alpha + 360^\circ) = \sin\alpha$$
```

## Cấu trúc kho

| Tệp | Vai trò |
|---|---|
| `index.html` | Toàn bộ ứng dụng (trang độc giả + bàn viết tác giả), có sẵn bản dự phòng của nội dung. |
| `book.json` | Nội dung sách. Bàn viết ghi đè tệp này mỗi lần bấm **Xuất bản**. |
| `tools/` | Mã nguồn `index.src.html` và `build.py` (chỉ cần khi sửa giao diện: sửa `tools/index.src.html` rồi chạy `python3 tools/build.py .` ở thư mục gốc). |
| `.nojekyll` | Để GitHub Pages phục vụ tệp nguyên trạng. |
