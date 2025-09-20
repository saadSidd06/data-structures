import math
import random

# Store Nicknames
nicknames = ['Crusher', 'the Scientist', 'Twinkle-toes', 'the Coder', 'the Jester', 'the Sloth', 'Quick-Silver']

# Get Nickname
first_name = input("Provide a first name: ")
last_name = input("Provide a last name: ")

# Process data
final_name = first_name + " '" + nicknames[random.randrange(0, int(len(nicknames)))] + "' "+ last_name

# Output
print(f"Your given nickname is {final_name}.")

# Main Functions
def change_name(): 
    print("\nCHANGE NAME")
    # Get Nickname
    new_first_name = input("Please enter first name: ")
    new_last_name = input("Please enter last name: ")

    # Process data
    new_name = new_first_name + " '" + nicknames[random.randrange(0, int(len(nicknames)))] + "' "+ new_last_name

    # Output
    print(f"Name has been changed to {new_name}.")
    return new_first_name, new_last_name

def random_nickname():
    print("\nRANDOM NICKNAME")
    print(first_name + " '" + nicknames[random.randrange(0, int(len(nicknames)))] + "' "+ last_name)

def all_nicknames():
  print("\nDISPLAY ALL NICKNAMES")
  n = 0
  for n in range(0, len(nicknames)):
    print(first_name + " '" + nicknames[n] + "' "+ last_name)
    n = n + 1

def add_nickname():
  print("\nADD A NICKNAME")
  new_nickname = input("Add a nickname: ")

  if new_nickname in nicknames:
    print(f"'{new_nickname}' is already in the nickname list.")
  else: 
    nicknames.append(new_nickname)
    print(f"{new_nickname} added to the nickname list.")

def remove_nickname():
  print("\nREMOVE A NICKNAME")
  remove_nickname = input("Remove a nickname: ")

  if remove_nickname in nicknames:
    nicknames.remove(remove_nickname)
    print(f"{remove_nickname} removed from the nickname list")
  else: 
    print(f"{remove_nickname} was not found in the nickname list.")


# Main Program Loop 
loop = True
while loop:
  # Print Main Menu
  print("\nNICKNAME GENERATOR")
  print("MAIN MENU (" + first_name + " " + last_name + ")")
  print("1: Change Name")
  print("2: Display a Random Nickname")
  print("3: Display all Nicknames")
  print("4: Add a Nickname")
  print("5: Remove a Nickname")
  print("6: EXIT")

  # Get Menu Selection from User
  selection = input("Enter Selection (1-6): ")

  # Take Action Based on Menu Selection  
  if selection == "1":
    new_name = change_name()
    new_first_name = new_name[0]
    new_last_name = new_name[1]
    print(f"New names are {new_first_name} and {new_last_name}")
    first_name = new_first_name
    last_name = new_last_name
  elif selection == "2":
    random_nickname()
  elif selection == "3":
    all_nicknames()
  elif selection == "4":
    add_nickname()
  elif selection == "5":
    remove_nickname()
  elif selection == "6":
    print("EXIT")
    loop = False