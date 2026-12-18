# from fastapi import fastapi
# app=fastAPI()

# @app.get("/students")
# def getstudents(city:str = "indore"):
#   return {
#     "city" : city,
#     "message": "Data fetch successfully"
#   }



# from fastapi import FastAPI
# app=FastAPI()

# @app.get("/students")
# def getstudents(active:bool = False):
#   return {
#     "active" : active,
#     "message": "Data fetch successfully"
#   }



# from fastapi import FastAPI
# app=FastAPI()

# @app.get("/students")
# def getstudents():
#   return {
#     "students" : students,
#     "message": "Data fetch successfully"
#   }

# @app.get("/students/city")
# def getstudents(city:str):
#     result=[]
#     for student in students:
#         if student["city"]==city:
#             result.append(student)
#     return result 
    
    
# students = [
#     {"id":1, "name": "deepika", "city":"indore"},
#     {"id":2, "name": "rahul", "city":"bhopal"},
#     {"id":3, "name": "dhruv", "city":"indore polish station"},
#     {"id":4, "name": "thapa", "city":"pithampur"}

# ]


# @app.get("/students")
# def getstudents():
#     return{
#         "students": students,
#         "meg" : "data fetched"
#     }


# @app.get("/students/city")
# def getstudents(city: str):
#     result = []

#     for student in students:
#         if student["city"] == city:
#             result.append(student)

#     return result         

# # http://127.0.0.1:8000/students