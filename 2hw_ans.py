# #dog question

class dog:
    def __init__(self,dog_name,dog_breed):
        self.dog_name=dog_name
        self.dog_breed=dog_breed

    def get_dog(self):
        print(f"the name of your dog is{self.dog_name} and breed is {self.dog_breed}")

d1=dog("golu","indian breed")
d2=dog("bholu","labrador")
d3=dog("tommy","german shepheard")
d4=dog("bull","golden retriever")
d5=dog("mars","pitbull")

d1.get_dog()

d2.get_dog()

d3.get_dog()

d4.get_dog()

d5.get_dog()


#car question

class Car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def car_validity(self):
        if self.year < 2000:
            print(f"Your {self.name} of {self.brand} with {self.color} should go in scrap.")
        else:
            print(f"Your car details:\n1. {self.color}\n2. {self.brand}\n3. {self.year}\n4. Valid")

your_car = input("enter car name: ")
car_brand = input("enter car brand: ")
car_color = input("enter car colour: ")
car_year = int(input("enter car year: "))

my_car = Car(your_car, car_brand, car_color, car_year)
my_car.car_validity()