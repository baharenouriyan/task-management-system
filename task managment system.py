# : Project Description — Task Management System
#:dart: Goal
#Build a simple Task Management System using Python to practice:
#Lists
#While loops
#Conditional statements (if / elif / else)
#User input handling
# Problem Statement
#Write a Python program that allows the user to manage a list of tasks.
#The program should be able to:
#Add a Task
#Ask the user to enter a task name
#Add the task to the task list
#Remove a Task
#Ask the user to enter the task name
#If the task exists, remove it from the list
#If the task does not exist, display an error message
#Show All Tasks
#Display all saved tasks
#If there are no tasks, show a suitable message
#User Menu
#Show a menu with options:
#Add task
#Remove task
#Show tasks
#Exit program
#Keep showing the menu until the user chooses to exit
#Exit
#When the user selects the exit option, the program should stop running
#🛠 Constraints
#The program must run in a loop until the user chooses to exit
#No functions are required (loop-based implementation)
#Tasks should be stored in a list
#:bulb: Notes
#This project is designed as a beginner-friendly exercise to strengthen understanding of program flow and logic before using functions.

#1 یک لیست خالی برای وظایف بساز
#2  منو به کاربر نشان بده
#3 برنامه داخل یک حلقه while اجرا شود
#تا وقتی کاربر خروج را انتخاب نکرده
#4 اگر کاربر «افزودن» را انتخاب کرد
#نام وظیفه را بگیر
#به لیست اضافه کن
#5 اگر کاربر «حذف» را انتخاب کرد
#نام وظیفه را بگیر
#اگر در لیست بود → حذف کن
#اگر نبود → پیام خطا بده
#6 اگر کاربر «نمایش» را انتخاب کرد
#همه وظایف را چاپ کن
#اگر لیست خالی بود → پیام بده
#7 اگر کاربر «خروج» را انتخاب کرد
#حلقه را متوقف کن (break)



tasks=[]
while True:
    print("\n-----Task Managment System-----")
    print("1 : add task :")
    print("2 : remove task :")
    print("3 : show task :")
    print("4 : Exite:")
    choice=input("enter number:")
    if choice=="1":
        taskk=input("eneter the task:")
        tasks.append(taskk)
    elif choice=="2":
        taskk=input("enter number the removed: ")
        if taskk in tasks:
            tasks.remove(taskk)
            print("task removed")
        else:
            print("not found")
    elif choice==3:
        if not tasks:
            print("not found")
        else:
            for i in tasks:
                print("_",i)
    elif choice=="4":
        print("goodbye")
        break
    else:
        print("Invalid choice .pleas try again")

