import os
import json
from datetime import datetime
FILENAME = "tasks.txt"
tasks = []



def loadtasks():
    "Load tasks from a file into the tasks list"
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            try:
                data = json.load(f)
                if isinstance(data,list):
                    tasks.clear()
                    tasks.extend(data)
                    sorttasks()
            except json.JSONDecodeError:
                print("Warning: tasks file is corrupted or empty, starting fresh.")

def savetasks():
    "Save tasks from the list to a file"
    sorttasks()
    with open(FILENAME, "w") as f:
        json.dump(tasks,f,indent=2)

def sorttasks():
    "Sort the tasks by completed then deadline"
    tasks.sort(key=lambda t: (t["done"],datetime.strptime(t["deadline"],"%m/%d/%Y")))

def showtasks():
    "Show list of tasks with option to return to menu--to be called from the menu"
    listtasks()
    print("\nPress any key to return to menu")
    back = input()

def listtasks():
    "Print task list and continue function"
    if tasks:
        print("--TASK LIST--")
        for i, task in enumerate(tasks, start=1):
            if task["done"]:
                status = "[DONE]"
            else:
                status = "DUE: " + task["deadline"]
            print(f"{i}. {task['title']} {status}")
    else:
        print("You have no tasks")

def addtask():
    "Add a task to the list--to be called from the menu"
    taskinput = ""
    cont = True
    print("Add task or type Q to go back")
    while cont:
        taskinput = input()
        if(taskinput.lower() == "q"):
            cont = False
        else:
            print("What is the deadline in mm/dd/yyyy format")
            invalid = True
            while invalid:
                try:
                    deadline = input()
                    date_object = datetime.strptime(deadline, "%m/%d/%Y").date()
                    invalid = False
                except:
                    print("Invalid date, please use mm/dd/yyyy format")
            tasks.append({"title":taskinput, "done":False, "deadline":deadline})
            savetasks()
            print(f"{taskinput} added to list\nAdd task or type Q to go back")

def modifytask(message,submenufunction):
    "Do generic work of select task submenus and call specific funcion--to be called from menu"
    taskinput = ""
    tasknum = 0
    while(taskinput.lower() != "q"):
        listtasks()
        print(f"Select a task number to {message} or press Q to go back")
        taskinput = input()

        if(taskinput.lower() != "q"):
            try:
                tasknum = int(taskinput) - 1
                _ = tasks[tasknum]
            except ValueError:
                #not an int
                print("ERROR: input a number or Q")
            except IndexError:
                #index out of bounds
                print(f"ERROR: no task {str(tasknum+1)} exists")
            except:
                #something else went wrong
                print("ERROR: something went wrong, please try again")
            else:
                submenufunction(tasknum)    

def completetask(tasknum):
    "Mark a task as complete--to be called from modifytask"
    #check to see if task is done already
    if(not tasks[tasknum]["done"]):
        tasks[tasknum]["done"] = True
    else:
        print(f"Task {str(tasknum + 1)} is already marked as complete")
        print("Would you like to mark it as incomplete? Y/N")
        if(input().lower() == "y"):
            tasks[tasknum]["done"] = False
    savetasks()

def deletetask(tasknum):
    "Mark a task to be deleted--to be called from modifytask"
    #confirm deletion
    print(f"Are you sure you want to delete task {str(tasknum+1)}: {tasks[tasknum]['title']}?  Y/N")
    if(input().lower() == "y"):
        tasks.pop(tasknum)
        savetasks()

def edittask(tasknum):
    "Edit a task--to be called from modifytask"
    submenucontinue = True 
    while(submenucontinue):
        print(f"{tasks[tasknum]['title']} {tasks[tasknum]['deadline']}")
        print("What would you like to edit?\n1. Title\n2. Deadline\n9. Go back")
        submenuinput = input()
        match submenuinput:
            case "1":
                #edit title
                print("What is the new title?")
                tasks[tasknum]["title"] = input()
                savetasks()
            case "2":
                #edit deadline
                print("What is the new deadline in mm/dd/yyyy format")
                invalid = True
                while invalid:
                    try:
                        deadline = input()
                        date_object = datetime.strptime(deadline, "%m/%d/%Y").date()
                        invalid = False
                    except:
                        print("Invalid date, please use mm/dd/yyyy format")
                tasks[tasknum]["deadline"] = deadline
                savetasks()
            case "9":
                #go back
                submenucontinue = False
            case _:
                #invalid selection
                print("invalid selection")    


menuactions = {
    "1": ("Add task", "add a task", addtask),
    "2": ("View tasks", "view task list", showtasks),
    "3": ("Mark task as complete", "mark as complete", completetask),
    "4": ("Delete task", "delete from list",deletetask),
    "5": ("Edit task", "edit", edittask),
    "9": ("Quit","Goodbye",savetasks)
}

def menu():
    "shows the main menu"
    selection = "0"
    while(selection != "9"):
        #print the menu
        for key, (menu_text,_,_) in menuactions.items():
            print(f"{key}. {menu_text}")
        selection = input()
        try:
            #validate selection
            _, message, func = menuactions[selection]
        except:
            print("Invalid selection, please try again")

        match selection:
            case "1":
                #add task
                addtask()
            case "2":
                #view tasks
                showtasks()
            case "3":
                #mark complete
                modifytask(message,func)
            case "4":
                #delete task
                modifytask(message,func)
            case "5":
                #edit task
                modifytask(message,func)
            case "9":
                #quit program
                print(message)
                

loadtasks()
menu()