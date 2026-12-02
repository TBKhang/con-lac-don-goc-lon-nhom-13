# Website mô phỏng con lắc đơn dao động góc lớn – Nhóm 13

**Môn học:** Tin học Vật lý Kỹ thuật  
**Đề tài:** Bài 11A – Mô phỏng con lắc đơn dao động góc lớn bằng phương pháp Runge–Kutta bậc 4 (RK4)

Ứng dụng được xây dựng bằng **Python + Streamlit + Plotly**. Giao diện sử dụng tiếng Việt, font Be Vietnam Pro với font dự phòng hệ thống, tông xanh navy – trắng, các thẻ thông tin và biểu đồ riêng biệt. Phiên bản 3 sửa xung đột font biểu tượng của Streamlit và bổ sung thao tác khôi phục tỉ lệ biểu đồ.

## 1. Quy trình sử dụng chính: 3 bước

### Bước 1 – Giới thiệu đề tài

Trang đầu trình bày mục tiêu, phương pháp, đối tượng sử dụng, phương trình vi phân và giả thiết mô hình. Nhấn **Tiếp theo: Thiết lập thông số** để chuyển sang trang nhập liệu.

### Bước 2 – Thiết lập điều kiện ban đầu

Các trường nhập liệu đều có tên, ký hiệu, đơn vị và giải thích:

| Đại lượng | Ký hiệu | Đơn vị | Giá trị gợi ý | Ý nghĩa |
|---|---|---|---:|---|
| Chiều dài dây treo | `L` | m | 1,00 | Khoảng cách từ điểm treo đến tâm vật nặng |
| Góc lệch ban đầu | `θ₀` | độ | 60 | Góc giữa dây treo và phương thẳng đứng tại thời điểm thả |
| Gia tốc trọng trường | `g` | m/s² | 9,81 | Gia tốc trọng trường tại vị trí khảo sát |
| Số chu kỳ cần khảo sát | — | chu kỳ | 3 | Số dao động toàn phần được mô phỏng |
| Số bước RK4 trên mỗi chu kỳ | — | bước/chu kỳ | 2.000 | Độ phân giải của phép tính số |

Có bốn nút chọn nhanh góc ban đầu: **5°**, **30°**, **60°**, **90°**. Có thể chọn một trường hợp rồi tự điều chỉnh tiếp các trường khác.

**Giả thiết:** con lắc được thả từ trạng thái nghỉ, do đó vận tốc góc ban đầu bằng 0 rad/s. Mô hình lý tưởng bỏ qua lực cản và ma sát. Khối lượng không cần nhập vì khối lượng triệt tiêu trong phương trình chuyển động của con lắc đơn lý tưởng.

Nhấn **OK – Tính toán và hiển thị kết quả** để chuyển sang Bước 3.

### Bước 3 – Kết quả và phân tích

Trang kết quả hiển thị:

1. **Hoạt ảnh chuyển động:** sơ đồ dây treo và vật nặng, có nút chạy, tạm dừng và thanh trượt thời gian. Hoạt ảnh lấy góc lệch trực tiếp từ nghiệm RK4.
2. **Đồ thị góc lệch θ(t):** so sánh nghiệm số RK4 góc lớn với nghiệm xấp xỉ góc nhỏ.
3. **Đồ thị độ chênh lệch góc Δθ:** thể hiện hiệu giữa hai nghiệm theo thời gian.
4. **Giản đồ pha:** biểu diễn vận tốc góc theo góc lệch.
5. **Đồ thị năng lượng:** động năng riêng, thế năng riêng và cơ năng riêng theo thời gian.
6. **Thẻ thông số:** tần số góc nhỏ, chu kỳ góc nhỏ, chu kỳ RK4, chu kỳ lý thuyết góc lớn, mức tăng chu kỳ, bước thời gian, độ lệch góc cực đại và sai số chu kỳ.
7. **Nhận xét tự động:** phân tích ảnh hưởng của góc ban đầu, so sánh chu kỳ, độ chính xác số và sự bảo toàn cơ năng.
8. **Xuất dữ liệu:** tải toàn bộ bảng kết quả theo thời gian dưới dạng CSV.
9. **Khôi phục biểu đồ:** mỗi biểu đồ có nút **Đặt lại biểu đồ**. Khi bấm, biểu đồ được tạo lại ở toàn miền dữ liệu ban đầu; có thể dùng thêm nút Home/Reset axes trên thanh công cụ Plotly.

Cuối trang có nút **Tiếp theo: Đối chiếu nhiều trường hợp (tùy chọn)**. Đây là đường dẫn tới tiện ích bổ sung, không phải bước thứ tư của quy trình chính.

## 2. Công cụ bổ sung – Đối chiếu nhiều bộ điều kiện ban đầu

Chức năng này tách riêng khỏi quy trình 3 bước và không làm thay đổi thanh tiến trình. Chỉ sử dụng khi cần khảo sát nhiều trường hợp từ tệp CSV, TXT hoặc XLSX.

