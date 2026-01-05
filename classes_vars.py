class bus:
    wheels = 6
    def __init__(self, color, model):
        self.color = color
        self.model = model
    
    def display_info(self):
        print(f"Bus Model: {self.model}, Color: {self.color}, Wheels: {bus.wheels}")

    @classmethod
    def busclassmethod(cls):
        print(f"This is a bus class with {cls.wheels} wheels")

    @classmethod
    def busclass(cls):
        return cls.wheels

    @staticmethod
    def info():
        print("This is a bus class with static method")

    
b1 = bus("red", "Volvo")

b1.busclass()
bus.busclassmethod()
print("Bus wheels:", b1.info()  )