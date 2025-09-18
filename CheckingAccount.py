from BankAccount import BankAccount

class CheckingAccount(BankAccount):
    limit = 1500
    def __init__(self,customer_name,current_balance,minimum_balance,account_number,routing_number):
        super().__init__(customer_name,current_balance,minimum_balance,account_number,routing_number)

    def withdraw(self,amount):
        if amount> self.limit:
            return " Error, You can only withdraw up to " + str(self.limit)

        elif self.current_balance-amount < self.minimum_balance:
            return "Error: Not enough funds!"
        else:
            self.current_balance -= amount
        return "Name: " + self.customer_name + ", Current Balance: " + str(self.current_balance)
