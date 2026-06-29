# Ma nguon loi
# from fastapi import FastAPI
# app = FastAPI()
# products = [
#     {"id": 1, "name": "Laptop Dell", "price": 15000000},
#     {"id": 2, "name": "Chuột Logitech", "price": 350000},
#     {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
# ]
# @app.get("/products/product_id")
# def get_product_detail(product_id: int):
#     for product in products:
#         if product["id"] == product_id:
#             return product

#     return {
#         "message": "Không tìm thấy sản phẩm"
#     }

# 1. Khi gọi GET /products/1, API trả về 404 Not Found là do nó không nhận cái id người dùng truyền vào
# lý do chính là Endpoint chưa đúng, Endpoint đúng là /products/{product_id}
# 2. Dòng Viết Endpoint đang khai báo sai path parameters
# 3. /products/product_id không phải path parameters là vì path parameters là sử dụng 1 biến để gọi trực tiếp
# trong URL nhưng trong bài lại lấy chuỗi product_id nên khi gọi nó sẽ nhận chuỗi chứ không phải giá trị chúng ta chuyền vào
# 4. Endpoint đúng cần sửa là /products/{product_id}
# Sửa code:

from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }