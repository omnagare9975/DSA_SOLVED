class Account:
    def __init__(self , balance , accountnum):
        self.balance = balance
        self.accountnum = accountnum
        
        
    def debit(self, amount):
        self.balance -= amount
        print(f"The {amount} is Debited From Account {self.accountnum} your CurrrentBalance is {self.balance}")
        
    def credit(self , amount):
        self.balance += amount
        print(f"The {amount} is Credited in Account {self.accountnum} your CurrrentBalance is {self.balance}")     
        
ac1 = Account(10000 , 1422)


ac1.debit(500)
        