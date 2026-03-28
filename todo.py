#Add a task
def add():
 while True: 
    print("========== New task ==========")
    todo = input("What's your task? (or 'x' to stop adding): ") #Ask for task and option to exit adding task
    print("     -------------------      ")
    if todo.lower() == "x":
       print("Done adding tasks")
       break
    if todo.strip() == "":
       print("Task cannot be empty")
       continue
    with open("list.txt", "a") as file:
        file.write(f"{todo}\n")
    print("Task added successful")
    

    
#View tasks
def view_task():
 while True:
    print("========== Your tasks ==========") #Show tasks been added
    with open("list.txt", "r") as file:
       tasks = file.readlines()
    
    if not tasks:
       print("No tasks available.")
       break
    for i, task in enumerate(tasks, start=1):
       print(f"{i}. {task.strip()}")

    tasks = input("Enter x to exit to menu: ") #Provide an option to exit after viewing tasks
    if tasks.lower() == "x":
       break



#Delete a task
    #shows the tasks first
def delete_task():
    print("========== These are your tasks ==========")
    with open("list.txt", "r") as file:
        tasks = file.readlines()
    if not tasks:
       print("No task to delete.")
       return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task.strip()}")
       
    try:
        num = int(input("Enter task number to delete: "))
        tasks.pop(num - 1)

    #Choose what task to delete using number and delete them
        with open("list.txt", "w") as file:
           for task in tasks:
            if task.strip() != num:
                file.write(task)
        print("Task Deleted.")
    except (ValueError, IndexError):
       print("Invalid number")
    
while True:
  print("===============    Welcome    ===============")   
  print("1. Add a Task?")
  print("2. View tasks")
  print("3. Delete task")
  print("4. Quit")
  
  choice = input("What's your choice? ")

  if choice == "1":
     add()
  elif choice == "2":
     view_task()
  elif choice == "3":
     delete_task()
  elif choice == "4":
     print("Goodbye")
     break
  else:
     print("Invalid choice")
