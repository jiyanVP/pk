class User:

    def __init__(self,name=None,age=None,phone=None,seria=None):
        self.name = name
        self.age = age
        self.phone = phone
        self.seria = seria
        self.password = '0000'
        self.is_active = True
        self.is_admin = False

    def edit(self):
        field = input("1.Username \n 2.Phone \n 3.Age \n 4.Password")
        new_field = input('new: ')
        if field == '1':
            self.name = new_field
        elif field == '2':
            self.phone = new_field
        elif field == '3':
            self.age = new_field
        elif field == '4':
            self.password = int(new_field)
