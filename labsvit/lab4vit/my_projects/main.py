import my_package


a = float(input("Введите число A: "))
b = float(input("Введите число B: "))
print(f"Сумма: {my_package.add(a, b)}")
print(f"Произведение: {my_package.multiply(a, b)}")

text = input("Введите строку: ")
print(f"Строка в верхнем регистре: {my_package.upper(text)}")
print(f"Строка в обратном порядке: {my_package.reverse(text)}")