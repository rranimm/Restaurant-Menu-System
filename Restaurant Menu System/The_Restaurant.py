#------------------------------------------
#Name: Ranim Nabeel Heliwa
# 2320231061
#------------------------------------------

from abc import abstractmethod

#a menu class for the restaurant
class MenuItem:
    def __init__(self, name: str, price: float, calories: int):
        self.name = name
        self.price = price
        self.calories = calories

    def set_name(self, name: str):
        self.name = name

    def set_price(self, price: float):
        self.price = price

    def set_calories(self, calories: int):
        self.calories = calories

    def get_name(self):
        return self.name

    def get_price(self):
        return self.price

    def get_calories(self):
        return self.calories

    def __str__(self):
        return f'Item: {self.name}, Price: {self.price}, Calories: {self.calories}'

# an interface class for discounts on specific items(other classes)
class Discount:
    @abstractmethod
    def apply_discount(self,percentage: float):
        pass

#class for food items(Shawerma, fries, pizza) inherits from menu  item
class Food(MenuItem, Discount):
    def __init__(self,name: str, price: float, calories: int, portion_size: str, is_vegetarian: bool):
        super().__init__(name, price, calories)
        self.portion_size = portion_size
        self.is_vegetarian = is_vegetarian

    def set_portion_size(self, portion_size: str):
        self.portion_size =  portion_size

    def set_is_vegetarian(self, is_vegetarian: str):
        self.is_vegetarian =  is_vegetarian

    def get_portion_size(self):
        return self.portion_size

    def get_is_vegetarian(self):
        return self.is_vegetarian

    def apply_discount(self,percentage: float):
        self.price -= self.price * (percentage / 100)

    def __str__(self):

        return super().__str__() + f' ,Portion Size: {self.portion_size}, Is It Vegetarian: {self.is_vegetarian}'

#------------------------------------------------------------------------------------
#drinks class
class Drink(MenuItem):
    def __init__(self,name: str, price: float, calories: int, drink_size: str, is_cold: bool):
        super().__init__(name, price, calories)
        self.drink_size = drink_size
        self.is_cold = is_cold

    def set_drink_size(self, drink_size):
        self.drink_size =  drink_size

    def set_is_cold(self, is_cold):
        self.is_cold =  is_cold

    def get_drink_size(self):
        return self.drink_size

    def get_is_cold(self):
        return self.is_cold

    def __str__(self):
        return super().__str__() + f', Drink size: {self.drink_size}, Is it cold: {self.is_cold}'

#------------------------------------------------------------
#desert class
class Desert(MenuItem):
    def __init__(self, name: str, price: float, calories: int, contains_nuts: bool):
        super().__init__(name, price, calories)
        self.contains_nuts = contains_nuts
        self.toppings = ''


    def set_contains_nuts(self, contains_nuts):
        self.contains_nuts = contains_nuts

    def get_contains_nuts(self):
        return self.contains_nuts

    def add_toppings(self, topping):
        self.toppings = topping

    def __str__(self):
        return super().__str__() + f' ,Contain nuts: {self.contains_nuts}, Toppings: {self.toppings}'

#------------------------------------------------------------------------------------------------
# an order class
class Order:
    def __init__(self, order_items: list):
        self.order_items = order_items

    def set_order_items(self, order_items: list):
        self.order_items = order_items

    def get_order_items(self):
        return self.order_items

    def add_order_item(self, item):
        self.order_items.append(item)

    def display_order(self):
        for i in self.order_items:
            print(i)

#---------------------------------------------------------------------
#adding food to a food list
food1 = Food('Shawerma', 15,1200 ,'Medium', False)
food2 = Food('Pizza', 20 ,2000, 'Large', True)
food3 = Food('Salami Pizza', 40, 3000,'Large',False)
#----------------------------------------------0--------------------
#adding drinks
drink1 = Drink('Coffee',7, 0,'Small',False)
drink2 = Drink('Strawberry Juice',15, 500,'Medium',True)
drink3 =Drink('Cappuccino',10, 300,'Small',False)
#------------------------------------------------------------------------------------
#adding desert
desert1 = Desert('Pancake', 22, 500, False)
desert1.add_toppings('Cherries')
desert2 = Desert('Basboosa', 10, 1000,True)
desert2.add_toppings('Vanilla Cream')
desert3 = Desert('Cupcake',15,600,False)
#-----------------------------------------------------------------------
#creating the menu
the_menu = [[1,food1], [2,food2], [3,food3], [4,drink1], [5,drink2], [6,drink3], [7,desert1], [8,desert2], [9,desert3]]
print('-'*30)
print('-----THE RESTAURANT SYSTEM----')
print('-'*10+'-WELCOME!-'+'-'*10)
print('-'*30)
print('-'*10 + '-THE MENU-' + '-'*10)

for item in the_menu:
    print(item[0], item[1])
    print('-'*100)

print('Add an order!')
item_count= int(input('How many items you are ordering? '))
order_list=[]
for i in range(item_count):
    choice = int(input('Enter the items Number:'))
    for thing in the_menu:
        if thing[0] == choice:
            order_list.append(thing[1])

order1 = Order(order_list)
print('You ordered: ')
print(order1.display_order())




