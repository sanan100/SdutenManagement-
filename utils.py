def getInt(message):
    while True:
        try:
            value = int(input(message))
        except ValueError:
            print("Please enter correct data")
            continue
        if value < 0:
            print("Value cannot be negative")
            continue
        if  value < 0 or value > 100:
            print("again write ")
            continue
        return value

def getFloat(message):
    while True:
        try:
            value = float(input(message))
        except ValueError:
            print("Please enter a valid number")
            continue
        if value < 0:
            print("Price must be a positive number")
            continue
        return value

def getText(message):
    while True:
            value = input(message).strip()
            if len(value) == 0:
                print("please write data")
                continue
            return value

def getGrades(message):
    while True:
        try:
            grades = [int(g) for g in input(message).split(",")]
        except ValueError:
            print("please number enter")
            continue

        if all(0 <= g <= 100 for g in grades):
            return grades
        print("Each grade must be between 0 and 100")