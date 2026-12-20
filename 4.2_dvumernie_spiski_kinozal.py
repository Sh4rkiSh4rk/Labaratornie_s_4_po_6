zal = [
    [0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0],
    [1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
    [0, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
]
ceny = [250, 250, 350, 400, 400, 350, 300, 300]

# ==========================================
# места
print("--- 1. СХЕМА ЗАЛА ---")
print("    ", end="")
for j in range(12):
    print(f"{j + 1:>3}", end="")
print()

# ряды и конкретные места
for i in range(8):
    print(f"{i + 1:>2}  ", end="")
    for j in range(12):
        if zal[i][j] == 0:
            print("  .", end="")
        else:
            print("  X", end="")
    print()

# ==========================================
print("\n--- 2. СТАТИСТИКА ПО РЯДАМ ---")
obshaya_vyruchka = 0
vsego_zanyato = 0

for i in range(8):
    svobodnyh_mest = 0
    vyruchka_ryada = 0
    for j in range(12):
        if zal[i][j] == 0:
            svobodnyh_mest += 1
        else:
            vyruchka_ryada += ceny[i]
            vsego_zanyato += 1

    obshaya_vyruchka += vyruchka_ryada
    print(f"Ряд {i + 1}: свободно {svobodnyh_mest}, выручка {vyruchka_ryada} руб.")

print(f"Общая выручка: {obshaya_vyruchka} руб.")

vsego_mest_v_zale = 8 * 12
procent_zapolnennosti = (vsego_zanyato * 100) / vsego_mest_v_zale
print(f"Процент заполненности зала: {procent_zapolnennosti:.1f}%")

# ==========================================
print("\n--- 3. СТАТИСТИКА ПО МЕСТАМ ---")
maksimalno_zanyato = -1
populyarnoe_mesto = -1

for j in range(12):
    kolichestvo_zanyatih = 0
    for i in range(8):
        if zal[i][j] == 1:
            kolichestvo_zanyatih += 1

    print(f"Место {j + 1}: занято {kolichestvo_zanyatih} раз(а)")

    if kolichestvo_zanyatih > maksimalno_zanyato:
        maksimalno_zanyato = kolichestvo_zanyatih
        populyarnoe_mesto = j + 1

print(f"Самое популярное место: {populyarnoe_mesto}")

# ==========================================
print("\n--- 4. БРОНИРОВАНИЕ ---")
zakazy = [[3, 7], [1, 1], [8, 5], [10, 2], [4, 0]]

for zakaz in zakazy:
    index_ryada = zakaz[0] - 1
    index_mesta = zakaz[1] - 1

    if index_ryada < 0 or index_ryada >= 8 or index_mesta < 0 or index_mesta >= 12:
        print(f"Заказ (Ряд {zakaz[0]}, Место {zakaz[1]}): Такого места не существует")
    elif zal[index_ryada][index_mesta] == 1:
        print(f"Заказ (Ряд {zakaz[0]}, Место {zakaz[1]}): Место уже занято")
    else:
        zal[index_ryada][index_mesta] = 1
        print(f"Заказ (Ряд {zakaz[0]}, Место {zakaz[1]}): Успешно забронировано")

# ==========================================
print("\n--- 5. МЕСТА ДЛЯ КОМПАНИИ (k=4) ---")
nuzhno_mest = 4
for i in range(8):
    schetchik = 0
    start_mesto = 0
    for j in range(12):
        if zal[i][j] == 0:
            if schetchik == 0:
                start_mesto = j + 1
            schetchik += 1
            if schetchik == nuzhno_mest:
                print(f"Ряд {i + 1}: есть 4 места подряд, начиная с места {start_mesto}")
                break
        else:
            schetchik = 0

# ==========================================
print("\n--- 6. ОДИНОКИЕ МЕСТА ---")
poteryannaya_vyruchka = 0
for i in range(8):
    for j in range(12):
        if zal[i][j] == 0:
            sleva_zanyato = (j == 0) or (zal[i][j - 1] == 1)
            sprava_zanyato = (j == 11) or (zal[i][j + 1] == 1)

            if sleva_zanyato and sprava_zanyato:
                print(f"Одинокое место: Ряд {i + 1}, Место {j + 1}")
                poteryannaya_vyruchka += ceny[i]

print(f"Потенциально потерянная выручка: {poteryannaya_vyruchka} руб.")

# ==========================================
print("\n--- 7. НОВЫЙ ЗАЛ ---")
# 1-й способ: вложенные циклы
zal_cikly = []
for i in range(5):
    ryadok = []
    for j in range(6):
        ryadok.append(0)
    zal_cikly.append(ryadok)

zal_cikly[1][2] = 1

# 2-й способ: умножение списка
zal_umnozhenie = [[0] * 6] * 5
zal_umnozhenie[1][2] = 1

print("Зал через циклы:")
for ryadok in zal_cikly:
    print(ryadok)

print("\nЗал через умножение:")
for ryadok in zal_umnozhenie:
    print(ryadok)

print("\nОБЪЯСНЕНИЕ:")
print("В первом: создаются 5 РАЗНЫХ строк, поэтому изменилась только одна.")
print("Во втором: [[0] * 6] * 5 создает 5 ССЫЛОК на один и тот же список.")

# ==========================================
print("\n--- 8. ИТОГ ---")
print("    ", end="")
for j in range(12):
    print(f"{j + 1:>3}", end="")
print()

for i in range(8):
    print(f"{i + 1:>2}  ", end="")
    for j in range(12):
        if zal[i][j] == 0:
            print("  .", end="")
        else:
            print("  X", end="")
    print()

# ==========================================
print("\n--- 9. ДОПОЛНИТЕЛЬНОЕ ЗАДАНИЕ ---")
luchshee_rasstoyanie = 999
luchshiy_ryad = -1
luchshee_mesto = -1

for i in range(8):
    for j in range(12):
        if zal[i][j] == 0:
            otklonenie_ryad = abs(i - 3.5)
            otklonenie_mesto = abs(j - 5.5)
            obshee_otklonenie = otklonenie_ryad + otklonenie_mesto

            if obshee_otklonenie < luchshee_rasstoyanie:
                luchshee_rasstoyanie = obshee_otklonenie
                luchshiy_ryad = i
                luchshee_mesto = j

if luchshiy_ryad != -1:
    zal[luchshiy_ryad][luchshee_mesto] = 1
    print(f"Лучшее место найдено и забронировано: Ряд {luchshiy_ryad + 1}, Место {luchshee_mesto + 1}")
else:
    print("Свободных мест нет!")