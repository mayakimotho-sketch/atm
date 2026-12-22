money=1000
pin=6389
print("Welcome to this ATM")
pin2=int(input("Enter your pin"))
if pin2==pin:
    print("Loging succesful")
    while True:
        print("ATM menu")
        print("1.Withdraw")
        print("2.Deposit")
        print("3.Balance")
        print("4.Close menu")
        option=input("Select an option")
        if option=="1":
            withdraw=int(input("Enter the amount you like to withdraw"))
            if withdraw>money:
                print("Withdraw not possible")
            else:
                print("Comfirm withdraw amount",withdraw)
                comfirm=input("Enter yes or no").lower()
                if comfirm=="yes":
                    money=money-withdraw
                    print("Here is your balance",money)
                else:
                    print("Withdraw cancelled")
        elif option=="2":
            deposit=int(input("Enter the amount of money you want to deposit"))
            money=money+deposit
            print("Here is your balance",money)
        elif option=="3":
            print("Here is your balance",money)
        else:
            print("Thank you for using my ATM see you next time")
            break
else:
    print("Try again the pin is wrong")