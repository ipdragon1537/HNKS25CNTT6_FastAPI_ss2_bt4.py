"""
Phần 1: Phân tích Input/Output
* Input của bài toán: 
  Danh sách dữ liệu các sách hiện có trong kho (`books`), mỗi sách là một đối tượng 
  dạng Dictionary chứa các trường: `id`, `title`, và `quantity`. Danh sách này 
  có thể chứa các bẫy dữ liệu (thiếu trường hoặc giá trị âm).
* Output mong muốn: 
  Một Object JSON chứa thông báo (`message`) và danh sách các sách thỏa mãn điều kiện (`data`).
* Điều kiện để xác định sách sắp hết hàng:
  - Trường `quantity` phải tồn tại hợp lệ trong dữ liệu sách.
  - Giá trị tồn kho hợp lệ thỏa mãn điều kiện: 0 <= quantity <= 5.
Phần 2: Đề xuất ít nhất 2 giải pháp để duyệt danh sách và lọc sách
* Giải pháp 1: Sử dụng vòng lặp `for` truyền thống kết hợp câu lệnh điều kiện (`if-continue`).
  - Cách làm: Khởi tạo danh sách rỗng. Duyệt qua từng phần tử, dùng các câu lệnh `if` độc lập 
    để bóc tách, kiểm tra sự tồn tại và tính hợp lệ của `quantity` trước khi lọc.
* Giải pháp 2: Sử dụng List Comprehension tích hợp hàm xử lý điều kiện (Helper Function).
  - Cách làm: Viết một hàm phụ trợ `is_low_stock(book)` trả về True/False để kiểm tra tính 
    hợp lệ và điều kiện hết hàng, sau đó dùng cú pháp ngắn gọn của List Comprehension để lọc.
Phần 3: So sánh và lựa chọn giải pháp
+-----------------------+-----------------------------+---------------------------------------+
| Tiêu chí              | Vòng lặp for truyền thống   | List comprehension (+ helper function)|
+-----------------------+-----------------------------+---------------------------------------+
| Độ dễ hiểu            | Cao (Luồng đi tuần tự)      | Trung bình (Đòi hỏi hiểu bóc tách hàm)|
| Độ ngắn gọn           | Thấp (Tốn nhiều dòng code)  | Cao (Rút gọn tối đa số dòng code)     |
| Dễ xử lý bẫy dữ liệu  | Rất tốt (Kiểm tra tường minh| Tốt (Nếu tách logic bẫy vào hàm riêng)|
| Dễ bảo trì            | Tốt (Dễ thêm bớt nghiệp vụ) | Tốt (Chỉnh sửa trực tiếp trong hàm)   |
+-----------------------+-----------------------------+---------------------------------------+
* Lựa chọn giải pháp triển khai: GIẢI PHÁP 1 (Vòng lặp for truyền thống).
* Lý do: Bài toán có nhiều ràng buộc dữ liệu đầu vào phức tạp (thiếu trường dễ gây lỗi KeyError, 
  giá trị âm cần loại bỏ). Việc sử dụng vòng lặp `for` tường minh giúp kiểm soát luồng dữ liệu 
  cực kỳ an toàn, mã nguồn dễ đọc, dễ debug và dễ dàng mở rộng thêm các quy tắc kiểm tra khác.
Phần 4: Thiết kế các bước xử lý
Mô tả ngắn gọn luồng xử lý API:
1. Khởi tạo FastAPI.
2. Khai báo danh sách `books`.
3. Tạo endpoint `GET /books/low-stock`.
4. Khởi tạo mảng lưu trữ kết quả `low_stock_books = []`.
5. Duyệt danh sách sách bằng vòng lặp for:
   - Bỏ qua sách thiếu trường `quantity` bằng kiểm tra `not in`.
   - Bỏ qua sách có `quantity < 0`.
   - Lấy các sách có `quantity <= 5` và đưa vào mảng kết quả.
6. Nếu mảng kết quả trống, trả về message "Không có sách nào sắp hết hàng".
7. Nếu có kết quả, trả về danh sách sách sắp hết hàng kèm message phù hợp.
"""
from fastapi import FastAPI
app = FastAPI()
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},            
    {"id": 7, "title": "Spring Boot", "quantity": -2}
]
@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []
    for book in books:
        if "quantity" not in book:
            continue
        if book["quantity"] < 0:
            continue
        if book["quantity"] <= 5:
            low_stock_books.append(book)
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []}
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books}