# ● **Shopping List Application**     
# Write a Python program to create a shopping list. The program should allow the user to:
# 1. Add items to the list.
# 2. Remove items from the list.
# 3. View all items in the list.
# 4. Exit

shoppinglist = []

while True:
    print("1. Add items to the list.")
    print("2. Remove items from the list.")
    print("3. View all items in the list.")
    print("4. Exit")

    choice = (input("Enter your choice: "))

    if choice == "1":
        while True:
            item = input("Enter a item: ")
            if item != "q":
                shoppinglist.append(item)
            else:
                break

    elif choice == "2":
        while True:
            x = 0
            if len(shoppinglist) != 0:
                del shoppinglist[x]
                x += 1
            else:
                break 

    elif choice == "3":
        if len(shoppinglist) != 0:
            print(shoppinglist)
        else:
            print("List is Empty")
    
    elif choice == "4":
        break