- Tệp mẫu được cung cấp với tiêu đề cột tiếng Việt.
- Các cột bắt buộc: chiều dài dây L, góc ban đầu θ₀ và gia tốc trọng trường g.
- Hai cột tùy chọn: số chu kỳ và số bước RK4 trên mỗi chu kỳ. Nếu không có, hệ thống đặt mặc định lần lượt là 3 và 2.000.
- Tối đa 100 dòng cho mỗi lần xử lý.
- Kết quả gồm bảng đối chiếu chu kỳ và đồ thị so sánh; có thể tải CSV hoặc Excel.

Tải tệp mẫu: `data/mau_dieu_kien_dau_11A.csv`.

## 3. Cấu trúc thư mục

```text
con_lac_don_11A_web/
│  app.py                         # Giao diện, điều hướng, mô phỏng và biểu đồ
│  requirements.txt               # Danh sách thư viện
│  README.md                      # Tài liệu hướng dẫn
│  chay_website_windows.bat       # Tự động cài thư viện và chạy trên Windows
│
├─ .streamlit/
│   └─ config.toml                # Cấu hình giao diện sáng
│
└─ data/
    └─ mau_dieu_kien_dau_11A.csv  # Dữ liệu mẫu để đối chiếu nhiều trường hợp
```

## 4. Cài đặt trên Windows bằng Visual Studio Code

### Bước 1 – Giải nén và mở dự án

1. Tải file ZIP và chọn **Extract All**.
2. Mở Visual Studio Code.
3. Chọn **File → Open Folder**.
4. Chọn thư mục `con_lac_don_11A_web` vừa giải nén.
5. Chọn **Terminal → New Terminal**.

### Bước 2 – Kiểm tra Python

```powershell
py --version
```

Khuyến nghị Python 3.11 trở lên.

### Bước 3 – Tạo môi trường ảo

```powershell
py -m venv .venv
```

### Bước 4 – Kích hoạt môi trường ảo

```powershell
.\.venv\Scripts\Activate.ps1
```

Nếu PowerShell chặn việc chạy script, nhập lệnh sau trong cửa sổ Terminal hiện tại:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Sau đó chạy lại lệnh kích hoạt môi trường ảo.

### Bước 5 – Cài đặt thư viện

```powershell
python -m pip install --upgrade pip
```

```powershell
pip install -r requirements.txt
```

### Bước 6 – Khởi động website

```powershell
streamlit run app.py
```

Trình duyệt thường tự mở. Nếu không, nhập địa chỉ sau vào trình duyệt:

```text
http://localhost:8501
```

Có thể nhấp đúp `chay_website_windows.bat` để tự động thực hiện các bước cài đặt và khởi động ở những lần sau.

## 5. Kiểm tra độ chính xác bằng bộ thông số mẫu

Dùng bộ thông số:

- L = 1,00 m
- θ₀ = 60°
- g = 9,81 m/s²
- 3 chu kỳ
- 2.000 bước RK4 trên mỗi chu kỳ

Các kết quả tham khảo:

| Đại lượng | Giá trị xấp xỉ |
|---|---:|
| Chu kỳ góc nhỏ T₀ | 2,00607 s |
| Chu kỳ RK4 | 2,15287 s |
| Chu kỳ lý thuyết góc lớn | 2,15287 s |
| Mức tăng chu kỳ so với góc nhỏ | 7,318% |

Nên chạy thêm các góc 5°, 30°, 60° và 90°, đồng thời thay đổi số bước RK4 để kiểm tra độ hội tụ.

## 6. Đổi tên website và chia sẻ công khai trên Internet

### 6.1. Tên hiển thị trong tab trình duyệt

Tên tab được cấu hình bằng `APP_TITLE` trong `app.py`. Hiện tại:

`Con lắc đơn góc lớn | Nhóm 13`

Tên này khác với địa chỉ website. Đổi `APP_TITLE` không làm thay đổi URL.

### 6.2. Địa chỉ khi chạy trên máy tính

Khi chạy `streamlit run app.py`, địa chỉ thường là `http://localhost:8501`. Đây chỉ là địa chỉ trên máy đang chạy ứng dụng; người khác không thể dùng địa chỉ `localhost` của bạn để truy cập từ xa.

### 6.3. Đưa website lên Internet bằng Streamlit Community Cloud

1. Tạo tài khoản GitHub và một repository mới.
2. Giải nén dự án, đưa các tệp `app.py`, `requirements.txt`, thư mục `.streamlit/` và `data/` lên repository. Không tải thư mục `.venv/` hoặc `__pycache__/` lên GitHub.
3. Đặt repository ở chế độ **Public** nếu muốn mọi người xem được mã nguồn và ứng dụng được công khai theo mặc định.
4. Mở `https://share.streamlit.io/`, đăng nhập và chọn **Create app**.
5. Chọn repository vừa tạo, nhánh `main`, tệp chạy `app.py` rồi triển khai.
6. Ở trường **App URL** khi tạo ứng dụng, hoặc sau đó vào **App settings → General → App URL**, nhập một tên gợi ý: `mophongconlacdon-nhom13`.
7. Kiểm tra **App settings → Sharing → Who can view this app** và chọn **This app is public and searchable** nếu muốn bất kỳ ai có liên kết đều mở được mà không cần lời mời riêng.
8. Lưu lại địa chỉ có dạng `https://mophongconlacdon-nhom13.streamlit.app` nếu tên đó còn khả dụng. Sau khi triển khai, mở liên kết trong cửa sổ ẩn danh hoặc trên thiết bị khác để kiểm tra quyền truy cập công khai.

