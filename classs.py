
class test:
     def __init__(self):
         self.name="rak"
         print("This is a class test")   

         self.age = 23
         self.address = "hyd"
     
     def print1(self):
          self.address = "hyd2"
          print("hello",self.name)




t1 = test()
#t1.name = "kumar"
t1.print1()
print("name outside class:",t1.address)