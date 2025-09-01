Task=[]

print("welcome to my to do list app")
print("1.vieuw task")
print("2.add a task")
print("3.remove a task")
print("4.exit")

while True:
    use=input("please choose your task(1-4):")

    if use=="1":
        if len(Task)==0:
            print("your list is empty")
        else:
            for i in Task:
                print(i)

    if use=="2":
        non=input("pleas add a Task:")
        Task.append(non)
        print("Your task has been added.")

    if use=="3":
        oui=input("please enter the task you want to remove:")
        if oui not in Task:
            print("item not found")
        else:
            Task.remove(oui)
            print("Your task has sucsesfully been removed")

    if use=="4":
        print("good bye")
        break


