# Create tuple to store ranked items

list = ["pizza", "cabbage", "broccoli", "cake"]

# Functions

def print_list():
  print("\nRANK LIST")
  if list == []:
    print("No Items in the Rank List")
  else:
    for n in range(len(list)):
      print(f"{n + 1}: {list[n]}")

def add_item_to_end():
  # Input
  new_item = input("\nEnter item: ")

  # Process
  if new_item in list:
    print(f"{new_item} already is being ranked!")
  else:
    list.append(new_item)
    # Output
    print_list()

def remove_chosen_item():
  print("\nREMOVE AT POSITION")
  # Input
  remove_item = int(input("\nPosition to remove: ")) - 1

  # Process
  list.pop(remove_item)

  # Output
  print_list()

def remove_last_item():
  print("\nREMOVE LAST ITEM")
  if list == []:
    print("No items to remove")
  else: 
    list.pop()
    # Output
    print_list()

def add_chosen_item():
  print("\nINSERT ITEM")
  index = int(input("Insert Position: ")) - 1
  new_item = input("Item to Insert: ")
  if new_item in list:
    print(f"{new_item} is already being ranked!")
  else:
    list.insert(index, new_item)
    print_list()

def move_to_position():
  print("\nMOVE TO POSITION")
  # Input
  original = int(input("Move Item from: ")) - 1
  new = int(input("Move Item to: ")) - 1
  # Output
  original_item = list[original]
  list.pop(original)
  list.insert(new, original_item)
  # Process
  print_list()

def edit_item():
  # Input
  index = int(input("Enter position: ")) - 1
  new_item = (input("Replace with: "))
  # Process
  list[index] = new_item
  # Output
  print_list()

# Main Program Loop 
loop = True
while loop:
  # Print Main Menu
  print("\n*** MAIN MENU ***")
  print("1: Print List")
  print("2: Add Item to End")
  print("3: Remove Last Item")
  print("4: Insert at Position")
  print("5: Remove at Position")
  print("6: Move to Position")
  print("7: Edit Item")
  print("8: Exit")

  # Get Menu Selection from User
  selection = input("Enter Option # (1-8): ")

  # Take Action Based on Menu Selection  
  if selection == "1":
    print_list()
  elif selection == "2":
    add_item_to_end()
  elif selection == "3":
    remove_last_item()
  elif selection == "4":
    add_chosen_item()
  elif selection == "5":
    remove_chosen_item()
  elif selection == "6":
    move_to_position()
  elif selection == "7":
    edit_item()
  elif selection == "8":
    print("\nEXIT")
    loop=False