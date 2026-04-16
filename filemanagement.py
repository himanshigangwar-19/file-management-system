import os

while True:
    print("\n1. Create File")
    print("2. Write File")
    print("3. Read File")
    print("4. Delete File")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter file name: ")
        open(name, "w")
        print("File created")

    elif choice == "2":
        name = input("Enter file name: ")
        data = input("Enter data: ")
        f = open(name, "w")
        f.write(data)
        f.close()
        print("Data written")

    elif choice == "3":
        name = input("Enter file name: ")
        try:
            f = open(name, "r")
            print(f.read())
            f.close()
        except:
            print("File not found")

    elif choice == "4":
        name = input("Enter file name: ")
        if os.path.exists(name):
            os.remove(name)
            print("File deleted")
        else:
            print("File not found")

    elif choice == "5":
        break

    else:
        print("Wrong choice")