# class Cat:
#     tail = True
#     name = "default"
#     color = "black"

#     def __init__(self, name, color):
#         self.name = name
#         self.color = color

#     def run(self):
#         print(f"{self.color} Кошка бежит")


# cat1 = Cat(name="Мурка", color="black")
# cat2 = Cat(name="Мурсик", color="white")

# cat1.tail = True
# cat1.run()
# print(cat1.name, cat1.color, cat1.tail)
# print(cat2.name, cat2.color)


# 1 Создать констурктор
# 2 - Создать 2 метода
class Npc:
    name = "Anonymus"
    body_color = "black"
    hp = 100

    def __init__(self, name, color, hp):
        self.name = name
        self.body_color = color
        self.hp = hp

    def __del__(self):
        print("Удален персонаж")

    def get_damage(self, damage):
        self.hp -= damage

    def regenerate(self, regen):
        self.hp += regen


steve_npc = Npc(name="Steve", color="black", hp=90)
steve_npc.get_damage(12)
# print(steve_npc.hp)

steve_npc.regenerate(5)
# print(steve_npc.hp)

class Person:
    
    def __init__(self,name, age):
        self.__user_name = name
        self.__user_age = age

    def print_person(self):
        print(f"Имя: {self.__user_name}, Возраст: {self.__user_age}")

    @property
    def age(self):
        return self.__user_age

    @age.setter
    def age(self, age):
        if 0 < age and age < 110:
            self.__user_age = age
        else:
            print("Недопустимый возраст")
    

    
person_tom = Person("Tom", 30)

person_tom.age = 19
print(person_tom.age)

def main():
    print("Hello from hello!")

name = "Tom"

if __name__ == "__main__":
    main()

