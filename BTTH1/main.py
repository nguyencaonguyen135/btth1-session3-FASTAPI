from fastapi import FastAPI

# 1. Khởi tạo ứng dụng FastAPI
app = FastAPI(title="Library Management API", version="1.0.0")

# 2. Dữ liệu mẫu (Danh sách sách)
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019
    }
]

# 3. Endpoint kiểm tra hệ thống (Health Check)
@app.get("/health", tags=["System"])
def check_health():
    return {"message": "Library API is running"}

# 4. Endpoint lấy danh sách sách
@app.get("/books", tags=["Books"])
def get_all_books():
    return books