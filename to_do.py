datalist = {"tasks": []}

while True:
    choice = input("Enter your choice : \n1.Add 2.View 3.Exit : ")

    if choice == "1":
        name = input("Task Name: ")
        desc = input("Task Desc: ")
        status = input("Status (1/0): ") == "1"

        datalist["tasks"].append({
            "name": name,
            "desc": desc,
            "status": status
        })

    elif choice == "2":
        print(datalist)

    elif choice == "3":
        break

    else:
        print("Invalid Choice")