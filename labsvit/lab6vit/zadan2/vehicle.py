class Vehicle:
    def __init__(self, make: str, model: str):
        self.make = make
        self.model = model

    def get_info(self) -> str:
        return f"Марка: {self.make}, Модель: {self.model}"
class Car(Vehicle):
    def __init__(self, make: str, model: str, fuel_type: str):
        super().__init__(make, model)  # вызов конструктора базового класса
        self.fuel_type = fuel_type

    def get_info(self) -> str:
        base_info = super().get_info()
        return f"{base_info}, Тип топлива: {self.fuel_type}"
make = input("Введите марку автомобиля: ")
model = input("Введите модель автомобиля: ")
fuel_type = input("Введите тип топлива: ")

car = Car(make, model, fuel_type)

print("\nИнформация об автомобиле:")
print(car.get_info())  