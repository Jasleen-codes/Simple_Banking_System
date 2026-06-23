# BANKING SYSTEM

Customer_Acc = {}      # Customer accounts stored in dictionary
Acc_num = []           # Account numbers stored in list


# Custom Exception
class InsufficientBalanceError(Exception):
    pass


class Bank_Account:

    def __init__(self, acc_num, acc_holder, Branch, Acc_Type, balance=0.0):
        self.acc_num = acc_num
        self.acc_holder = acc_holder
        self.balance = balance
        self.Branch = Branch
        self.Acc_Type = Acc_Type

    # Deposit Function
    def deposit_Amount(self, amount):
        self.balance += amount

        with open("transactions.txt", "a") as file:
            file.write(
                f"Account:{self.acc_num} | Deposit: ₹{amount} | Balance: ₹{self.balance}\n"
            )

        return f"Deposited ₹{amount}. New Balance: ₹{self.balance}"

    # Withdraw Function
    def withdrawal(self, withdraw_amount):

        if withdraw_amount > self.balance:
            raise InsufficientBalanceError(
                "Insufficient Balance! Withdrawal Failed."
            )

        self.balance -= withdraw_amount

        with open("transactions.txt", "a") as file:
            file.write(
                f"Account:{self.acc_num} | Withdraw: ₹{withdraw_amount} | Balance: ₹{self.balance}\n"
            )

        return f"Withdrawn ₹{withdraw_amount}. New Balance: ₹{self.balance}"

    # Balance Inquiry
    def check_balance(self):
        return f"Balance for Account {self.acc_num}: ₹{self.balance}"


# Main Program

try:
    acc_no = int(input("Enter Account Number: "))
    holder = input("Enter Account Holder Name: ")
    branch = input("Enter Branch: ")
    acc_type = input("Enter Account Type: ")
    balance = float(input("Enter Initial Balance: "))

    account = Bank_Account(
        acc_no,
        holder,
        branch,
        acc_type,
        balance
    )

    Acc_num.append(acc_no)

    Customer_Acc[acc_no] = {
        "Name": holder,
        "Branch": branch,
        "Type": acc_type,
        "Balance": balance
    }

    amount = float(input("Enter Deposit Amount: "))
    print(account.deposit_Amount(amount))

    withdraw = float(input("Enter Withdrawal Amount: "))
    print(account.withdrawal(withdraw))

    print(account.check_balance())

except InsufficientBalanceError as e:
    print("Error:", e)

except ValueError:
    print("Invalid Input! Enter numeric values.")

finally:
    print("Banking Transaction Completed.")