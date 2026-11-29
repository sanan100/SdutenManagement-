from students import *
import msvcrt
import os
def menu():
    options = [
        "Add Student",
        "Remove Student",
        "Find Student",
        "Show Students",
        "Update Student",
        "Exit"
    ]

    selected = 0

    while True:
        os.system("cls")

        print("====== MENU ======\n")

        for i, option in enumerate(options):
            if i == selected:
                print(">", i + 1, option)
            else:
                print(" ", i + 1, option)

        key = msvcrt.getch()

        if key in (b'\xe0', b'\x00'):
            key = msvcrt.getch()

            if key == b'H':
                selected = (selected - 1) % len(options)

            elif key == b'P':
                selected = (selected + 1) % len(options)

        elif key == b'\r':
            return selected


def app():
    while True:
        choice = menu()

        if choice == 0:
           addStudent()
        elif choice == 1:
            removeStudent()
        elif choice == 2:
            findStudent()
        elif choice == 3:
             showStudent()
        elif choice == 4:
             updateStudent()
        elif choice == 5:
            break
        input("\nIf you want continue please click ENTER...")

app()