**Lưu ý:** tên `mophongconlacdon-nhom13` chỉ là tên đề xuất, chưa được kiểm tra khả dụng. Streamlit cho phép chọn tên miền phụ từ 6 đến 63 ký tự; nếu tên đã được người khác dùng hoặc bị hạn chế, hãy thử một tên khác.

### 6.4. Có dùng được tên miền `.com` không?

Ví dụ `mophongconlacdon.com` là tên miền riêng, không phải tên miền phụ miễn phí của Streamlit. Trong Streamlit Community Cloud, trường App URL cho phép chọn tên miền phụ dưới `streamlit.app`, chẳng hạn `mophongconlacdon-nhom13.streamlit.app`. Muốn dùng tên `.com`, cần đăng ký/được quyền sử dụng tên miền đó và triển khai qua hạ tầng có hỗ trợ tên miền riêng; việc đổi `APP_TITLE` hoặc App URL trên Community Cloud không tự tạo ra tên miền `.com`.

### 6.5. Tài liệu chính thức

- Đổi URL của ứng dụng: https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/app-settings
- Đặt ứng dụng ở chế độ công khai và chia sẻ liên kết: https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app
- Triển khai ứng dụng: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## 7. Bảng đối chiếu thiết kế với website mẫu Câu 10B

| Thành phần trong website mẫu 10B | Cách áp dụng cho bài 11A | Trạng thái trong phiên bản này |
|---|---|---|
| Thanh tiêu đề và nhận diện ứng dụng | Bổ sung tên PHYSICS LAB, Nhóm 13, môn học và tên bài | Đã có |
| Tông màu sáng, xanh navy và các thẻ trắng | Duy trì phong cách phòng thí nghiệm, tăng độ tương phản | Đã có |
| Khu vực nhập tham số bên trái | Chuyển thành trang thiết lập riêng để người mới dễ hiểu từng biến | Điều chỉnh theo quy trình 3 bước |
| Nút kịch bản mẫu nhanh | Bổ sung lựa chọn góc khảo sát 5°, 30°, 60°, 90° | Đã có |
| Hoạt ảnh mô phỏng hệ cơ học | Thay hoạt ảnh lò xo–vật nặng bằng con lắc đơn có nút chạy/tạm dừng và thanh trượt khung | Đã có |
| Đồ thị chuyển động theo thời gian | Đồ thị θ(t), so sánh nghiệm RK4 và nghiệm góc nhỏ | Đã có |
| Giản đồ pha | Giản đồ pha ω theo θ | Đã có |
| Phân tích năng lượng | Động năng, thế năng và cơ năng riêng theo thời gian | Đã có |
| Đường cộng hưởng A(ω), φ(ω) | Không đưa vào vì bài 11A không xét hệ chịu ngoại lực tuần hoàn và không có tham số cộng hưởng | Không áp dụng cho bài 11A |
| Phổ FFT và công suất cộng hưởng | Không đưa vào vì không thuộc yêu cầu mô hình con lắc đơn góc lớn của bài 11A | Không áp dụng cho bài 11A |
| Lưu đường cộng hưởng và đối chiếu dữ liệu thực nghiệm | Thay bằng tiện ích đối chiếu nhiều bộ điều kiện đầu từ CSV/TXT/XLSX | Đã có dưới dạng công cụ bổ sung |
| Xuất bảng dữ liệu | Tải dữ liệu mô phỏng và bảng đối chiếu CSV/Excel | Đã có |
| Quy trình sử dụng | Tách thành 3 bước bắt buộc; công cụ nhập tệp đặt ngoài luồng chính | Đã chỉnh sửa |

## 8. Ghi chú học thuật

Phương trình được giải bằng RK4 là:

\[
\frac{d^2\theta}{dt^2}+\frac{g}{L}\sin\theta=0.
\]

Nghiệm góc nhỏ chỉ được tính riêng để đối chiếu:

\[
\theta_{nhỏ}(t)=\theta_0\cos\left(\sqrt{\frac{g}{L}}t\right).
\]

Chu kỳ lý thuyết góc lớn của con lắc được thả từ trạng thái nghỉ được tính thông qua tích phân elliptic đầy đủ. Chu kỳ RK4 được ước lượng từ các lần nghiệm số đi qua vị trí cân bằng. Sai số chu kỳ và độ trôi năng lượng nên được kiểm tra bằng cách thay đổi số bước RK4, không nên chỉ dựa vào một cấu hình duy nhất.
