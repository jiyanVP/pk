from itertools import count

from .test1 import Car
from .test2 import User
from .test3 import Order
from .test0 import messages

class Park:
    def __init__(self):
        self.users = []
        self.cars = []
        self.orders = []
        self.messages = []
        self.replies = []

    def add_user(self):

        name = input("Name: ")
        age = int(input("Age: "))
        phone = str(input("Phone: "))
        if len(phone) < 12 or len(phone) > 12:
            print("The phone is false!!!")
            return
        else:
            pass
        seria = int(input("Seria: "))

        print("<<New user added>>")
        xodim = User(name,age,phone,seria)
        self.users.append(xodim)

    def view_users(self):
        count = 0
        for item in self.users:
            count += 1
            print(f"{count}). Name:{item.name} | {item.age} | {item.phone} | {item.seria}")

    def add_cars(self):

        model = input("Model: ")
        price = int(input("Price: "))
        type = input("Type: ")
        seria = int(input("Seria: "))

        print("<<New car added>>")
        moshin = Car(model,price,type,seria)
        self.cars.append(moshin)

    def view_cars(self):
        count = 0
        for item in self.cars:
            count += 1
            print(f"{count})  Model:{item.model} | {item.price} | {item.type} | {item.seria}")

    def add_orders(self):

        user_id = int(input("User seria: "))
        user = None
        for item in self.users:
            if item.seria == user_id:
                user = item
                break
        if user is None:
            print("<<Seria notogri kritildi>>")
            return
        car_id = int(input("Car seria: "))
        car =None
        for item in self.cars:
            if item.seria == car_id:
                car = item
                break
        if car is None:
            print("<<Seria notogri kritildi>>")
            return

        date_start = input("Start date: ")
        date_end = input("Date end: ")

        print("New order added")
        zakaz = Order(user_id,car_id,date_start,date_end)
        self.orders.append(zakaz)

    def view_rented(self):
        if not self.orders:
            print("Hozircha hech qanday mashina ijaraga olinmagan>>")
            return

        count = 0
        for item in self.orders:
            user = None
            for u in self.users:
                if u.seria == item.user_id:
                    user = u
                    break

            car = None
            for c in self.cars:
                if c.seria == item.car_id:
                    car = c
                    break

            if user and car:
                count += 1
                print(f"{count}) User: {user.name} | Car: {car.model} | {item.date_start} >> {item.date_end}")
            else:
                print(f"Ma'lumotlar topilmadi!")

    def give_car(self):

        user_id = int(input("User id>> "))

        car_id = int(input("Car id>> "))
        car = None
        for item in self.orders:
            if item.car_id == car_id:
                car = item
                self.orders.remove(item)
                break

        if car is None:
            print("Bu moshina ijaraga olinmagan ):")
            return

        date_start = input("Olgan kuningizni kriting>> ")
        date_end = input("Topshirayotgan kuningiz>> ")

        print("Siz moshinani muvaffaqiyatli qaytardingiz (: ")

    def take_car(self):

        id = int(input("ID raqamingizni kriting>> "))
        fuck = False
        for item in self.users:
            if item.seria == id:
                fuck = True
                break
        if not fuck:
            print("Siz hali azo bo'lmagansiz yoki ID raqam noto'g'ri!!!")
            return

        model = input("Qaysi modelni olmoqchisiz (:")
        car_fuck= False
        for item in self.cars:
            if item.model == model:
                car_fuck = True
                break

        if not car_fuck:
            print("Bunday moedel yoq ):")
            return

        print("sizning xabaringiz jonatildi")
        sms = messages(id,model)
        self.messages.append(sms)

    def view_messages(self):
        count = 0
        for item in self.messages:
            count += 1
            print(f"{count}. Id:{item.id} Model:{item.model}")


park = Park()



