class bank:
    def __init__(self,bal):
        self.bal=bal
        print("Net Balance = $",self.bal)
    def deposit(self):
        amount=float(input("Enter amount to be deposited: "))
        self.bal=self.bal+amount
        print("Total Balance after Depositing ${} =".format(amount),self.bal)
    def withdraw(self):
        wdraw=float(input("Enter amount to be Withdraw: "))
        if self.bal>=wdraw:
            self.bal=self.bal-wdraw
            print("Total Balance after Withdrawing ${} =".format(wdraw),self.bal)
        else:
            print("Insufficient Balance")
print("Account 1")
b1=bank(10000)
b1.deposit()
print("Account 2")
b2=bank(20000)
b2.withdraw()
