from . import messages
from .test4 import Park
from .test2 import User

def manager():
    park = Park()
    admin = User("admin", 23, "998936073399", 1616456)

    while True:

        select = input("1.Admin \n 2.User \n 3.Chiqish \n Tanlov>> ")
        if select == '1':
            admin = User("admin", 23, "998936073399", 1616456)
            passwor = 0000

            username = input("Username: ")
            password = int(input("Password: "))

            if username != admin.name or password != passwor:
                print("User yoki password kritishda xatolik bor>>")
                continue

            while True:

                print("0.View messages \n 1.Add user \n 2.Add car \n 3.View cars \n 4.View users \n 5.Get order \n 6.view orders \n 7.Give car \n 8.Chiqish")

                kod = input("Tanlov>> ")

                if kod == '0':
                    park.view_messages()
                    print("=================")
                    smm = int(input("Qaysi xabarni tasdiqlaysiz (id)>> "))

                    shit = False

                    for item in park.messages:
                        if item.id == smm:
                            print("Ruxsat berildi")
                            park.replies.append(messages(item.id, item.model))
                            shit = True
                            break
                    if not shit:
                        print("Bunday id yoq ):")

                elif kod == '1':
                    park.add_user()
                elif kod == '2':
                    park.add_cars()
                elif kod == '3':
                    park.view_cars()
                elif kod == '4':
                    park.view_users()
                elif kod == '5':
                    print("<<<<<Mavjud moshinalar>>>>>>")
                    park.view_cars()
                    print("===============")
                    print("<<<<Olinganlar royxati>>>")
                    park.view_rented()
                    print("================")
                    m = input("Zakaz olish uchun moshina modelini kriting>> ")

                    moshin = False
                    for order in park.orders:
                        for car in park.cars:
                            if car.seria == order.car_id and car.model == m:
                                moshin = True
                                break

                    if moshin:
                        print("Bu model olinib bo'lingan!")
                        continue

                    fuck = False

                    for item in park.cars:
                        if item.model == m:
                            fuck = True
                            kun = int(input("Necha kunlik shartnoma tuzmoqchisiz>> "))
                            jami = kun * item.price
                            print(f'<<<{item.model} moshinasini olish uchun {jami} ming som tolov qiling>>')
                            tolov = int(input("Tolov>> "))

                            if tolov < item.price:
                                print("<<<Tolov yetarli emas!!!")
                            else:
                                print("==Shartnomani toldiring==")
                                park.add_orders()
                            break
                    if not fuck:
                        print("<<<Uzur soraymiz bunday model bizda yoq  (:")
                elif kod == '6':
                    park.view_rented()

                elif kod == '7':
                    park.give_car()
                else:
                    kod == '8'
                    break

        elif select == '2':
            while True:

                print("0.Javoblar \n 1.View cars \n 2.View rented cars \n 3.Give car \n 4.Take a car \n 5.Chiqish")

                cod = input("Tanlov:")

                if cod == '0':
                    ftft = int(input("Id raqamini kriting>> "))
                    found = False
                    for item in park.replies:
                        if item.id == ftft:
                            print(f"{item.model} moshinaga ruxsat etildi")
                            found = True
                            print("===============")

                            m = input("Zakaz olish uchun moshina modelini kriting>> ")

                            moshin = False
                            for order in park.orders:
                                for car in park.cars:
                                    if car.seria == order.car_id and car.model == m:
                                        moshin = True
                                        break

                            if moshin:
                                print("Bu model olinib bo'lingan!")
                                continue

                            fuck = False

                            for item in park.cars:
                                if item.model == m:
                                    fuck = True
                                    kun = int(input("Necha kunlik shartnoma tuzmoqchisiz>> "))
                                    jami = kun * item.price
                                    print(f'<<<{item.model} moshinasini olish uchun {jami} ming som tolov qiling>>')
                                    tolov = int(input("Tolov>> "))

                                    if tolov < item.price:
                                        print("<<<Tolov yetarli emas!!!")
                                    else:
                                        print("==Shartnomani toldiring==")
                                        park.add_orders()
                                    break
                            if not fuck:
                                print("<<<Uzur soraymiz bunday model bizda yoq  (:")

                    if not found:
                        print("Siz uchun javob yoq")


                elif cod == '1':
                    print("<<<Mavjud mashinalar>>>")
                    park.view_cars()
                elif cod == '2':
                    print("<<<Rented cars>>>")
                    park.view_rented()
                elif cod == '3':
                    park.give_car()
                elif cod == '4':
                    park.take_car()
                else:
                    cod == '5'
                    break

        elif select == '3':
            break

        else:
            print("Notogri tanlov")
