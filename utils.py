def getInt(message):
    while True:
        try:
            value = int(input(message))
        except ValueError:
            print("Please enter a whole number")
            continue
        if value < 0:
            print("Value cannot be negative")
            continue
        if  value < 0 or value > 100:
            print("again write grade")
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
                print("please write name")
                continue
            return value
