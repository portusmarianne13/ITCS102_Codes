# ==========================================
#       PYTHON LEARNING JOURNEY
# ==========================================

def main():
    name = input("What is Your Name? : ")
    age = input("what is your age : ")
    course = input("What is your course : ")
    print("Hello", name + "!" )
    print("You are", age, "years old.")
    print("and your are taking", course + "!")
    print("\nWelcome to a basic Python!")

    interest = input("\nAre you willing to explore Python Programming? (yes/no): ").lower()

    if interest == "yes":
        print("\nGreat! Let's start learning step by step.")
       
        while True:
            print("\n====================================")
            print("     MAIN MENU PYTHON FUNDAMENTALS")
            print("====================================")
            print("[1] Print Statements")
            print("[2] Variables")
            print("[3] Operators")
            print("[4] Conditional Statements")
            print("[5] Loops")
            print("[6] Lists")
            print("[7] Dictionaries")
            print("[8] Functions")
            print("[9] Exit")

            choice = input("\nChoose a lesson (1-9): ")

            if choice == "1":
                print_one()
            elif choice == "2":
                variables()
            elif choice == "3":
                operators()
            elif choice == "4":
                conditional_statements()
            elif choice == "5":
                loops()
            elif choice == "6":
                lists()
            elif choice == "7":
                dictionaries()
            elif choice == "8":
                functions()
            elif choice == "9":
                print("\n====================================")
                print("       THANK YOU FOR LEARNING!")
                print("====================================")
                print("Keep practicing and improving your skills.")
                print("Goodbye, Name!")
                break
            else:
                print("Invalid choice! Please select from 1 to 9.")
    else:
        print("\nThat's okay! You can start learning Python next time.")
        print("Thank you for visiting my Python Code, you can learn next time.")


def show_input(code):
    print("\n[EXAMPLE CODE]")
    print(code)
    print("\n[OUTPUT]")


def lesson_done():

    print("\nLesson activity finished!")
    print("Good job! Keep learning Python.")
    
    input("\nPress ENTER to return to the lesson menu...")


# ==========================================
#             PRINT STATEMENTS
# ==========================================

