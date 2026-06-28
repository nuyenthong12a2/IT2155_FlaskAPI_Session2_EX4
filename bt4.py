#  Input
# Input : Một danh sách list chứa dict mỗi dict đại diện cho 1 quyển sách
# Dữ liệu mẫu từ hệ thống có thể chứa bẫy : Thiếu trường quantity hoặc giá trị âm (<0)

# Output :
# Một JSON object chứa message thông báo và danh sách data gồm các quyển sách thỏa mãn điều kiện lọc
# Nếu không có sách nào thỏa mãn : trả về danh sách rỗng kèm theo thông báo : "Không có sách nào sắp hết hàng"
# Điều kiện để xác định sắp xếp hết hàng :
# Sách phải có trường quantity hợp lệ (tồn tại và >=0)
# Số lượng tồn kho phải nhỏ hơn hoặc bằng 5 (quantity <=5)

# Giải pháp
# C1 : Sử dụng vòng for kết hợp với điều kiện if -else & continue
# Cách thức hoạt động : Duyệt qua từng phần tử trong danh sách Books . Với mỗi phần tử , dùng các câu lệnh if độc lập để kiểm tra bẫy dữ liệu (thiếu trường âm, )
# Dùng continue để bỏ qua. Nếu hợp lệ, tiếp tục kiểm tra điều kiện <=5 để thêm append vào danh sách kết quả

# C2: Sử dụng List Comprehenison kết hợp cấu trúc viết gọn
# Cách hoạt động : Gộp toàn bộ quá trình duyệt , kiểm tra điều kiện hợp lệ và lọc kết quả vào trong một dòng code duy nhất
# Phần 3 : So sánh và lựa chọn giải pháp
# Bảng so sánh tiêu chí
# Tiêu chí
# Độ dễ hiểu : Vòng lặp for truyền thống : Cao ,rõ ràng, tường minh, tách biệt từng bước logic
# Độ ngắn gọn : Thấp (Tốn nhiều dòng code để check điều kiện)
# Dễ xử lý bẫy dữ liệu : Tốt dễ mở rộng , log lỗi hoặc thêm logic check phức tạp
# Dễ bảo trì : Cao người sau đọc vào hiểu ngay logic nghiệp vụ

# List Comprehension
# Độ hiểu : Trung bình (Gộp nhiều điều kiện vào một dòng , đòi hỏi vững cú pháp )
# Độ ngắn gọn : Cao (Chỉ mất 1 dòng để xử lý độ lọc)
# Dễ xử lý : Khó hơn (nếu dòng điều kiện quá dài sẽ cực kỳ rối mắt và khó debug sau này )
# Dễ bảo trì : Trung bình (Thay đổi check cần sửa lại cả biểu thức dài )

# Lựa chọn giải pháp triển khai
# Lý do : Đối với bài toán có nhiều bẫy dữ liệu (vừa thiếu trường, vừa có giá trị âm ,vừa lọc điều kiện số lượng ) sử dụng vòng lặp for tường minh giúp code sạch sẽ dễ đặt breakpoint để debug và bóc tách rõ ràng giữa viẹc "lọc dữ liệu rác" và "áp dụng quy tắc nghiệp vụ"

# Phần 4 : Thiết kế các bước quản lý
# 1 : Khởi tạo : Import thư viện FastAPI và khởi tạo instance
# 2 Khai báo Mock Data (Dữ liệu mẫu): Định nghĩa danh sách books chứa đầy đủ thông tin các trường (hợp lệ , sắp hết hàng , đủ hàng , thiếu trường , số lượng âm )
# 3. Định nghĩa Endpoint : Khai báo route @app.get("/books/low-stock")
# 4. Xử lý logic bên trong hàm :
# Tạo 1 danh sách rỗng low_stock_books = []
# Duyệt qua từng book trong books :
# Duyệt qua từng book trong books
# B4.1 : Kiểm tra nếu "quantity" not in book -> continue (bỏ qua)
# B4.2: Kiểm tra nếu book["quantity"]<0 -> continue (Bỏ qua)
# B4.3 : Kiểm tra nếu book["quantiyt"]<=5 -> Thêm vào danh sách low_stock_books.

from fastapi import FastAPI
import uvicorn

# 1. Khởi tạo FastAPI app
app = FastAPI(title="Bookstore Inventory Management API")

# 2. Khai báo danh sách dữ liệu có sẵn (bao gồm cả bẫy dữ liệu)
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},  # Bẫy: Thiếu trường quantity
    {"id": 7, "title": "Spring Boot", "quantity": -2},  # Bẫy: Quantity âm
]


# 3. Tạo endpoint GET /books/low-stock
@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []

    # 4. Duyệt danh sách và xử lý bẫy dữ liệu bằng giải pháp Vòng lặp For
    for book in books:
        # Bẫy 1: Thiếu trường quantity -> bỏ qua
        if "quantity" not in book:
            continue

        # Bẫy 2: Dữ liệu không hợp lệ (quantity âm) -> bỏ qua
        if book["quantity"] < 0:
            continue

        # Quy tắc nghiệp vụ: Sắp hết hàng khi quantity <= 5
        if book["quantity"] <= 5:
            low_stock_books.append(book)

    # 5. Kiểm tra kết quả và trả về response phù hợp
    if not low_stock_books:
        return {"message": "Không có sách nào sắp hết hàng", "data": []}

    return {"message": "Danh sách sách sắp hết hàng", "data": low_stock_books}
