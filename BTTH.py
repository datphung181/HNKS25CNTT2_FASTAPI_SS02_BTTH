from fastapi import FastAPI

app = FastAPI()

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
]


@app.get('/')
def check_system():
    return {
        "message": "API đang chạy"
    }


@app.get('/courses')
def get_courses():
    return {
        "data": courses
    }


@app.get('/courses/{course_id}')
def find_course(course_id: int):
    if course_id <= 0:
        return {
            "status_code": 400,
            "message": "course_id phải lớn hơn 0"
        }

    for course in courses:
        if course["id"] == course_id:
            return {
                "data": course
            }

    return {
        "status_code": 404,
        "message": "Không tìm thấy Course"
    }