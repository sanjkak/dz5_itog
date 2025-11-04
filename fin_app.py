"""
МОДУЛЬ 3
Программа "Личный счет"
Описание работы программы:
Пользователь запускает программу у него на счету 0
Программа предлагает следующие варианты действий
1. пополнить счет
2. покупка
3. история покупок
4. выход

1. пополнение счета
при выборе этого пункта пользователю предлагается ввести сумму на сколько пополнить счет
после того как пользователь вводит сумму она добавляется к счету
снова попадаем в основное меню

2. покупка
при выборе этого пункта пользователю предлагается ввести сумму покупки
если она больше количества денег на счете, то сообщаем что денег не хватает и переходим в основное меню
если денег достаточно предлагаем пользователю ввести название покупки, например (еда)
снимаем деньги со счета
сохраняем покупку в историю
выходим в основное меню

3. история покупок
выводим историю покупок пользователя (название и сумму)
возвращаемся в основное меню

4. выход
выход из программы

При выполнении задания можно пользоваться любыми средствами

Для реализации основного меню можно использовать пример ниже или написать свой
"""
#Функция пополнения баланса
import os
import json

FILE_BALANS = 'balans.json'
FILE_PURCHARE = 'purchare.json'



def balans(summa):
    bank = [0]
    if os.path.exists(FILE_BALANS):
        with open(FILE_BALANS, 'r') as f:
            bank = json.load(f)
    bank += summa

    with open(FILE_BALANS, 'w') as f:
        json.dump(bank, f)
    return bank

def get_balans():
    if os.path.exists(FILE_BALANS):
        with open(FILE_BALANS, 'r') as f:
            bank = json.load( f)
        return bank
    return 0



#Функция покупки
#purchases = {}

def purchase(expense):
    current_balance = get_balans()
    if expense > current_balance:
        print('Недостаточно средств на счете. Необходимо пополнить баланс')
        return
    elif expense <= get_balans():
        key = input('Введите название покупки')

        try:
            with open(FILE_PURCHARE, 'r', encoding='utf-8') as f:
                purchases = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            purchases = {}


        new_balance = current_balance - expense
        with open(FILE_BALANS, 'w', encoding='utf-8') as f:
            json.dump(new_balance, f)


        print(f'Текущий баланс {new_balance}')

        purchases[key] = expense
        print(purchases)
        with open(FILE_PURCHARE, 'w', encoding='utf-8') as f:
            json.dump(purchases, f, indent=4)

#Функция история покупок
purchases = {}




def history_orders():

    if os.path.exists(FILE_PURCHARE):
        with open(FILE_PURCHARE, 'r') as f:
            his_ord = json.load( f)
        return his_ord

    return 0

#Красивый вывод инстории покупок

def print_history():
    orders = history_orders()
    if orders == 0:
        return

    print('\nИстория покупок:')
    for key, value in orders.items():
        print(f"{key} --> {value} руб")


#Основная программа


def banking():
    while True:
        print('\n1. пополнение счета')
        print('2. покупка')
        print('3. история покупок')
        print('4. проверить баланс')
        print('5. выход \n')

        choice = input('Выберите пункт меню ')
        if choice == '1':
            summa = int(input('Введите сумму, на которую желаете пополнить баланс '))
            print(f'Ваш баланс: {balans(summa)}')
            pass
        elif choice == '2':
            expense = int(input('Введите сумму, на которую желаете сделать покупку '))
            purchase(expense)

            pass
        elif choice == '3':
            print_history()
            pass
        elif choice == '4':
            print(get_balans())
            pass
        elif choice == '5':
            break


        else:
            print('Неверный пункт меню \n')
