import pytest,unittest
class invalidamounterror(Exception):
    pass
class insufficientbalance(Exception):
    pass
class bank():
    def __init__(self,amount,balance):
        self.amount=amount
        self.balance=balance
    def deposit(self,amount,balance):
        if(amount<0):
            raise invalidamounterror("amount must be positive")
        else:
            balance+=amount
            print(f"The current balance is {balance}")
    def withdraw(self,amount,balance):
        balance = balance - amount
        if(amount<0):
            raise invalidamounterror("amount must be positive")
        elif(balance<500):
            raise insufficientbalance("Insufficient balance")
        else:
            print(f"The current balance is {balance}")

balance=1000
try:
    customer=bank(amount=0,balance=1000)
    customer.deposit(500,balance)
    customer.withdraw(600,balance)


    def test_deposit():
        assert customer.deposit(1000, balance) == 1400
    def test_withdraw():
        assert customer.withdraw(200, balance) == 1200
except  insufficientbalance as e:
    print(f"Error {e}")
except invalidamounterror as e:
    print(f"Error {e}")

