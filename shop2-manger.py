from asyncio import shield


class Prodact:
    def __init__(self, title, price, year):
        self.title = title
        self.price = price
        self.year = year
        self.type = ''


class Food(Prodact):
    def __init__(self, title, price, year, food_id,temperature):
        super().__init__(title, price, year)
        self.food_id = food_id
        self.temperature = temperature  # Saqlash harorati (°C)
        self.type = "food"

class Water(Prodact):
    def __init__(self,title, price, year,water_type,litr):
        super().__init__(title, price, year)
        self.water_type=water_type
        self.litr=litr
        self.type="water"

class Electronics(Prodact):
    def __init__(self,title, price, year,kafolat_muddati,quvvat_sarfi):
        super().__init__(title, price, year)
        self.kafolat_muddati=kafolat_muddati
        self.quvvat_sarfi=quvvat_sarfi
        self.type="electronic"


class Shop:
    def __init__(self,name):
        self.name=name
        self.baza=[]


    def add_food(self):
        title=input("titleni kiriting>>")
        price=int(input("priceni kirting>>"))
        year=input("year ni kiriting>>")
        food_id=int(input("food_id ni kiriting>>"))
        temperature=input("temperaturani kiriting>>")
        f=Food(title,price,year,food_id,temperature)
        self.baza.append(f)
        print("✔ Food qo'shildi!")

    def add_water(self):
        title = input("titleni kiriting>>")
        price = int(input("priceni kirting>>"))
        year = input("year ni kiriting>>")
        water_type=input("water_type ni kiriting>>")
        litr=input("litrni kiriting>>")
        w=Water(title,price,year,water_type,litr)
        self.baza.append(w)
        print("✔ Water qo'shildi!")


    def add_electronic(self):
        title = input("titleni kiriting>>")
        price = int(input("priceni kirting>>"))
        year = input("year ni kiriting>>")
        kafolat_muddati=input("kafalot_muddatini kiriting>>")
        quvvat_sarfi=input("quvvat_sarfni kirting>>")
        e=Electronics(title,price,year,kafolat_muddati,quvvat_sarfi)
        self.baza.append(e)
        print("✔ electronic qo'shildi!")

    def view_food(self):
        for i in self.baza:
            if i.type=="food":
                return print(f"Title: {i.title} | Price: {i.price} | Year: {i.year} | Food_id: {i.food_id} | Temperature: {i.temperature}")

        print("❌Hech qanday malumot yo'q")

    def view_water(self):
        for i in self.baza:
            if i.type=="water":
                return print(f"Title: {i.title} | Price: {i.price} | Year: {i.year} | Water_type: {i.water_type} | Litr: {i.litr} ")

        print("❌Hech qanday malumot yo'q")

    def view_electronic(self):
        for i in self.baza:
            if i.type=="electronic":
                return print(f"Title: {i.title} | Price: {i.price} | Year: {i.year} | Kafolat_muddati: {i.kafolat_muddati} | Quvvat_sarfi: {i.quvvat_sarfi}")

        print("❌Hech qanday malumot yo'q")

    def view_all(self):
        for i in self.baza:
            return print(f"Title: {i.title} | Price: {i.price} | Year: {i.year} ")

        print("❌Hech qanday malumot yo'q")

    def product_update(self):
        type=input("Qaysi turdagi malumotni yangilamoqchisiz (type):")
        for i in self.baza:
            if type=="food" and i.type==type:
                i.title = input(" new title kirting>>")
                i.price = int(input(" new price kirting>>"))
                i.year = input(" new year>>")
                i.food_id = int(input(" new food_id kirting>>"))
                i.temperature = input("new temperatura kirting>>")
                return print(f"✔ Type={type} bo'gan Mahsulot yangilandi")

            elif type=="water" and i.type==type:
                i.title = input(" new title kiriting>>")
                i.price = int(input("new price kiriting>>"))
                i.year = input("new year kiriting>>")
                i.water_type = input(" new water_type kiriting>>")
                i.litr = input(" new litr kiriting>>")
                return print(f"✔ Type={type} bo'lgan Mahsulot yangilandi")

            elif type=="electronic" and i.type==type:
                i.title = input(" new title kiriting>>")
                i.price = int(input("new price kiriting>>"))
                i.year = input("new year kiriting>>")
                i.kafolat_muddati = input("new kafalot_muddat kiriting>>")
                i.quvvat_sarfi = input("new quvvat_sarf kirting>>")
                return print(f"✔ Type={type} bo'lgan mahsulot yangilandi")

        print("❌Bunday type dagi mahsulot topilmadi")


    def delete_title(self):
        title_delete=input("O'chirmoqchi bo'lgan titleni kiriting>>")
        for i in self.baza:
            if i.title==title_delete:
                self.baza.remove(i)
                return print("✔ Malumor o'chirildi")

        print("❌Bunday mahsulot topilmadi")

