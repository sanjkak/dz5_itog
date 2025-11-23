import os
import shutil
import sys


FILE_SEE_FOLDER = 'listdir.txt'

__author__ = 'sanj'

def sep(f):
    def inner():
        print('*' * 10)
        result = f()
        return result
    return inner

#мета данные
@sep
def meta_data():
   return f'Автор программы: {__author__}'

#список папок
def directory_sod():
    directory = os.listdir()
    folders = [item for item in directory if os.path.isdir(item)]
#    return folders
#    if __name__ == '__main__':
#        print(list(folders))
#    print(list(folders))
    return folders


#удаление папки
def del_folders(conteiner=None):
    folders = directory_sod()
    print(f'Список доступных папок, {directory_sod()}')
    if conteiner is None:
        while True:
            try:
                conteiner = input('Введите название папки для удаления: ')
                if conteiner in folders:
                    os.rmdir(conteiner)
                    directory_sod()
                    print(f'Папка {conteiner} успешно удалена')
                    break
                else:
                    print('такой папки не существует')
            except:
                print('Папка не пустая. Нельзя удалить')
            # conteiner = input('Введите название папки для удаления: ')
            # if conteiner in folders:
            #     os.rmdir(conteiner)
            #     directory_sod()
            #     print(f'Папка {conteiner} успешно удалена')
            #     break
            # else:
            #     print('такой папки не существует')

    else:
        # if conteiner in directory_sod():  # ✅ Проверяем актуальный список
        #     os.rmdir(conteiner)
        #     print(f'Папка {conteiner} успешно удалена')
        # else:
        #     print('Такой папки не существует')
        try:
            if conteiner in directory_sod():  # ✅ Проверяем актуальный список
                os.rmdir(conteiner)
                print(f'Папка {conteiner} успешно удалена')
            else:
                print('Такой папки не существует')
        except:
            print('Папка не пустая. Нельзяудалить')







#создание папки
def create_folder():
    dir = input('Ведите название папки ')
    os.mkdir(dir)
    print(f'Папка с названием, {dir}, создана')
    directory_sod()
    pass

#копирование папки
def copy_folder():
    print(f'Список доступных папок, {directory_sod()}')
    copy_dirertori = input('Введите название папки, которую ходите скопировать ')
    rename_folder = input('Введите новое название папки ')
    shutil.copytree(copy_dirertori , rename_folder)
    print(f'Папка с названием, {copy_dirertori}, успешно откопирована с именем {rename_folder}')


#все объекты рабочей папки
def see_folder():
    print(f'Содержимое папки: {os.listdir()}')

#доработана
#список файлов
def files_dir():
    file = os.listdir()
    files = [item for item in file if os.path.isfile(item)]
    return files

#Информация о системе
@sep
def info_sys():
    print(sys.platform)


#Переход в другую директорию
def other_dir():
    print('Текущая директория', os.getcwd())
    os.chdir('F:/5dzitog/55')
    print('Текущая директория', os.getcwd())

#Текущая папка

def current_dir():
    print('Текущая директория', os.getcwd())


def save_soderjimogo():
    with open(FILE_SEE_FOLDER, 'w') as f:
        files = files_dir()
        dirs = directory_sod()
        f.write(f"files:{files}\n")
        f.write(f"dirs:{dirs}")

#Прочитать содержимое папки из файла
def reed_txt():
    with open(FILE_SEE_FOLDER, 'r') as f:
        # прочитать все данные
        result = f.read()
        print(result)