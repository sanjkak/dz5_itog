
from funktions import *

while True:
    print('\n1. Создать папку')
    print('2. покупка')
    print('3. история покупок')
    print('4. выход \n')

    choice_menu = input('Выберите пункт меню ')
    if choice_menu == '1':
        create_folder()
        pass
    elif choice_menu == '2':
        directory_sod()

        pass
    elif choice == '3':
        history(purchases)
        pass
    elif choice == '4':
        break
    elif choice == '5':
        print(f'Ваш баланс: {bank[0]}')
        pass
    else:
        print('Неверный пункт меню \n')
