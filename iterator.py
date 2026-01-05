class it:
    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.num <= 10:
            val = self.num
            self.num += 1        
            return val
        else :
         raise StopIteration
    

a = it()

print(next(a))

for i in a:
    print(i)
    