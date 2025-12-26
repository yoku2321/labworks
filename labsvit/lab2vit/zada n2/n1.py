
def describe_person(name, age=30):
    print(f"Имя: {name}")
    print(f"Возраст: {age} лет")


print("Введите ваши данные")
name = input("Ваше имя: ")


age_input = input("Ваш возраст (или Enter для 30): ")

if age_input == "":
    describe_person(name)
else:
    describe_person(name, int(age_input))  