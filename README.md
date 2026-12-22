# Khai phá dữ liệu – LAB2

Lê Trần Đạt – 6451071015

Mỗi tệp là một bài hoặc một câu theo mẫu nộp. Các ô chuẩn bị ở đầu tệp giúp chạy độc lập. Mở notebook từ thư mục gốc của kho, chọn **Run All** để chạy từ đầu. Kết quả của câu đang xét nằm ở cuối tệp.

Dùng Python 3.12 và cài các gói bằng lệnh **python -m pip install -r requirements.txt**. Chọn đúng môi trường Python trong Jupyter.

## Dữ liệu thực hành

Nguồn từ mục [Tài liệu thực hành trên LMS](https://lmsutc2.pro.vn/mod/folder/view.php?id=1131) của giảng viên. Tệp SHA256SUMS.txt ghi mã kiểm tra các tệp trong thư mục data.

Tám tệp buổi 2 gồm năm CSV, tệp Link dataset bài 7.txt và hai ảnh chữ viết tay. Hai ảnh trùng tên được phân biệt bằng hậu tố (1). Bản ảnh trong kho đã bỏ siêu dữ liệu máy ảnh và giữ nguyên điểm ảnh. Cây dùng entropy theo hướng dẫn ID3 của đề, hình minh họa các nhánh đầu tiên của cây đã học đầy đủ. Bài 7 chạy Digits theo ví dụ trong đề và MNIST từ liên kết riêng của giảng viên.

Bốn tệp trong data/mnist lấy từ [CVDF](https://github.com/cvdfoundation/mnist) theo Link dataset bài 7.txt của giảng viên. Hàm doc_mnist trong mnist_cvdf.py đọc ảnh và nhãn trực tiếp từ định dạng IDX nén gzip. 

## Bài 2 • Adult Income

- [Câu 1 – Dữ liệu thu nhập Adult](6451071015_LAB2_Bai2_Cau1.ipynb)
- [Câu 2 – Loại giá trị thiếu và nối hai tập](6451071015_LAB2_Bai2_Cau2.ipynb)
- [Câu 3 – Adult • Tương quan Pearson](6451071015_LAB2_Bai2_Cau3.ipynb)
- [Câu 4 – Adult • Tách đặc trưng và nhãn](6451071015_LAB2_Bai2_Cau4.ipynb)
- [Câu 5 – Adult • Mã hóa one-hot](6451071015_LAB2_Bai2_Cau5.ipynb)
- [Câu 6 – Adult • Phân chia tập huấn luyện và kiểm thử](6451071015_LAB2_Bai2_Cau6.ipynb)
- [Câu 7 – Adult • Cây dùng entropy theo hướng dẫn ID3](6451071015_LAB2_Bai2_Cau7.ipynb)
- [Câu 8 – Adult • Cây CART dùng chỉ số Gini](6451071015_LAB2_Bai2_Cau8.ipynb)
- [Câu 9 – Adult • Phân lớp Naïve Bayes](6451071015_LAB2_Bai2_Cau9.ipynb)
- [Câu 10 – Adult • So sánh trên cùng tập kiểm thử](6451071015_LAB2_Bai2_Cau10.ipynb)

## Bài 4 • Red Wine Quality

- [Câu 3 – Rượu vang • Tương quan Pearson](6451071015_LAB2_Bai4_Cau3.ipynb)
- [Câu 4 – Rượu vang • Tách đặc trưng và nhãn](6451071015_LAB2_Bai4_Cau4.ipynb)
- [Câu 5 – Rượu vang • Mã hóa one-hot](6451071015_LAB2_Bai4_Cau5.ipynb)
- [Câu 6 – Rượu vang • Phân chia tập huấn luyện và kiểm thử](6451071015_LAB2_Bai4_Cau6.ipynb)
- [Câu 7 – Rượu vang • Cây dùng entropy theo hướng dẫn ID3](6451071015_LAB2_Bai4_Cau7.ipynb)
- [Câu 8 – Rượu vang • Cây CART dùng chỉ số Gini](6451071015_LAB2_Bai4_Cau8.ipynb)
- [Câu 9 – Rượu vang • Phân lớp Naïve Bayes](6451071015_LAB2_Bai4_Cau9.ipynb)
- [Câu 10 – Rượu vang • So sánh trên cùng tập kiểm thử](6451071015_LAB2_Bai4_Cau10.ipynb)

## Bài 5 • Heart Disease

- [Câu a – Làm sạch và đổi tên cột của dữ liệu tim mạch](6451071015_LAB2_Bai5_Caua.ipynb)
- [Câu 3 – Bệnh tim • Tương quan Pearson](6451071015_LAB2_Bai5_Cau3.ipynb)
- [Câu 4 – Bệnh tim • Tách đặc trưng và nhãn](6451071015_LAB2_Bai5_Cau4.ipynb)
- [Câu 5 – Bệnh tim • Mã hóa one-hot](6451071015_LAB2_Bai5_Cau5.ipynb)
- [Câu 6 – Bệnh tim • Phân chia tập huấn luyện và kiểm thử](6451071015_LAB2_Bai5_Cau6.ipynb)
- [Câu 7 – Bệnh tim • Cây dùng entropy theo hướng dẫn ID3](6451071015_LAB2_Bai5_Cau7.ipynb)
- [Câu 8 – Bệnh tim • Cây CART dùng chỉ số Gini](6451071015_LAB2_Bai5_Cau8.ipynb)
- [Câu 9 – Bệnh tim • Phân lớp Naïve Bayes](6451071015_LAB2_Bai5_Cau9.ipynb)
- [Câu 10 – Bệnh tim • So sánh trên cùng tập kiểm thử](6451071015_LAB2_Bai5_Cau10.ipynb)

## Bài 6 • Mushroom

- [Câu 4 – Nấm • Tách đặc trưng và nhãn](6451071015_LAB2_Bai6_Cau4.ipynb)
- [Câu 5 – Nấm • Mã hóa one-hot](6451071015_LAB2_Bai6_Cau5.ipynb)
- [Câu 6 – Nấm • Phân chia tập huấn luyện và kiểm thử](6451071015_LAB2_Bai6_Cau6.ipynb)
- [Câu 7 – Nấm • Cây dùng entropy theo hướng dẫn ID3](6451071015_LAB2_Bai6_Cau7.ipynb)
- [Câu 8 – Nấm • Cây CART dùng chỉ số Gini](6451071015_LAB2_Bai6_Cau8.ipynb)
- [Câu 9 – Nấm • Phân lớp Naïve Bayes](6451071015_LAB2_Bai6_Cau9.ipynb)
- [Câu 10 – Nấm • So sánh trên cùng tập kiểm thử](6451071015_LAB2_Bai6_Cau10.ipynb)

## Bài 7 • Nhận dạng chữ số

- [Nhận dạng chữ số](6451071015_LAB2_Bai7.ipynb)

## Bài 2 • F-measure (trang 32)

- [F-measure (trang 32)](6451071015_LAB2_Bai2_Trang32.ipynb)

