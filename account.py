class Account:
    def __init__ (self,name,number):
        self.name=name
        self.number=number
        self.balance=0
        self.interest=0.1
        self.loan=0
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f"Deposited {amount}. your new balance is {self.balance}")    
        else:
            print("amount must be positive")  

    def withdrawal(self,amount):
        if amount<0:
           print("invalid amount")
        elif amount<self.balance:
           self.balance-=amount
           print(f"withdrawal {amount}.your new balance is {self.balance}")
        else:
            print(f" you do not have enough balance")

    def check_balance(self):
         print(f"your balance is {self.balance}") 

    def get_loan(self,amount):
        if amount<100000:
            print(f"{amount} has benn directly sent to your account")
            self.loan+=amount
        else:
            print(f"amount for loan is too high")   

    def repayment(self,amount):
        totalInterest= self.loan*self.interest 
        amount=self.loan+totalInterest
        if self.balance<amount:
            print("insufficient balance")
        else:
            self.balance-=amount
            self.loan=0
            print(f"payment successfully, the remaining balance on your account is {self.balance}")

    def transfer(self,amount):
        new_account=0
        if amount> self.balance:
            print("insufficirnt balance")
        else:
            self.balance-=amount
            new_account+=amount
            print(f"you have transfered {amount} to new_account, your new balance is {self.balance}")
       
                




                 
