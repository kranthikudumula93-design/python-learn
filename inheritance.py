class a:
    def __init__(self): 
        print("This is A inheritance example")
    
    def feature1(self):
        print("feature 1 working")
    def feature2(self):
        print("feature 2 working")

class b():
    def __init__(self): 
        print("This is B inheritance example")
    def feature3(self):
        print("feature 3 working")
    def feature4(self):
        print("feature 4 working")
class c(a,b):
    def __init__(self): 
        print("This is C inheritance example")
        super().__init__()
    def feature5(self):
        print("feature 5 working")


a = c()
a.feature1()
a.feature3()