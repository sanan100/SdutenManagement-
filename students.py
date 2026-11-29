from database import loadStudents,saveStudents
from utils import *
def addStudent():
    students = loadStudents()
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
    
    if saveStudents(students):
        print("succefly added")

def removeStudent():
    students = loadStudents()
    if len(students) == 0:
        print("system is empty")
    else:
        deletedID = getInt("enter deletdID:")
        found = False
        for s in students:
            if s["ID"] == deletedID:
                students.remove(s)
                if saveStudents(students):
                    print("Student removed.")
                return
        print("Student not found.")

def findStudent():
     students = loadStudents()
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
                    print("GRADES:", s["GRADES"])
                    return
            print("Student not found")

def showStudent():
     students = loadStudents()
     if len(students) == 0:
        print("system is empty")
     else:  
           print(students)

def updateStudent():
     students = loadStudents()
     if len(students) == 0:
        print("system is empty")
     else:  
          updateId = getInt('enter updateID:')
          for s in students:
            if s["ID"] == updateId:
                newGrade = getInt("enter newGrade:")
                s["GRADES"].append(newGrade)
                if saveStudents(students):
                    print("successfully updated")
                return
          print("student not found")