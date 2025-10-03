from funktions import *

def test_meta_data():
    result = meta_data()
    assert result == 'Автор программы: sanj'
    print(result)
test_meta_data()

def test_directory_sod():
    os.mkdir('test_folder')
    result1 = directory_sod()
    assert 'test_folder' in result1
    print(f'test_folder в списке {result1}')
    os.rmdir('test_folder')

test_directory_sod()


def test_del_folders():
    os.mkdir('test_folder_del')
    result2 = directory_sod()
    del_folders('test_folder_del')
    result3 = directory_sod()
    del_f = set(result2) - set(result3)
    assert del_f == {'test_folder_del'}

test_del_folders()


#без изменений