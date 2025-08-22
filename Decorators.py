class Property :
    def __init__(self,math, chem, phy) :
        self.math = math 
        self.phy = phy 
        self.chem = chem 

    @property
    def percantage(self) :
        return str((self.math+self.phy+self.chem)/3)+"%"



pre = Property(76,87,65)
print(pre.percantage)
pre.phy = 78

print(pre.percantage)

