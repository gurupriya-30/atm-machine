import mysql.connector

# ==========================
# DATABASE CONNECTION
# ==========================

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"   # Change your MySQL password
)

cursor = con.cursor()

# ==========================
# DATABASE CREATION
# ==========================

cursor.execute("CREATE DATABASE IF NOT EXISTS atm_project")
cursor.execute("USE atm_project")

# Accounts Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts(
    account_no BIGINT PRIMARY KEY,
    name VARCHAR(50),
    pin INT,
    balance DECIMAL(10,2)
)
""")

# Transactions Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions(
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    account_no BIGINT,
    transaction_type VARCHAR(20),
    amount DECIMAL(10,2),
    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Sample Data
cursor.execute("""
INSERT IGNORE INTO accounts
(account_no,name,pin,balance)
VALUES
(1001,'Ravi',1234,5000),
(1002,'Kumar',4321,10000)
""")

con.commit()

print("Database Ready Successfully!")

# ==========================
# FUNCTIONS
# ==========================

def check_balance(acc_no):
    cursor.execute(
        "SELECT balance FROM accounts WHERE account_no=%s",
        (acc_no,)
    )

    balance = cursor.fetchone()[0]

    print(f"\nCurrent Balance : ₹{balance}")


def deposit(acc_no):

    amount = float(input("Enter Deposit Amount : ₹"))

    cursor.execute(
        "UPDATE accounts SET balance=balance+%s WHERE account_no=%s",
        (amount, acc_no)
    )

    cursor.execute("""
    INSERT INTO transactions
    (account_no,transaction_type,amount)
    VALUES(%s,%s,%s)
    """, (acc_no, "Deposit", amount))

    con.commit()

    print("Amount Deposited Successfully")


def withdraw(acc_no):

    amount = float(input("Enter Withdraw Amount : ₹"))

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_no=%s",
        (acc_no,)
    )

    balance = float(cursor.fetchone()[0])

    if amount <= balance:

        cursor.execute(
            "UPDATE accounts SET balance=balance-%s WHERE account_no=%s",
            (amount, acc_no)
        )

        cursor.execute("""
        INSERT INTO transactions
        (account_no,transaction_type,amount)
        VALUES(%s,%s,%s)
        """, (acc_no, "Withdraw", amount))

        con.commit()

        print("Please Collect Your Cash")

    else:
        print("Insufficient Balance")


def change_pin(acc_no):

    old_pin = int(input("Enter Old PIN : "))

    cursor.execute(
        "SELECT pin FROM accounts WHERE account_no=%s",
        (acc_no,)
    )

    db_pin = cursor.fetchone()[0]

    if old_pin == db_pin:

        new_pin = int(input("Enter New PIN : "))

        cursor.execute(
            "UPDATE accounts SET pin=%s WHERE account_no=%s",
            (new_pin, acc_no)
        )

        con.commit()

        print("PIN Changed Successfully")

    else:
        print("Wrong Old PIN")


def mini_statement(acc_no):

    cursor.execute("""
    SELECT transaction_type,
           amount,
           transaction_date
    FROM transactions
    WHERE account_no=%s
    ORDER BY transaction_id DESC
    LIMIT 5
    """, (acc_no,))

    data = cursor.fetchall()

    print("\n===== MINI STATEMENT =====")

    if len(data) == 0:
        print("No Transactions Found")

    else:
        for row in data:
            print(row)


# ==========================
# ATM LOGIN
# ==========================

print("\n========================")
print("     ATM MACHINE")
print("========================")

acc_no = int(input("Enter Account Number : "))
pin = int(input("Enter PIN : "))

cursor.execute(
    "SELECT * FROM accounts WHERE account_no=%s AND pin=%s",
    (acc_no, pin)
)

user = cursor.fetchone()

if user:

    print(f"\nWelcome {user[1]}")

    while True:

        print("\n========== ATM MENU ==========")
        print("1. Balance Enquiry")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Change PIN")
        print("5. Mini Statement")
        print("6. Exit")

        choice = int(input("Enter Choice : "))

        if choice == 1:
            check_balance(acc_no)

        elif choice == 2:
            deposit(acc_no)

        elif choice == 3:
            withdraw(acc_no)

        elif choice == 4:
            change_pin(acc_no)

        elif choice == 5:
            mini_statement(acc_no)

        elif choice == 6:
            print("Thank You For Using ATM")
            break

        else:
            print("Invalid Choice")

else:
    print("Invalid Account Number or PIN")

con.close()