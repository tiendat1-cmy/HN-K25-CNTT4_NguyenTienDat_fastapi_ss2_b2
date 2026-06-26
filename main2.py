# from fastapi import FastAPI

# app = FastAPI()
# students = [
# {"id": 1, "name": "An"},
# {"id": 2, "name": "Binh"},
# {"id": 3, "name": "Cuong"},
# ]
# @app.get("/student")
# def get_student():
#     return students[0]

# Endpoint hiện tại là: /student
# Vì trong mã nguồn, endpoint được định nghĩa là @app.get("/student") (số ít). Khi bạn gọi /students (số nhiều), FastAPI không tìm thấy đường dẫn nào khớp hoàn toàn với yêu cầu nên trả về lỗi 404 Not Found
# students[0] chỉ trả về phần tử đầu tiên trong mảng, trong khi yêu cầu nghiệp vụ là lấy danh sách (toàn bộ sinh viên)
# đường dẫn đúng nên là: GET /students
from fastapi import FastAPI
from typing import List

app = FastAPI()

# Giả sử đây là dữ liệu danh sách sinh viên
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students") # Endpoint đúng là số nhiều
def get_all_students(): # Tên hàm rõ nghĩa
    return students # Trả về toàn bộ danh sách
