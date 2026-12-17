'''
Create a to do list:
Add, Read, Update and Delete items in list

Changes/updates:
    - Function for each condition
    - Error handling
'''

def add_text(items):
    # Adding new item to list
    user_input = input("Add item to list: ").strip()
    if user_input:
        items.append(user_input)
        print(f'"{user_input}" added')
    else:
        print("Nothing added (empty input)")


def read_list(items):
    # Display all items in list
    if not items:
        print("The list is empty")
        return 
    
    print("\n!!!! To-Do List !!!!")
    for i, item in enumerate(items, start=1):
        print(f"{i}. {item}") 
    print()


def update_text(items):
    # Updating existing item by number
    if not items:
        print("The list is empty. Nothing to update.")
        return

    read_list(items) # shows the list

    print("")
    try:
        choice = int(input("Select a item number to update: "))
        if 1 <= choice <= len(items):
            new_text = input("Enter new text: ").strip()
            if new_text: # if true 
                old = items[choice - 1]
                items[choice - 1] = new_text
                print(f'"Updated {old}" to "{new_text}"')
            else:
                print("Update cancelled (empty text).")
        else:
            print("Invalid item number.")
    except ValueError:
        print("Please select a valid number from list.")


def delete_text(items):
    # Delete item by number
    if not items: # if false
        print("The list is empty. Nothing to delete.")
        return

    read_list(items) # shows current list

    try:
        choice = int(input("Select a item number to delete: "))
        if 1 <= choice <= len(items):
            removed = items.pop(choice - 1)
            print(f'"{removed}" deleted.')
        else:
            print("Invalid item number.")
    except ValueError:
        print("Please select a valid number from list.")


def main():
    list_items = []

    while True:

        # Options
        print("Options:")
        print("1) Add to list")
        print("2) Read list")
        print("3) Update list")
        print("4) Delete item from list")
        print("5) Exit program")

        try:
            selected_option = int(input("Select an option between 1-5: "))
        except ValueError:
            print("Please enter a number between 1 and 5.")
            continue

        # Add
        if selected_option == 1:
            add_text(list_items)
        
        # Read
        elif selected_option == 2: 
            read_list(list_items)
            
        # Update
        elif selected_option == 3:
            update_text(list_items)

        # Delete
        elif selected_option == 4:
            delete_text(list_items)
        
        # Exit 
        elif selected_option == 5:
            print("Exiting program")
            break

if __name__ == "__main__":
    main()
