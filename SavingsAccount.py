from BankAccount import BankAccount


class SavingsAccount(BankAccount):
    interest = 0.05
    def __init__(self,customer_name,current_balance,minimum_balance,account_number,routing_number):
        super().__init__(customer_name,current_balance,minimum_balance,account_number,routing_number)
    def apply_intrest(self):
        self.current_balance += self.interest * self.current_balance
        return self.current_balance