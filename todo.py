'''
Create a to do list:
Add, Read, Update and Delete items in list

Tools:
    - List
    - While loop
    - If conditions

options:
    Add:
        - append to list
    Read:
        - print the list
    Update
        - select an option
        - option needs to be visible 
        - user add new/edit the text
    Delete:
        - pop/remove
        - user selects option to delete 
    Exit:
        - End program
'''

list_items = []

while True:

    # Options
    print("Options:")
    print("1) Add to list")
    print("2) Read list")
    print("3) Update list")
    print("4) Delete item from list")
    print("5) Exit program")

    selected_option = int(input("Select an option between 1-5: "))
    
    # Add
    if selected_option == 1:
        # User input
        user_input = input("Add item to list: ")
        list_items.append(user_input) # Append to list

    # Read
    elif selected_option == 2:
        for item in list_items: # loops through list and prints everything in list
            print(item)
        
    # Update
    elif selected_option == 3: # User need to select numbered item and able to update it
        for i, item in enumerate(list_items, start=1):
            print(f"{i}: {item}")

        user_input = int(input("Select an item number you want to update: "))
        new_text = input("Enter new text: ")

        list_items[user_input - 1] = new_text

    # Delete
    elif selected_option == 4: # User select number item to delete
        for i, item in enumerate(list_items, start=1):
            print(f"{i}: {item}")

        user_input = int(input("Select an item number you want to delete: "))
        list_items.pop(user_input - 1)
        
    # Exit 
    elif selected_option == 5:
        print("Exiting program")
        break

