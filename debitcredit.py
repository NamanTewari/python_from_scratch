class account:
    def __init__(self , balance , acc_no):
        self.balance = balance
        self.acc_no = acc_no

    def debit(self , amount):
        self.balance -= amount
        print("Rs." , amount, "was debited" , self.acc_no)
    
    def credit(self , amount):
        self.balance += amount
        print("Rs.", amount , "was credited in ", self.acc_no)
    
    def get_balance(self):
        return self.balance
    

acc1 = account(4000 , 1234)
acc1.debit(1000)
# print()
print("The new amounts is ")
print(acc1.get_balance())
acc1.credit(2000)
print("The new amounts is ")
print(acc1.get_balance())

