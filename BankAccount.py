class BankAccount:
    bank_name="Bank of America"
    def __init__(self, customer_name, current_balance, minimum_balance,account_number,routing_number):
        self.customer_name= customer_name
        self.current_balance=current_balance
        self.minimum_balance=minimum_balance
        self._account_number=account_number
        self.__routing_number = routing_number



    def deposit(self, amount):
        self.current_balance += amount
        return ("Bank: " +self.bank_name + ",  Customer name: " + self.customer_name +
                ", Current Balance: " + str(self.current_balance))


    def withdraw(self,amount):
        if self.current_balance-amount < self.minimum_balance:
            return "Error: Not enough funds!"
        else:
            self.current_balance -= amount
        return "Name: " + self.customer_name + ", Current Balance: " + str(self.current_balance)

    def print_info(self):
        print("Bank: " + self.bank_name + " Name: " + self.customer_name + ", Current Balance: " +
              str(self.current_balance))

    def get_routing_number(self):
        return self.__routing_number

    def get_account_number(self):
        return self._account_number