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
    
# from fastapi import FastAPI
# app=FastAPI()   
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

# @app.get("/students/sort")
# def sort_students(order:str="asc"):
#     if order == "asc":
#         return sorted(students,key=lambda student: student["name"])
#     elif order == "desc":
#         return sorted(students,key=lambda student: student["name"],reverse=True)
#     else:
#         return {"message":"Invalid sorting order"}

# # http://127.0.0.1:8000/students



# students = [
#     {"id":1, "name": "deepika", "city":"indore", "course":"python", "salary": 30000},
#     {"id":2, "name": "rahul", "city":"bhopal", "course":"java", "salary": 20000},
#     {"id":3, "name": "dhruv", "city":"indore polish station", "course":"python", "salary": 50000},
#     {"id":4, "name": "thapa", "city":"pithampur", "course":"java", "salary": 10000}

# ]


# @app.get("/students")
# def getstudents():
#     return{
#         "students": students,
#         "meg" : "data fetched"
#     }


# @app.get("/students/name")
# def getstudents(name: str):
#     result = []

#     for student in students:
#         if student["name"] == name :
#             result.append(student)

#     return result         


# @app.get("/students/salary")
# def sort_students(order: float="asc"):
#     if order == "asc":
#         return sorted(students, key=lambda student:student["salary"])

#     elif order == "desc":

#         return sorted(students, key=lambda student:student["salary"], reverse=True)

#     else:

#         return {"msg": "invalid sorting"}


# http://127.0.0.1:8000/students/salary


# students = [
#     {"id":1, "name": "deepika", "city":"indore", "course":"python", "salary": 30000},
#     {"id":2, "name": "rahul", "city":"bhopal", "course":"java", "salary": 20000},
#     {"id":3, "name": "dhruv", "city":"indore polish station", "course":"python", "salary": 50000},
#     {"id":4, "name": "thapa", "city":"pithampur", "course":"java", "salary": 10000}

# ]


# @app.get("/students")
# def getstudents():
#     return{
#         "students": students,
#         "meg" : "data fetched"
#     }



# @app.get("/students/name")
# def getstudents(name: str):
#     result = []

#     for student in students:
#         if student["name"] == name :
#             result.append(student)

#     return result         


# @app.get("/students/salary")
# def sort_students(order: float="asc"):
#     if order == "asc": 
#         return sorted(students, key=lambda student:student["salary"])

#     elif order == "desc":

#         return sorted(students, key=lambda student:student["salary"], reverse=True)

#     else:

#         return {"msg": "invalid sorting"}



