from SavingsAccount import SavingsAccount
from CheckingAccount import CheckingAccount
c1=CheckingAccount("Ivan",30000,30,11,9)
c2=CheckingAccount("Mathew",50000,200,10,11)
s1=SavingsAccount("Ivan",30000,30,11,2)
s2=SavingsAccount("Mathew",50000,200,10,2)
s1.apply_intrest()
s2.apply_intrest()
c1.print_info()
c2.print_info()
print(c1.withdraw(2000))
print(c2.withdraw(1500))


