import random
import os
accRun = True
logIn = False
savingsBal = float(0)
savingsRun = True
hasSavings = False

print("Welcome to RiverBank, an online banking app.")

while accRun:
    accCreate = str(input("Would you like to create an account? (Y/N) "))
    if accCreate.upper() == 'Y':
        getuser = str(input("What would you like your username to be? "))
        getpass = str(input("What would you like your password to be? "))
        print("Successfully created an account.\n")
        accRun = False
        accNum = random.randint(1000, 9999)
        balance = float(0)
    elif accCreate.upper() == 'N':
        print("Okay, thank you for coming.")
    else:
        print("Invalid")

accRun1 = True
attempts = 2

print("LOGIN:")

while accRun1:
    logUser = str(input("What is your username?"))
    logPass = str(input("What is your password?"))
    if logUser == getuser and logPass == getpass:
        print(f"Successfully logged in, welcome back {getuser}\n")
        accRun1 = False
        logIn = True
    elif attempts == 0:
        print("You have been locked out")
        exit()
    else:
        attempts -= 1
        print(f"Invalid username/password, {attempts+1} attempts remaining.")

accRun2 = True
transactions = list()

while accRun2:
    try:
        choice = str(input("What would you like to see?\n1¦ View Account Details\n2¦ View Balance\n3¦ Withdraw/Deposit\n4¦ View Transactions\n5¦ Savings Account\n6¦ Exit\n"))
    except ValueError:
        choice = "10"
    if choice == "1":
        print(f"\nUsername: {getuser}\nPassword: {getpass}\nAccount Number: {accNum}\n")
    elif choice == "2":
        print(f"\nYou have £{round(balance, 2)} remaining in your bank.\n")
    elif choice == "3":
        choice2 = str(input("\nWould you like to Withdraw or Deposit? (W/D) "))
        if choice2.upper() == "W":
            try:
                withdrawMoney = round(float(input("How much money would you like to withdraw? (2 decimal places) ")), 2)
            except ValueError:
                withdrawMoney = 100000000
            if balance >= withdrawMoney:
                balance -= withdrawMoney
                transactions.append(f"-£{withdrawMoney}")
                print(f"Successfully withdrawed £{withdrawMoney}\n")
            else:
                print("Insufficient Funds\n")
        elif choice2.upper() == "D":
            try:
                depositMoney = round(float(input("How much money would you like to deposit? (2 decimal places) ")), 2)
            except ValueError:
                depositMoney = 0
            if depositMoney > 0:
                balance += depositMoney
                transactions.append(f"+£{depositMoney}")
                print(f"Successfully deposited £{depositMoney}\n")
            else:
                print("Insufficient Amount\n")
    elif choice == "4":
        print()
        print(*transactions, sep="\n")
        print()
    elif choice == "5":
        savingsRun = True
        while savingsRun:
            if hasSavings == False:
                savingChoice = str(input("\nWould you like to create a savings account? (Y/N) "))
                if savingChoice.upper() == "Y":
                    print("Savings Account created.\n")
                    hasSavings = True
                    savingsRun = False
                elif savingChoice.upper() == "N":
                    savingsRun = False
                else:
                    print("Invalid Response")
            else:
                savingsChoice2 = str(input("1| View Balance\n2| Withdraw/Deposit\n3| Current Account\n"))
                if savingsChoice2 == "1":
                    print(f"\nYou currently have {round(savingsBal, 2)} in your bank\n")
                elif savingsChoice2 == "2":
                    savingWD = str(input("\nWould you like to Withdraw or Deposit from your main account into your savers? (W/D) "))
                    if savingWD.upper() == "W":
                        try:
                            saversW = round(float(input("How much money would you like to withdraw from main into savers? (2 decimal places) ")), 2)
                        except ValueError:
                            saversW = 100000000
                        if balance >= saversW:
                            balance -= saversW
                            savingsBal += saversW
                            print(f"Successfully withdrawed £{saversW} from main into savers.\n")
                        else:
                            print("Insufficient Funds\n")
                    elif savingWD.upper() == "D":
                        try:
                            savingsD = round(float(input("How much money would you like to deposit back into your main account? (2 decimal places) ")), 2)
                        except ValueError:
                            savingsD = 0
                        if savingsD > 0 and savingsBal >= savingsD:
                            balance += savingsD
                            savingsBal -= savingsD
                            print(f"Successfully deposited £{savingsD}\n")
                        else:
                            print("Insufficient Amount\n")
                elif savingsChoice2 == "3":
                    savingsRun = False
                    print()
                else:
                    print("Invalid Choice")
    elif choice == "6":
        exit()
    else:
        print("Invalid Choice")



