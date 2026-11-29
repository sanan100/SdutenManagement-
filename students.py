from database import *
students = [] 
def addProduct():
    name = getText("enter name:").strip()
    surname = getText("enter surname:").strip()
    age = getInt("enter age:")
    id = max([c["ID"]for c in students], default = 0) + 1
    grades = input("enter grades:")
    grades = [int(grades.strip()) for grades in grades.split(",")]
    student = {
            "NAME": name,
            "SURNAME": surname,
            "ID": id,
            "AGE": age,
            "GRADES": grades
    }
    
    students.append(student)
    print("succefly append")

def removeStudent():
    if len(students) == 0:
        print("system is empty")
    else:
        deletedID = getInt("enter deletdID:")
        found = False
        for s in students:
            if s["ID"] == deletedID:
                students.remove(s)
                print("Student removed.")
                found = True
                break
        if not found:
            print("Student not found.")

def findStudent():
     if len(students) == 0:
        print("system is empty")
     else:  
            searchID = getInt("enter searchId:")
            for s in students:
                if s["ID"] == searchID:
                    print("NAME:",s["NAME"])
                    print("SURNAME:",s["SURNAME"])
                    print("AGE:",s["AGE"])
                    print("ID:",s["ID"])
            print("Student not found")
            return None

def showStudent():
     if len(students) == 0:
        print("system is empty")
     else:  
           print(students)

def updateStudent():
     if len(students) == 0:
        print("system is empty")
     else:  
          