def print_one():
    while True:
        print("\n===== PRINT STATEMENTS =====")
        print("[1] What is print()?")
        print("[2] Basic Print Example")
        print("[3] Print with Variable")
        print("[4] Printing Numbers")
        print("[5] Try It Yourself")
        print("[6] Return to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_input('print("The print() function displays output on the screen.")')
            print("The print() function displays text, numbers,")
            print("or other information on the screen.")
            lesson_done()
        elif choice == "2":
            show_input('print("Hello, Programmer!")')
            print("Hello, Programmer!")
            print("\n[ACTIVITY]")
            message = input("Type your own message: ")
            print("[OUTPUT]", message)
            lesson_done()
        elif choice == "3":
            show_input('name = "Marianne"\nage = 18\nprint("Hello", name)\nprint("Age:", age)')
            name = "Marianne"
            age = 18
            print("Hello", name)
            print("Age:", age)
            print("\n[ACTIVITY]")
            message = input("Type your own message: ")
            print("[OUTPUT]", message)
            lesson_done()
        elif choice == "4":
            show_input("print(13)\nprint(23)\nprint(33)")
            print(13)
            print(23)
            print(33)
            print("\n[ACTIVITY]")
            message = input("Type your own message: ")
            print("[OUTPUT]", message)
            lesson_done()
        elif choice == "5":
            print("\n[YOUR TURN]")
            print('What will this code display?')
            print('print("I love Python!")')
            answer = input("\nYour answer: ")
            if answer.strip() == "I love Python!":
                print("Correct! Great job!")
            else:
                print('Not quite. The correct answer is "I love Python!"')
            lesson_done()
        elif choice == "6":
            print("\nReturning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1-6.")


# ==========================================
#                 VARIABLES
# ==========================================

def variables():
    while True:
        print("\n===== VARIABLES =====")
        print("[1] What is a Variable?")
        print("[2] Creating a Variable")
        print("[3] Different Data Types")
        print("[4] Changing Variable Values")
        print("[5] Try It Yourself")
        print("[6] Return to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_input('name = "Marianne"\nprint(name)')
            print("A variable is a name used to store data")
            print("that can be used in a program.")
            print("Output:")
            print("Marianne")
            lesson_done()
        elif choice == "2":
            show_input('name = "Marianne"\nage = 18\nprint(name)\nprint(age)')
            name = "Marianne"
            age = 18
            print(name)
            print(age)
            print("\n[ACTIVITY]")
            message = input("Type your own message: ")
            print("[OUTPUT]", message)
            lesson_done()
        elif choice == "3":
            show_input('name = "Marianne"\nage = 18\nheight = 5.1\nis_student = True')
            name = "Marianne"
            age = 18
            height = 5.1
            is_student = True
            print("Name:", name, "- String")
            print("Age:", age, "- Integer")
            print("Height:", height, "- Float")
            print("Student:", is_student, "- Boolean")
            print("\n[ACTIVITY]")
            message = input("Type your own message: ")
            print("[OUTPUT]", message)
            lesson_done()
        elif choice == "4":
            show_input('color = "Blue"\nprint(color)\ncolor = "Pink"\nprint(color)')
            color = "Blue"
            print("Original value:", color)
            color = "Pink"
            print("New value:", color)
            print("\n[ACTIVITY]")
            message = input("Type your own message: ")
            print("[OUTPUT]", message)
            lesson_done()
        elif choice == "5":
            print("\n[YOUR TURN]")
            print('What is the value of age?')
            print('age = 18')
            answer = input("\nYour answer: ")
            if answer.strip() == "18":
                print("Correct! A variable stores its assigned value.")
            else:
                print("The correct answer is 18.")
            lesson_done()
        elif choice == "6":
            print("\nReturning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1-6.")


# ==========================================
#                  OPERATORS
# ==========================================

def operators():
    while True:
        print("\n===== OPERATORS =====")
        print("[1] What are Operators?")
        print("[2] Arithmetic Operators")
        print("[3] Comparison Operators")
        print("[4] Assignment Operators")
        print("[5] Try It Yourself")
        print("[6] Return to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_input("a = 10\nb = 5\nprint(a + b)")
            print("Operators are symbols used to perform")
            print("calculations or compare values.")
            print("Output:", 10 + 5)
            lesson_done()
        elif choice == "2":
            show_input("a = 10\nb = 5\nprint(a + b)\nprint(a - b)\nprint(a * b)\nprint(a / b)")
            a = 10
            b = 5
            print("Addition:", a + b)
            print("Subtraction:", a - b)
            print("Multiplication:", a * b)
            print("Division:", a / b)
            print("Modulus:", a % b)
            lesson_done()
        elif choice == "3":
            show_input("a = 13\nb = 23\nprint(a > b)\nprint(a < b)\nprint(a == b)")
            a = 13
            b = 23
            print("Greater than:", a > b)
            print("Less than:", a < b)
            print("Equal to:", a == b)
            lesson_done()
        elif choice == "4":
            show_input("number = 10\nnumber += 5\nprint(number)")
            number = 10
            print("Original number:", number)
            number += 5
            print("New number:", number)
            print("\n[ACTIVITY]")
            message = input("Type your own message: ")
            print("[OUTPUT]", message)
            lesson_done()
        elif choice == "5":
            print("\n[YOUR TURN]")
            print("What is the answer?")
            print("number = 8 + 4")
            print("print(number)")
            answer = input("\nYour answer: ")
            if answer.strip() == "12":
                print("Correct! 8 + 4 equals 12.")
            else:
                print("The correct answer is 12.")
            lesson_done()
        elif choice == "6":
            print("\nReturning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1-6.")


# ==========================================
#          CONDITIONAL STATEMENTS
# ==========================================

def conditional_statements():
    while True:
        print("\n===== CONDITIONAL STATEMENTS =====")
        print("[1] What are Conditionals?")
        print("[2] If Statement")
        print("[3] If and Else")
        print("[4] If, Elif, and Else")
        print("[5] Try It Yourself")
        print("[6] Return to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_input('age = 18\nif age >= 18:\n    print("Adult")')
            print("Conditional statements help a program")
            print("make decisions based on conditions.")
            print("Output:")
            print("Adult")
            lesson_done()
        elif choice == "2":
            show_input('age = 18\nif age >= 18:\n    print("You are an adult.")')
            age = 18
            if age >= 18:
                print("You are an adult.")
                print("\n[ACTIVITY]")
            message = input("Type your own message: ")
            print("[OUTPUT]", message)
            lesson_done()
        elif choice == "3":
            show_input('grade = 80\nif grade >= 75:\n    print("Passed")\nelse:\n    print("Failed")')
            grade = 80
            if grade >= 75:
                print("Passed!")
            else:
                print("Failed!")
            lesson_done()
        elif choice == "4":
            show_input('grade = 90\nif grade >= 90:\n    print("Excellent")\nelif grade >= 75:\n    print("Passed")\nelse:\n    print("Failed")')
            grade = 90
            if grade >= 90:
                print("Excellent!")
            elif grade >= 75:
                print("Passed!")
            else:
                print("Failed!")
            lesson_done()
        elif choice == "5":
            print("\n[YOUR TURN]")
            print("If the grade is 85, what will the result be?")
            print("if grade >= 75:")
            print('    print("Passed")')
            print("else:")
            print('    print("Failed")')
            answer = input("\nYour answer: ").lower().strip()
            if answer == "passed":
                print("Correct! 85 is greater than or equal to 75.")
            else:
                print('The correct answer is "Passed".')
            lesson_done()
        elif choice == "6":
            print("\nReturning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1-6.")


# ==========================================
#                    LOOPS
# ==========================================

def loops():
    while True:
        print("\n===== LOOPS =====")
        print("[1] What are Loops?")
        print("[2] For Loop")
        print("[3] While Loop")
        print("[4] Counting Numbers")
        print("[5] Try It Yourself")
        print("[6] Return to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_input("for number in range(1, 4):\n    print(number)")
            print("Loops repeat a block of code.")
            print("They help avoid writing the same instruction")
            print("many times.")
            print("Output:")
            print("1\n2\n3")
            lesson_done()
        elif choice == "2":
            show_input("for number in range(1, 6):\n    print(number)")
            for number in range(1, 6):
                print(number)
            lesson_done()
        elif choice == "3":
            show_input("count = 1\nwhile count <= 5:\n    print(count)\n    count = count + 1")
            count = 1
            while count <= 5:
                print(count)
                count = count + 1
            lesson_done()
        elif choice == "4":
            show_input("for number in range(1, 11):\n    print(number)")
            for number in range(1, 11):
                print(number)
            lesson_done()
        elif choice == "5":
            print("\n[YOUR TURN]")
            print("How many times will this loop print Hello?")
            print("for number in range(3):")
            print('    print("Hello")')
            answer = input("\nYour answer: ")
            if answer.strip() == "3":
                print("Correct! The loop repeats 3 times.")
            else:
                print("The correct answer is 3 times.")
            lesson_done()
        elif choice == "6":
            print("\nReturning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1-6.")


# ==========================================
#                    LISTS
# ==========================================

def lists():
    while True:
        print("\n===== LISTS =====")
        print("[1] What is a List?")
        print("[2] Creating a List")
        print("[3] Accessing List Items")
        print("[4] Adding Items")
        print("[5] Removing Items")
        print("[6] Try It Yourself")
        print("[7] Return to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_input('fruits = ["Apple", "Banana", "Mango"]\nprint(fruits)')
            print("A list stores multiple values in one variable.")
            print("Output:")
            print(["Apple", "Banana", "Mango"])
            lesson_done()
        elif choice == "2":
            show_input('fruits = ["Apple", "Banana", "Mango"]\nprint(fruits)')
            fruits = ["Apple", "Banana", "Mango"]
            print("Fruits:", fruits)
            lesson_done()
        elif choice == "3":
            show_input('fruits = ["Apple", "Banana", "Mango"]\nprint(fruits[0])')
            fruits = ["Apple", "Banana", "Mango"]
            print("First fruit:", fruits[0])
            print("Second fruit:", fruits[1])
            print("Third fruit:", fruits[2])
            lesson_done()
        elif choice == "4":
            show_input('fruits = ["Apple", "Banana"]\nfruits.append("Mango")\nprint(fruits)')
            fruits = ["Apple", "Banana"]
            fruits.append("Mango")
            print("Updated list:", fruits)
            lesson_done()
        elif choice == "5":
            show_input('fruits = ["Apple", "Banana", "Mango"]\nfruits.remove("Banana")\nprint(fruits)')
            fruits = ["Apple", "Banana", "Mango"]
            fruits.remove("Banana")
            print("Updated list:", fruits)
            lesson_done()
        elif choice == "6":
            print("\n[YOUR TURN]")
            print('What is the first item in this list?')
            print('colors = ["Red", "Blue", "Green"]')
            answer = input("\nYour answer: ").lower().strip()
            if answer == "red":
                print("Correct! The first item is Red.")
            else:
                print("The correct answer is Red.")
            lesson_done()
        elif choice == "7":
            print("\nReturning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1-7.")


# ==========================================
#                DICTIONARIES
# ==========================================

def dictionaries():
    while True:
        print("\n===== DICTIONARIES =====")
        print("[1] What is a Dictionary?")
        print("[2] Creating a Dictionary")
        print("[3] Accessing Dictionary Items")
        print("[4] Adding Items")
        print("[5] Changing Values")
        print("[6] Try It Yourself")
        print("[7] Return to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_input('student = {"name": "Marianne", "age": 18}\nprint(student["name"])')
            print("A dictionary stores information in key-value pairs.")
            print("Each key is connected to a value.")
            print("Output:")
            print("Marianne")
            lesson_done()
        elif choice == "2":
            show_input('student = {"name": "Marianne", "age": 18}\nprint(student)')
            student = {"name": "Marianne", "age": 18}
            print("Student Information:", student)
            lesson_done()
        elif choice == "3":
            show_input('student = {"name": "Marianne", "age": 18}\nprint(student["name"])')
            student = {"name": "Marianne", "age": 18}
            print("Name:", student["name"])
            print("Age:", student["age"])
            lesson_done()
        elif choice == "4":
            show_input('student = {"name": "Marianne"}\nstudent["course"] = "BSIT"\nprint(student)')
            student = {"name": "Marianne"}
            student["course"] = "BSIT"
            print("Updated information:", student)
            lesson_done()
        elif choice == "5":
            show_input('student = {"name": "Marianne", "age": 17}\nstudent["age"] = 18\nprint(student)')
            student = {"name": "Marianne", "age": 17}
            print("Original information:", student)
            student["age"] = 18
            print("New information:", student)
            lesson_done()
        elif choice == "6":
            print("\n[YOUR TURN]")
            print('What is the value connected to the key "course"?')
            print('student = {"course": "BSIT"}')
            answer = input("\nYour answer: ").upper().strip()
            if answer == "BSIT":
                print("Correct! BSIT is the value of the course key.")
            else:
                print("The correct answer is BSIT.")
            lesson_done()
        elif choice == "7":
            print("\nReturning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1-7.")


# ==========================================
#                  FUNCTIONS
# ==========================================

def functions():
    while True:
        print("\n===== FUNCTIONS =====")
        print("[1] What is a Function?")
        print("[2] Creating a Function")
        print("[3] Function with Parameters")
        print("[4] Function with Return")
        print("[5] Try It Yourself")
        print("[6] Return to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_input('def greet():\n    print("Hello!")\ngreet()')
            print("A function is a reusable block of code")
            print("that performs a specific task.")
            print("Output:")
            print("Hello!")
            lesson_done()
        elif choice == "2":
            show_input('def greet():\n    print("Hello!")\ngreet()')
            def greet():
                print("Hello! Welcome to Python.")
            greet()
            lesson_done()
        elif choice == "3":
            show_input('def greet(name):\n    print("Hello", name)\ngreet("John")')
            def greet(name):
                print("Hello", name)
            greet("John")
            lesson_done()
        elif choice == "4":
            show_input("def add(a, b):\n    return a + b\nprint(add(5, 3))")
            def add(a, b):
                return a + b
            print("The answer is:", add(5, 3))
            lesson_done()
        elif choice == "5":
            print("\n[YOUR TURN]")
            print("What will this function display?")
            print('def welcome():')
            print('    print("Welcome!")')
            print("welcome()")
            answer = input("\nYour answer: ").lower().strip()
            if answer == "welcome!":
                print("Correct! The function displays Welcome!")
            else:
                print('The correct answer is "Welcome!".')
            lesson_done()
        elif choice == "6":
            print("\nReturning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1-6.")


main()
