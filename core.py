def show_and_edit(user_data):
    while True:
        print(\n "--- Ваш профиль ---")
        print(f"Имя:
            {user_data['name']}")
            print(f"Проффесия:
                {user_data['profession']}")
                print(f"Возраст:
                      {user_data['age']}")
                print("1.Изменить имя")
                print("2.Изменить проффесию")
                print("3.Изменить возраст")
                print("4.Вернуться назад(выход)")
                choice = input
                if choice == "1":
                new_name = input  
                