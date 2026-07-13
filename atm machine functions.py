balance = 30000
pin = 1234
def password():
  passw = int(input("enter the password"))
  if pin == passw:
      print("welcome to SBI")
      main()
  else:
      print("incorrect password")
def deposit() :
    global balance
    amount = int(input("enter the amount"))
    if amount <= balance:
         balance += amount
         print("Transaction processing...")
         print("Your Withdrawal Amount is : ", amount)
         print("Available Balance is : ", balance, "\n")
    else:
        print("insufficient balance")
def withdrawal():
    global balance
    amount = int(input("place the cash"))
    if amount >= 500:
        balance-= amount
        print("your deposit amount is : ", amount)
        print("Available Balance is : ", balance, "\n")
    else:
        print("Minimum deposited amount 500!")
def checkbalance():
    global balance
    print("Your available balance is : ", balance, "\n")
def main():
    while True:
        print("1.withdrawal")
        print("2.deposit")
        print("3.check balance")
        print("4.exit")
        option = int(input("enter the option: "))
        if option == 1:
            withdrawal()
        elif option == 2:
            deposit()
        elif option == 3:
            checkbalance()
        elif option == 4:
            print("Thank you!.")
            break
        else:
            print("incorrect option")
password()
