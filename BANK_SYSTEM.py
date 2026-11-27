from datetime import datetime
import ast
from abc import ABC, abstractmethod

class BaseAccount(ABC):
    @abstractmethod
    def to_dict(self):
        pass

class Account(BaseAccount):
    def __init__(self, name, balance=100):
        self._name = name
        self._balance = balance

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        self._balance = value

    def deposit(self, amount):
        self._balance += amount

    def withdraw(self, amount):
        self._balance -= amount

    def to_dict(self):
        return {"Account Holder": self._name, "Balance": self._balance}


class BankSystem:
    def __init__(self):
        f = open("bankacc_management_system.txt", "a+")
        g = open("Transactions.txt", "a+")
        f.close()
        g.close()

    def showrecords(self):
        f = open("bankacc_management_system.txt")
        a = f.read()
        print(a)
        f.close()

    def addacc(self):
        f = open("bankacc_management_system.txt", "a+")
        g = open("Transactions.txt", "a+")
        while True:
            try:
                b_name = input("Enter Account name:")
                break
            except ValueError:
                print("Try again")
        
        acc = Account(b_name)
        d = acc.to_dict()
        
        f.write(str(d) + "\n")
        g.write("Account of " + str(b_name) + " Created at " + str(datetime.now()) + "\n")
        f.close()
        g.close()

    def fetchrecord(self):
        f = open("bankacc_management_system.txt")
        a = f.readlines()
        while True:
            try:
                c = input("Enter to search:")
                matches = [i for i in a if "'Account Holder': '" + str(c) + "'" in i]
                for i in matches:
                    print(i)
                    print("In Line:", a.index(i) + 1)
                break
            except ValueError:
                print("Try again")
        if len(matches) == 0:
            print("Not found")
        f.close()

    def deposit(self):
        f = open("bankacc_management_system.txt", "r")
        g = open("Transactions.txt", "a+")
        l = f.readlines()
        f.close()
        if len(l) == 0:
            print("No account to deposit")
            g.close()
            return
        while True:
            try:
                n = int(input("Which line do you want to update? "))
                if n > len(l) or n <= 0:
                    print("Only enter from 1 to", len(l))
                    raise ValueError
                else:
                    d_raw = ast.literal_eval(l[n - 1].strip())
                    acc = Account(d_raw["Account Holder"], d_raw["Balance"])
                    a = int(input("Enter money deposited:"))
                    acc.deposit(a)
                    l[n - 1] = str(acc.to_dict()) + "\n"
                    break
            except ValueError:
                print("Try again!")
        
        g.write(str(a) + " Deposited in " + str(acc.name) + " account at " + str(datetime.now()) + "\n")
        f = open("bankacc_management_system.txt", "w")
        f.writelines(l)
        f.close()
        g.close()
        print("Money Deposited successfully.")

    def withdraw(self):
        f = open("bankacc_management_system.txt", "r")
        g = open("Transactions.txt", "a+")
        l = f.readlines()
        f.close()
        if len(l) == 0:
            print("No account to withdraw")
            g.close()
            return
        while True:
            try:
                n = int(input("Which line do you want to update? "))
                if n > len(l) or n <= 0:
                    print("Only enter from 1 to", len(l))
                    raise ValueError
                else:
                    d_raw = ast.literal_eval(l[n - 1].strip())
                    acc = Account(d_raw["Account Holder"], d_raw["Balance"])
                    a = int(input("Enter money to be withdrawn:"))
                    acc.withdraw(a)
                    l[n - 1] = str(acc.to_dict()) + "\n"
                    break
            except ValueError:
                print("Try again!")
                
        g.write(str(a) + " withdrawn from " + str(acc.name) + " account at " + str(datetime.now()) + "\n")
        f = open("bankacc_management_system.txt", "w")
        f.writelines(l)
        f.close()
        g.close()
        print("Money Withdrawn successfully.")

    def tranhis(self):
        g = open("Transactions.txt", "r")
        for i in g.readlines():
            print(i)
        g.close()

if __name__ == "__main__":
    bank = BankSystem()
    while True:
        print("\n--- BANK MANAGEMENT SYSTEM ---")
        print("1. Create Account")
        print("2. Show All Records")
        print("3. Search Account")
        print("4. Deposit Money")
        print("5. Withdraw Money")
        print("6. View Transaction History")
        print("7. Exit")
        
        choice = input("Enter choice (1-7): ")
        print("-" * 30)
        
        if choice == '1':
            bank.addacc()
        elif choice == '2':
            bank.showrecords()
        elif choice == '3':
            bank.fetchrecord()
        elif choice == '4':
            bank.deposit()
        elif choice == '5':
            bank.withdraw()
        elif choice == '6':
            bank.tranhis()
        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
