from fastapi import APIRouter
router= APIRouter(prefix="/student",tags=["student"])
@router.get("/")
def get_student():
    return {
        "message":"Display all students "
            }

@router.post("/")
def create_student():
    return {
        "message":"Student added"
    }

@router.get("student/{id}")
def get_student(id: int):
    return{
        "message":"Student found with id "
    }