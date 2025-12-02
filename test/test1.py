class Car:
    def __init__(self,model=None,price=None,type=None,seria=None):
        self.seria = seria
        self.model = model
        self.price = price
        self.type = type
        self.is_active = True