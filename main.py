from fastapi import FastAPI

app = FastAPI

students = [
    {"id": 1, "student_code": "SV001", "full_name": "Nguyen Van A", "email": "an@example.gmail", "class_id": 1},
    {"id": 2, "student_code": "SV002", "full_name": "Tran Minh Anh", "email": "minhanh@example.gmail", "class_id": 1}
]

@app.get("students")
def get_all_students():

    return {
  "statusCode": 200,
  "message": "Lấy danh sách sinh viên thành công!",
  "data": [
    {
      "id": 1,
      "student_code": "SV001",
      "full_name": "Nguyễn Văn An",
      "email": "an@example.com",
      "classroom": {
        "id": 1,
        "class_code": "CNTT01",
        "class_name": "Công nghệ thông tin 01"
      }
    }
  ],
  "error": null,
  "path": "/students"
}
