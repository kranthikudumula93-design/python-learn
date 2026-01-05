class ov:
    def __init__(self, val1,val2):
        self.val1 = val1
        self.val2 = val2

    def __add__(self,other):
        return ov(self.val1 - other.val2, self.val2 - other.val1)
  



a = ov(1,2)
b = ov(3,4)
d = ov(10,20)

c = a + b + d

print(c.val1,c.val2)