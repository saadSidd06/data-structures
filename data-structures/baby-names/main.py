# BABY NAMES DATA ASSIGNMENT START CODE

import json


def main():
    # Load Baby Data from File
    file = open("baby-names-data.json")
    baby_data = json.load(file)
    file.close()

    # Main Menu
    loop = True
    while loop:
        selection = getMenuSelection()

        if selection == "1":
            displayAll(baby_data)
        elif selection == "2":
            searchGender(baby_data)
        elif selection == "3":
            searchRank(baby_data)
        elif selection == "4":
            searchStartLetter(baby_data)
        elif selection == "5":
            searchNameLength(baby_data)
        elif selection == "6":
            print("\nGOODBYE!\n")
            loop = False


def getMenuSelection():
    # Print Menu & Return User Selection
    print("\n*** BABY DATA - MAIN MENU ***")
    print("* 1: Display All")
    print("* 2: Search by Gender")
    print("* 3: Search by Rank")
    print("* 4: Search by Starting Letter")
    print("* 5: Search by Name Length")
    print("* 6: Exit")

    return input("* Enter Option #: ")


def displayAll(baby_data):
    print("\nDISPLAY ALL")
    # Display All Baby Data
    for baby_list in baby_data:
        printName(baby_list)

def searchGender(baby_data):
    print("\nSEARCH BY GENDER")
    # Choose a gender
    gender_search = input("Enter a gender (Boy/Girl): ")
    # Enter gender_search is either "Boy" or "Girl"
    if gender_search == "Boy" or gender_search == "Girl":
        # Dislay All Baby Names based on Gender
        for baby_list in baby_data:
            if gender_search in baby_list['gender']:
                printName(baby_list)
    else:
        print("\nIncompatible gender entered.")

        
def searchRank(baby_data):
    print("\nSEARCH BY RANK")
    # Choose max/min ranks, create variable to store total
    min_rank = int(input("Enter a minimun rank: "))
    max_rank = int(input("Enter a maximum rank: "))
    n = 0
    print("")
    # Display All Baby Names based on Rank
    for baby_list in baby_data:
        if baby_list['rank'] >= min_rank and baby_list['rank'] <= max_rank:
            printName(baby_list)
            n = n + 1
    # Print total
    print(f"\nNumber of names found: {n}")

def searchStartLetter(baby_data):
    # Insert User Item into a Position
    print("\nSEARCH BY START LETTER")
    # Choose a letter, create variable to store total
    letter = input("Enter a starting letter: ")
    n = 0
    # Store the current name
    for baby_list in baby_data:
        name = baby_list['name']
        # If first letter of 'name' == 'letter':
        if name[0] == letter:
            printName(baby_list)
            n = n + 1
    # Print total
    print(f"\nNumber of names found: {n}")


def searchNameLength(baby_data):
    # Remove item from position
    print("\nSEARCH BY NAME LENGTH")
    # Choose a name length, create a variable to store total
    length = int(input("Enter a name length: "))
    n = 0
    # Create a variable to store the name
    for baby_list in baby_data:
        name = baby_list['name']
        # If the length of 'name' == 'length':
        if len(name) == length:
            printName(baby_list)
            n = n + 1
    # Print total
    print(f"\nNumber of names found: {n}")

def printName(baby_list):
    print(f"{baby_list['name']} (Rank: {baby_list['rank']}, Gender: {baby_list['rank']})")

# Invoke main to begin program
main()
