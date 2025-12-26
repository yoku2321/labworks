class Employee:
    def __init__(self, name: str, employee_id: int):
        self.name = name
        self.id = employee_id

    def get_info(self) -> str:
        return f"Имя: {self.name}, ID: {self.id}"


class Manager(Employee):
    def __init__(self, name: str, employee_id: int, department: str):
        super().__init__(name, employee_id)
        self.department = department

    def manage_project(self) -> str:
        return f"{self.name} управляет проектами в отделе «{self.department}»"


class Technician(Employee):
    def __init__(self, name: str, employee_id: int, specialization: str):
        super().__init__(name, employee_id)
        self.specialization = specialization

    def perform_maintenance(self) -> str:
        return f"{self.name} выполняет техобслуживание ({self.specialization})"


class TechManager(Manager, Technician):
    def __init__(self, name: str, employee_id: int, department: str, specialization: str):
        Employee.__init__(self, name, employee_id)
        self.department = department
        self.specialization = specialization
        self.team = []

    def add_employee(self, employee: Employee):
        self.team.append(employee)

    def get_team_info(self):
        print(f"\nКоманда {self.name}:")
        if not self.team:
            print("Подчинённых нет")
            return
        for emp in self.team:
            print(" -", emp.get_info())
# Ввод менеджера
print("Введите данные менеджера")
m_name = input("Имя: ")
m_id = int(input("ID: "))
m_department = input("Отдел: ")

manager = Manager(m_name, m_id, m_department)

# Ввод техника
print("\nВведите данные техника")
t_name = input("Имя: ")
t_id = int(input("ID: "))
t_specialization = input("Специализация: ")

technician = Technician(t_name, t_id, t_specialization)

# Ввод технического менеджера
print("\nВведите данные технического менеджера")
tm_name = input("Имя: ")
tm_id = int(input("ID: "))
tm_department = input("Отдел: ")
tm_specialization = input("Специализация: ")

tech_manager = TechManager(tm_name, tm_id, tm_department, tm_specialization)

# Демонстрация функциональности
print("\n--- Демонстрация ---")
print(manager.get_info())
print(manager.manage_project())

print(technician.get_info())
print(technician.perform_maintenance())

print(tech_manager.get_info())
print(tech_manager.manage_project())
print(tech_manager.perform_maintenance())

# Добавление подчинённых
tech_manager.add_employee(manager)
tech_manager.add_employee(technician)

# Информация о команде
tech_manager.get_team_info()