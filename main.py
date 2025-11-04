
from funktions import *
from victory_bornday import  *
from fin_app import *

while True:
    print('\n1. Создать папку')
    print('2. Удалить папку')
    print('3. Скопировать папку')
    print('4. Просмотр содержимого папки')
    print('5. Просмотр списка папок')
    print('6. Просмотр списка файлов')
    print('7. Информация о системе')
    print('8. Создатель программы')
    print('9. Поиграть в викторину')
    print('10. Мой банковский счет')
    print('11. Перейти в другую директорию')
    print('12. Текущая папка')
    print('13. Записать содержимое папки в файл')
    print('14. Прочитать содержимое файла с содержимым')
    print('15. Выход \n')

    choice_menu = input('Выберите пункт меню ')
    if choice_menu == '1':
        create_folder()
        pass
    elif choice_menu == '2':
        del_folders()
        pass
    elif choice_menu == '3':
        copy_folder()
        pass
    elif choice_menu == '4':
        see_folder()
        pass
    elif choice_menu == '5':
        print(f'Список доступных папок: {directory_sod()}')
        pass
    elif choice_menu == '6':
        print(f'Список доступных файлов: {files_dir()}')
    elif choice_menu == '7':
        info_sys()
        pass
    elif choice_menu == '8':
        print(meta_data())
        pass
    elif choice_menu == '9':
        victorina()
        pass
    elif choice_menu == '10':
        banking()
        pass
    elif choice_menu == '11':
        other_dir()
        pass
    elif choice_menu == '12':
        current_dir()
        pass
    elif choice_menu == '13':
        save_soderjimogo()
        pass
    elif choice_menu == '14':
        reed_txt()
        pass
    elif choice_menu == '15':
        break
    else:
        print('Неверный пункт меню \n')
