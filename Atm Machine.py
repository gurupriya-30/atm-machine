balance = 30000
while True:
    print("Welcome to SBI Bank")
    print("Insert your card")
    pin = int(input("Enter Your PIN : "))
    if pin == 1234:
        print("1.withdrawal")
        print("2.deposit")
        print("3.check balance")
        print("4.exit")
        option = int(input("Select Your input"))
        if option == 1:
                amount = int(input("enter the amount"))
                if amount <= balance:
                    balance -= amount
                    print("Transaction processing...")
                    print("Your Withdrawal Amount is : ", amount)
                    print("Available Balance is : ", balance, "\n")
                else:
                    print("insufficient balance")
        elif option == 2:
            amount = int(input("Place the cash : "))
            if amount >= 500:
                balance += amount
                print("your deposit amount is : ", amount)
                print("Available Balance is : ", balance, "\n")
            else:
                print("Minimum deposited amount 500!")
        elif option == 3 :
            print("Your available balance is : ", balance, "\n")

        elif option == 4:
            print("Thank you!.")
            break
        else:
            print("Choose your correct option! \n")
    else:
        print("incorrect pin ! Try again... \n")