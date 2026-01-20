import json
import datetime
import random
import re

BANK_NAME = "💰💸SMART_PS_BANK OF INDIA💸💰"
DATA_FILE = "accounts.json"

# ---------- Account Class ----------
class Account:
    def __init__(self, name, acc_no, phone, email, dob="", gender="", address="", is_student=False, balance=0, transactions=None):
        self.name = name
        self.acc_no = acc_no
        self.phone = phone
        self.email = email
        self.dob = dob
        self.gender = gender
        self.address = address
        self.is_student = is_student
        self.balance = balance
        self.transactions = transactions if transactions else []



    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            t = f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Deposited ₹{amount}"
            self.transactions.append(t)
            print(t)
            save_accounts()
        else:
            print("Invalid amount!")


    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            t = f"[{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Withdrawn ₹{amount}"
            self.transactions.append(t)
            print(t)
            save_accounts()
        else:
            print("Insufficient balance!")


    def check_balance(self):
        print("\n-------------------------------")
        print(f"Balance: ₹{self.balance}")
        print("-------------------------------")


    def show_transactions(self):
        print("\n📜 Transaction History:")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for t in self.transactions:
                print("-", t)

    def show_customer_details(self):
        print("\n-------------------------------")
        print(f"Account Holder: {self.name}")
        print(f"Account No: {self.acc_no}")
        print(f"Balance: ₹{self.balance}")
        print(f"Phone: {self.phone}")
        print(f"Email: {self.email}")
        print(f"D.O.B: {self.dob}")
        print(f"Gender: {self.gender}")
        print(f"Address: {self.address}")
        print(f"Student: {'y' if self.is_student else 'n'}")
        print("-------------------------------")


# ---------- File Handling ----------
def load_accounts():
    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            accounts = {acc_no: Account(**details) for acc_no, details in data.items()}
        return accounts
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_accounts():
    data = {acc_no: vars(acc) for acc_no, acc in accounts.items()}
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# ---------- Helper Functions ----------
def generate_account_number(phone):
    prefix = str(random.randint(10, 99))
    return "AC" + prefix + phone


def validate_email(email):
    regex = r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$"
    return re.match(regex, email) is not None


def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10 and phone[0] in "9876"

# ---------- Create Account ----------
def create_account():
    global accounts
    print("\n--- 🏦 Create New Account ---")
    name = input("Enter your full name: ").strip()

#Phone number dup check
    while True:
        phone = input("Enter phone number (10 digits): ").strip()
        if not validate_phone(phone):
            print("Invalid phone number! Try again.")
            continue
        for acc in accounts.values():  # check existing accounts
            if acc.phone == phone:
                print("⚠️ Account already exists for this phone number!")
                return
        break

# Email validation 
    while True:
        email = input("Enter email: ").strip()
        if any(ch.isupper() for ch in email):
            print("Please use only lowercase letters in your email.")
            continue
        if validate_email(email):
            print("Valid email accepted:", email)
            break
        else:
            print("This email is not supported or not a valid email address.")

    # Date of Birth
    while True:
        dob = input("Enter Date of Birth (DD-MM-YYYY): ").strip()
        try:
            datetime.datetime.strptime(dob, "%d-%m-%Y")
            break
        except ValueError:
            print("Invalid format! Please use DD-MM-YYYY.")

    # Gender
    while True:
        gender = input("Enter Gender (male/female/other): ").lower().strip()
        if gender in ["male", "female", "other"]:
            break
        else:
            print("Please enter male / female / other only.")

    address = input("Enter address: ").strip()

    # Student
    student = input("Are you a student? (y/n): ").lower().strip()
    if student == 'y':
        is_student = True
        balance = 1000
        print("🎓 YOU ARE A STUDENT. GOVERNMENT HAS GIVEN YOU ₹1000 TO OPEN AN ACCOUNT.\n$1000 add your account")
    else:
        is_student = False
        balance = 0
        print("YOU ARE AN INDIVIDUAL CUSTOMER. Balance is ₹0.")

    print(f"Account balance: ₹{balance}")

    # Generate unique account number
    acc_no = generate_account_number(phone)

    # Save new account
    accounts[acc_no] = Account(name, acc_no, phone, email, dob, gender, address, is_student, balance)
    save_accounts()

    print(f"\nAccount created successfully for {name}!")
    print(f"📱 Phone: {phone}")
    print(f"🏦 Account Number: {acc_no}")
    print("Please note this for future login.\n")

# ---------- Login ----------
def login():
    phone = input("Enter registered phone number: ").strip()
    for acc in accounts.values():
        if acc.phone == phone:
            print(f"\nWelcome back, {acc.name}!")
            user_dashboard(acc)
            return
    print("⚠️ Account not found! Please create one first.")

# ---------- Dashboard ----------
def user_dashboard(acc):
    while True:
        print("\n" + "="*45)
        print(f"Welcome, {acc.name}! Your Balance: ₹{acc.balance}")
        print("="*45)
        print("1️⃣  Deposit Money")
        print("2️⃣  Withdraw Money")
        print("3️⃣  Check Balance")
        print("4️⃣  Transaction History")
        print("5️⃣  Customers Details")
        print("6️⃣  Logout")
        print("="*45)

        choice = input("Enter your choice: ")

        if choice == '1':
            amt = float(input("Enter amount to deposit: "))
            acc.deposit(amt)

        elif choice == '2':
            amt = float(input("Enter amount to withdraw: "))
            acc.withdraw(amt)

        elif choice == '3':
            acc.check_balance()

        elif choice == '4':
            acc.show_transactions()

        elif choice == '5':
            print("\nAll Customers:")
            for i, cust in enumerate(accounts.values(), start=1):
                print(f"{i}. {cust.name}")
            try:
                num = int(input("\nEnter customer number to view details: "))
                if 1 <= num <= len(accounts):
                    list(accounts.values())[num - 1].show_customer_details()
                else:
                    print("Invalid number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == '6':
            print(f"Logged out from {acc.name}'s account.")
            break
        else:
            print("Invalid choice! Try again.")

# ---------- MAIN ----------
accounts = load_accounts()

while True:
    print("\n" + "="*45)
    print(f"{BANK_NAME.center(45)}")
    print("="*45)
    print("1️⃣  Create New Account")
    print("2️⃣  Login to Account")
    print("3️⃣  Exit")
    print("="*45)

    choice = input("Enter your choice: ")

    if choice == '1':
        create_account()
    elif choice == '2':
        login()
    elif choice == '3':
        print("Thank you for banking with SMART_PS_BANK!")
        save_accounts()
        break
    else:
        print("Invalid choice! Try again.")
