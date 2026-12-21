from fastapi import FastAPI,status,HTTPException

from database import engine, SessionLocal, Base, get_db
from models import Student
from schemas import StudentSchema
from exceptions import StudentNotFoundException, StudentAlreadyExistsException, InvalidStudentDataException
from exception_handlers import global_exception_handler, student_not_found_handler, student_already_exists_handler, invalid_student_data_handler

app = FastAPI()

app.include_router(Student.router)
app.include_router(course.router)