shop1=Shop("Supper Market")

def Shop_manager(shop1:Shop):
    while True:
        print("===Shop Manager=== \n 1.add_food \n 2.add_water \n 3.add_elctrinic \n 4.view_food \n 5.view_water \n 6.view_elektornic \n 7.view_all \n 8.update_product \n 9.telete_title ")
        kod=input("Tnalang(1/2/3/4/5/6/7/8/9)>>")
        if kod=="1":
            shop1.add_food()
        elif kod=="2":
            shop1.add_water()
        elif kod=="3":
            shop1.add_electronic()
        elif kod=="4":
            shop1.view_food()
        elif kod=="5":
            shop1.view_water()
        elif kod=="6":
            shop1.view_electronic()
        elif kod=="7":
            shop1.view_all()
        elif kod=="8":
            shop1.product_update()
        elif kod=="9":
            shop1.delete_title()
        else:
            break

Shop_manager(shop1)




        














# shop1=Shop("Supper Market")
# shop1.add_food()
# shop1.delete_title()
# shop1.view_food()
#

















#
# p1 = Prodact("olma", 9000, 2025)
#
#
# class Shop:
#
#     def __init__(self, title, phone):
#         self.title = title
#         self.phone = phone
#         self.baza = []
#
#     def add_water(self):
#         title = input("title")
#         price = int(input("price"))
#         year = int(input("year"))
#         p1 = Prodact(title, price, year)
#         p1.type = "water"
#         self.baza.append(p1)
#
#     def add_food(self):
#         title = input("title")
#         price = int(input("price"))
#         year = int(input("year"))
#         p1 = Prodact(title, price, year)
#         p1.type = "food"
#         self.baza.append(p1)
#
#     def view_all(self):
#         tur = input("qaysi turdagi mahsulotni ko'rmoqchisiz: ")
#
#         sanash = 0  # bu true/false emas, qo'ldan chiqqan mahsulotlar soni
#
#         for item in self.baza:
#             if item.type == tur:
#                 print(f"title:{item.title} price:{item.price} year:{item.year} type:{item.type}")
#                 sanash += 1
#
#         if sanash == 0:
#             print("bunday mahsulot topilmadi")
#
#     def update(self):
#         nom = input("Qaysi mahsulotni tahrirlaysiz? nomini kiriting: ")
#
#         for item in self.baza:
#             if item.title == nom:
#                 print(" eski qiymatlar:", item.title, item.price, item.year)
#
#                 item.title = input("yangi title: ")
#                 item.price = int(input("yangi price: "))
#                 item.year = int(input("yangi year: "))
#                 print("Mahsulot yangilandi!")
#                 return
#
#         print("Bunday mahsulot topilmadi.")
#
#     def delete(self):
#         nom = input("Qaysi mahsulotni o'chirasiz? nomini kiriting: ")
#
#         for item in self.baza:
#             if item.title == nom:
#                 self.baza.remove(item)
#                 print("Mahsulot o'chirildi!")
#                 return
#
#         print("Bunday mahsulot yo‘q.")
#
#
# shop1 = Shop('shop1', "12345")
#
#
# def shop_manager(shop: Shop):
#     while True:
#         kod = input("1.add water \n 2.add food \n 3.view all \n  4.update \n 5.delete \n 6.break:")
#         if kod == "1":
#             shop.add_water()
#         elif kod == "2":
#             shop.add_food()
#         elif kod == "3":
#             shop.view_all()
#         elif kod == "4":
#             shop.update()
#         elif kod == "5":
#             shop.delete()
#
#         else:
#             break
#
#
# shop_manager(shop1)