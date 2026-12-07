kopeks = int(input("\n\nВведите сумму в копейках (от 0 до 1000000): "))

if  kopeks >= 0 or kopeks <= 1000000:
    f = kopeks

    coin_10 = kopeks // 10
    kopeks = kopeks % 10

    coin_5 = kopeks // 5
    kopeks = kopeks % 5

    coin_2 = kopeks // 2
    kopeks = kopeks % 2

    coin_1 = kopeks

    print(f"\nРезультат: {f} \n 10коп. = {coin_10} шт.\n 5коп. = {coin_5} шт.\n 2коп. = {coin_2} шт.\n 1коп. = {coin_1} шт.\n\n")
else: print("Некорректный ввод")
# python python-lab-01\2.py
