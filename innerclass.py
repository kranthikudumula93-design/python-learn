class college:
    def __init__(self,name):
        self.name=name
        self.student=self.student
    
    def display(self):
        print("College Name:",self.name)

    class student:
        def __init__(self,st_name,st_id):
            self.st_name=st_name
            self.st_id=st_id
        def display(self):
            print("Student Name:",self.st_name)
            print("Student ID:",self.st_id)


c1=college("ABC College")
s1=c1.student("Rakshith",101)
s1.display()