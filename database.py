import json
def loadStudents():
    try:
        with open("students.json","r",encoding  = "utf-8") as f :
            students = json.load(f)
        return students

    except FileNotFoundError as e:
        print(e)
        return []
    except json.JSONDecodeError as e:
        print(e)
        return []

def saveStudents(students):
    try:
        with open("students.json","w", encoding = "utf-8") as f:
            json.dump(students, f ,indent  = 4, ensure_ascii=False)
        print("data saved succefly")

        return True

    except Exception as e:
        print("some errors occured.",e)
        return False