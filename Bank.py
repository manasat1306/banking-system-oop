class Account:
    def __init__(self,acc_num,user_name,balance):
        self.acc_num= acc_num
        self.user_name = user_name
        self._balance = balance
        self.transactions = []

    def get_balance(self):
        return self._balance    

    def deposit(self,amount):
        if amount <= 0:
            print("Invalid Amount")
            return
        self._balance += amount
        self.transactions.append(f"Deposited: {amount}")

    def withdraw(self,amount):
        if amount <= 0:
            print("Invalid Amount")
            return
        if amount <= self._balance:
            self._balance -= amount
            self.transactions.append(f"Withdrew: {amount}")
        else:
            print("Insufficient Balance")   

    def _update_balance(self,amount):
        self._balance += amount        

class SavingsAccount(Account):
    def __init__(self,acc_num,user_name,balance,interest_rate):
        super().__init__(acc_num,user_name,balance)
        self.interest_rate = interest_rate
    
    def add_interest(self):
        bal = self.get_balance()
        interest = bal * self.interest_rate
        self.deposit(interest)

class CurrentAccount(Account):
    def __init__(self, acc_num, user_name, balance,overdraft_limit):
        super().__init__(acc_num, user_name, balance)   
        self.overdraft_limit = overdraft_limit

    def withdraw(self,amount):
        bal = self.get_balance()

        if amount <= bal:
            super().withdraw(amount)

        elif amount <= bal + self.overdraft_limit:
            print("overdraft used")
            self._update_balance(-amount)
            self.transactions.append(f"Withdrew: {amount} (Overdraft Used)")
        else:
            print("Insufficient Balance")    

accounts ={}            
def menu():
    print("1. Create Savings Account")
    print("2. Create Current Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Check Balance")
    print("6. View Transactions")
    print("7. Exit")

while True:
    menu()

    try:
        n = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    # Create Savings Account
    if n == 1:
        acc_num = input("Enter account number: ")
        user_name = input("Enter user name: ")
        try:
            balance = float(input("Enter initial balance: "))
            interest_rate = float(input("Enter interest rate: "))
        except ValueError:
            print("Invalid amount entered!")
            continue

        if acc_num in accounts:
            print("Account already exists")
        else:
            accounts[acc_num] = SavingsAccount(acc_num,user_name,balance,interest_rate)
            print("Savings Account Created Successfully")

    # Create Current Account
    elif n == 2:
        acc_num = input("Enter account number: ")
        user_name = input("Enter user name: ")
        try:
            balance = float(input("Enter initial balance: "))
            overdraft_limit = float(input("Enter overdraft limit: "))
        except ValueError:
            print("Invalid amount entered!")
            continue

        if acc_num in accounts:
            print("Account already exists")
        else:
            accounts[acc_num] = CurrentAccount(acc_num,user_name,balance,overdraft_limit)
            print("Current Account Created Successfully")

    # Deposit 
    elif n == 3:
        acc_num = input("Enter account number: ")

        try:
            amt = float(input("Enter amount to deposit: "))
        except ValueError:
            print("Invalid amount entered!")
            continue

        if acc_num in accounts:
            accounts[acc_num].deposit(amt)
            print("Amount Deposited Successfully")
        else:
            print("Account not found")

    # Withdraw        
    elif n == 4:
        acc_num = input("Enter account number: ")
        try:
            amount = float(input("Enter amount to withdraw: "))
        except ValueError:
            print("Invalid amount entered!")
            continue

        if acc_num in accounts:
            before = accounts[acc_num].get_balance()
            accounts[acc_num].withdraw(amount)

            if accounts[acc_num].get_balance() < before:
                print("Amount Withdrawn Successfully")
            else:
                print("Withdrawal Failed")   
        else:
            print("Account not found")
  

    # Check Balance        
    elif n == 5:
        acc_num = input("Enter account number: ")
        if acc_num in accounts:
            print(f"Balance: {accounts[acc_num].get_balance()}")
        else:
            print("Account not found")

    # View Transactions
    elif n == 6:
        acc_num = input("Enter account number: ")
        print("Transactions:")

        if acc_num in accounts:
            for t in accounts[acc_num].transactions:
                print(t)
        else:
            print("Account not found")

    # Exit
    elif n == 7:
        print("Thank you for using the banking system")
        break

    else:
        print("Invalid choice. Please try again.")    
      


         
     
