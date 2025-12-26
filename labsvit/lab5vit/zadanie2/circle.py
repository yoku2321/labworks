class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    def get_radius(self):
        return self.radius
    
    def set_radius(self, new_radius):
        self.radius = new_radius

rad = float(input('Введите начальный радиус:'))
circle = Circle(rad)


print(f"Начальный радиус: {circle.get_radius()}")
new_rad= float(input('Введите новый раиус:'))
circle.set_radius(new_rad)

print(f"Новый радиус: {circle.get_radius()}")