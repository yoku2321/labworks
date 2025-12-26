class UserAccount:
    def __init__(self, username: str, email: str, password: str):
        self.username = username
        self.email = email
        self.__password = password  
    def set_password(self, new_password: str):
        if len(new_password) < 6:
            print("Пароль должен содержать минимум 6 символов")
            return
        self.__password = new_password
        print("Пароль успешно изменён")

    def check_password(self, password: str) -> bool:
        return self.__password == password

username = input("Имя пользователя: ")
email = input("Email: ")
password = input("Пароль: ")

user = UserAccount(username, email, password)

new_pass = input("Введите новый пароль: ")
user.set_password(new_pass)

check = input("Введите пароль для проверки: ")
if user.check_password(check):
    print("Пароль верный")
else:
    print("Пароль неверный")