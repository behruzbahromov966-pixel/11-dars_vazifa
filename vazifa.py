# 1-topshiriq
# from abc import ABC, abstractmethod
# class Order(ABC):
#     def __init__(self, order, price):
#         self.__order=order
#         self.__price=price
#     @property
#     def order(self):
#         return self.__order
#     @order.setter
#     def order(self, value):
#         self.__order=value
#     @order.deleter
#     def order(self):
#         del self.__order
#     @property
#     def price(self):
#         return self.__price
#     @price.setter
#     def price(self, value):
#         self.__price=value
#     @price.deleter
#     def price(self):
#         del self.__price
#     @abstractmethod
#     def calculate_total(self):
#         pass
#     def get_order_info(self):
#         return f"Order: {self.__order}, Price: {self.__price}"
# class FoodOrder(Order):
#     def calculate_total(self):
#         return f"Total: {self.price}"
# class ElectronicOrder(Order):
#     def calculate_total(self):
#         return f"Total: {1.1*self.price}"
# Orders=[
#     FoodOrder('#101', 135000),
#     ElectronicOrder('#102', 1000000)
# ]
# for i in Orders:
#     print(f"{i.get_order_info()} {i.calculate_total()}")
#----------------------------------------------------------------------
# 2-topshiriq
from abc import ABC,abstractmethod
class Character(ABC):
    def __init__(self, name, health):
        self.__name=name
        self.__health=health
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, value):
        self.__name=value
    @name.deleter
    def name(self):
        del self.__name
    @property
    def health(self):
        return self.__health
    @health.setter
    def health(self, value):
        self.__health=value
    @health.deleter
    def health(self):
        del self.__health
    @abstractmethod
    def attack(self):
        pass
    def get_status(self):
        return  f"Name: {self.__name}, Health: {self.__health}"
class Warrior(Character):
    def attack(self):
        return f"Warrior {self.name} attacks with sword!"
class Mage(Character):
    def attack(self):
        return f"Mage {self.name} casts a spell!"
class Archer(Character):
    def attack(self):
        return f"Archer {self.name} shoots an arrow!"
heroes=[
    Warrior('Behruz', 100),
    Mage("Vali", 82),
    Archer("Sobir", 75)
]
for i in heroes:
    print(i.attack())