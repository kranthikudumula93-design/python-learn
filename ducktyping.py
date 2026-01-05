class a:
    def show(self):
        print("in class a")

class b:
    def show(self):
        print("in class b")



class c:
    def __init__(self, obj):
        obj.show()

a_ = a()
b_ = b()

c = c(b_)