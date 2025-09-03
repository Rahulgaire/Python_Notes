class bank:
    def getrai(self):
        return 10
class SBI(bank):
    def getrai(self):
        return 7
class ICICI(bank):
    def getrai(self):
        return 8
b1=bank()
b2=SBI()
b3=ICICI()
print("Bank rate of Interest :",b1.getrai())
print("SBI rate of Interest :",b2.getrai())
print("ICICI rate of Interest :",b3.getrai())
