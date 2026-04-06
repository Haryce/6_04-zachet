usersDB = [
	"Login": "Alexey", "password": "123123", "name": "Алексей", "profession": "учитель"
	"Login": "Artem", "password": "123321", "name": "Артем", "profession": "системный дминистратор"
	"Login": "Ann", "password": "321321", "name": "Анна", "profession": "заведующий учебной частью"
]
def FindUserByLogin(login):
	for user in usersDB:
		if user["login"] == login:
			return user
	return None

def LoginSystem():
	print("---Система авторизации---")
	login = input("Введите логин")
	password = input("Введите пароль")
	