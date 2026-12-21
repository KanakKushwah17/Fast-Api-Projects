from fastapi import APIrouter
router = APIrouter(prefix="/course")
@router.get("/")
def get_course():
    return{
        "message": "List of courses",
    }

@router.post("/")
def post_course():
    return{
        "message": "course added",
    }

