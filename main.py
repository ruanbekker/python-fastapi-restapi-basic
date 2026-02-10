from fastapi import FastAPI
from pydantic import BaseModel
from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Awesome API"
    admin_email: str = "admin@admin.local"
    items_per_user: int = 50
        
settings = Settings()

app = FastAPI()

database = []

class Student(BaseModel):
    userid: str
    email: str

@app.get('/')
async def read_index():
    return {'msg': 'welcome'}

@app.get("/info")
async def info():
    return {
        "app_name": settings.app_name,
        "admin_email": settings.admin_email,
        "items_per_user": settings.items_per_user,
    }

@app.post('/seed')
def seed():
    database.append({'userid': 'ruanb', 'email': 'ruanb@localhost'})
    database.append({'userid': 'jamesd', 'email': 'jamesd@localhost'})
    database.append({'userid': 'deant', 'email': 'deant@localhost'})
    return {'msg': 'seeded 3 users'}

# List all students
@app.get('/students')
def get_students():
    return database

# Retrieve a single student
@app.get('/students/{student_userid}')
def get_student(student_userid: str):
    return [student for student in database if student['userid'] == student_userid]

# Register a new student
@app.post('/students')
def register_student(student: Student):
    database.append(student.dict())
    return database[-1]

# Update student details
@app.put('/students/{student_userid}')
def update_student(student_userid: str, updated_student: Student):
    for index, student in enumerate(database):
        if student['userid'] == student_userid:
            database[index] = updated_student.dict()
            return database[index]    
    return {'error': 'student not found'}

# Deletes a student
@app.delete('/students/{student_userid}')
def delete_student(student_userid: str):
    global database
    database = [student for student in database if not (student['userid'] == student_userid)]
    return {'msg': 'deleted {}'.format(student_userid)}
