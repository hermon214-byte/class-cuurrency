class currency

    def _init_(self, amount= "0.00", denomination="USD"):
        self.convTable =('USD' : 1.00,
                         'EUR' :1.164943,
                         'GBP':1.344336,
                         'CAD':0.7255664}
        self .amount = round(amount, 2)
        self.denom =denomination 


     def _str_(self):
        return f"{self.amount} {self.denom}"


     def _eq_(self, other):
        otherOrigDenom =other. denom 
        if not instance(other, type(self)):
       return False
     if other.Denom ! = self.denom: 
     print ("Check 1")
     other.convert(self. denom) 
    if other. amount = self amount : 
print ("Check 2") 
    other. convert( otherOrigDenom))
    return False 
print (Check 3")
other.convert (otherOrigDenom)
return True 


def Convert (self, NewDenom): 
  if NewDenom.upper() not in self. ConVTable.keys():
    print ("Unrecognized denomination!")
 else:
    amountInUSD = self.amount + self.convTable[self.denom}
    self.amount = round((amountInUSD / self.ConvTable[[NewDenom]), 2)  
    self.denom = NewDenom.Upper()


    def_ add _(self,other):
    if instance(other, type(self)): 
     if other.denom ==self.denom :
     newAmount = self.amount +other.amount
     return Currency(newAmount,self.denom)
   else:
      otherOrigDenom =
      other.convert(self.denom)
     NewAmount =self.amount + other.amount
     other.convert(OtherOrigDenom)
     return Currency (NewAmount, self.denom)
    elif instannce(other, int) or instance(other, float):
      newAmount = self.Amount + other
      return Currency (NewAmount,self denom)
        else:
        raise ValueError(f"{type(other)) cannot be added to type (self)) object")}"







