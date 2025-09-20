# Investment Accounts Assignment

import random

def create_investments():
  money = []
  for i in range(20):
    money.append(random.randrange(1, 5000))
  return money

investments = create_investments()

# MAIN FUNCTIONS
def print_accounts():
    print("\nACCOUNT BALANCES")
    n = 0
    while n < len(investments):
      print(f"Account {n + 1}: ${investments[n]}")
      n = n + 1

def deposit():

    # Input
    print("\nDEPOSIT")
    account = int(input("Enter account #: "))
    amount = input("Enter amount to deposit: $")
    print(f"Account {account} Previous Balance: ${investments[account - 1]}")

    # Process
    if int(amount) > 0:
        investments[account - 1] = int(investments[account - 1]) + int(amount)

        # Output
        print(f"Account {account} New Balance: ${investments[account - 1]}")

    else:
        print("Value must be above zero!")

def withdrawl():
   
    # Input
    print("\nWITHDRAWL")
    account = int(input("Enter account #: "))
    amount = int(input("Enter amount to withdraw: $"))
    print(f"Account {account} Previous Balance: ${investments[account - 1]}")

    # Process
    if investments[account - 1] >= amount:
       investments[account - 1] = investments[account - 1] - amount
    else: 
       print("Sorry, insufficient funds.")

    # Output
    print(f"Account {account} New Balance: ${investments[account - 1]}")

def count_under_2000():
   print("\nCOUNT UNDER $2000")
   total = 0
   for n in range(len(investments)):
        if investments[n] < 2000:
            print(f"Account {n + 1}: ${investments[n]}")
            total = total + 1
   print(f"Accounts with less than $2000 : {total}")

def generous_donor():
  print("\nGENEROUS DONOR")
  total = 0
  for n in range(len(investments)):
    if investments[n] < int(2000):
      print(f"Account {n + 1} Previous Balance: ${investments[n]}")
      investments[n] = int(investments[n]) + int(500)
      print(f"Account {n + 1} New Balance: ${investments[n]}")
      total = total + 1
  print(f"Accounts that recieved a generous donation: {total}")
  print(f"Total money donated: ${total * 500}")

def hacker_attack():
   print("\nHACKER ATTACK")
   sumtaken = 0
   for n in range(len(investments)):
      taken = investments[n] * 0.05
      investments[n] = investments[n] - taken
      sumtaken += taken
   print(f"Total stolen is {sumtaken}")

# Python Menu Loop

# Main Program Loop 
loop = True
while loop:
  # Print Main Menu
  print("\nINVESTMENTS ACCOUNTS MAIN MENU")
  print("1: Print Accounts")
  print("2: Deposit")
  print("3: Withdrawl")
  print("4: Count Under $2000")
  print("5: Generous Donor")
  print("6: Hacker Attack")
  print("7: EXIT")

  # Get Menu Selection from User
  selection = input("Enter Selection (1-7): ")

  # Take Action Based on Menu Selection  
  if selection == "1":
    print_accounts()
  elif selection == "2":
    deposit()
  elif selection == "3":
    withdrawl()
  elif selection == "4":
    count_under_2000()
  elif selection == "5":
    generous_donor()
  elif selection == "6":
    hacker_attack()
  elif selection == "7":
    print("EXIT")
    loop = False


#    for account in accounts:
#       taken = account * 0.05
#       account = account - taken
#       sumtaken += taken