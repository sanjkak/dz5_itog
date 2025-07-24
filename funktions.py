import os

#список папок
def directory_sod():
    directory = os.listdir()
    folders = [item for item in directory if os.path.isdir(item)]
    print(list(folders))

#создание папки
def create_folder():
    dir = input('Ведите название папки ')
    os.mkdir(dir)
    print(f'Папка с названием, {dir}, создана')
    directory_sod()
    pass