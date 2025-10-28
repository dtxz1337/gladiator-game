import random

# Персонажи: имя, HP, стамина
heroes = [
    ["SPARTAKUS", 100, 60],
    ["KRIKSU", 120, 40],
    ["FLAMMA", 90, 70],
    ["COMMODUS", 110, 50]
]

print("Выберите героя:")
for i in range(4):
    print(i+1, "-", heroes[i][0], "(HP:", heroes[i][1], "Стамина:", heroes[i][2], ")")

player_choice = int(input("Ваш выбор (1-4): ")) - 1
player = heroes[player_choice][:]

# Враг
enemies = []
for i in range(4):
    if i != player_choice:
        enemies.append(heroes[i][:])

print("\nВыберите врага:")
for i in range(3):
    print(i+1, "-", enemies[i][0])

enemy_choice = int(input("Выбор врага (1-3): ")) - 1
enemy = enemies[enemy_choice][:]

print("\nБой начинается! ", player[0], "vs", enemy[0])

# Действия: название, стамина, мин-урон, макс-урон, восстановление стамины
actions = [
    ["Удар мечом", 15, 15, 25, 0],
    ["Боевой крик", 10, 10, 20, 0],
    ["Защитная стойка", 5, 5, 10, 0],
    ["Отдых", -20, 0, 0, 20]
]

round_num = 1

while player[1] > 0 and enemy[1] > 0:
    print("\nРаунд", round_num)
    print(player[0], "- HP:", player[1], "Стамина:", player[2])
    print(enemy[0], "- HP:", enemy[1], "Стамина:", enemy[2])

    print("\nВыберите действие:")
    for i in range(4):
        print(i+1, "-", actions[i][0])
    
    player_action = int(input("Ваш ход (1-4): ")) - 1
    pa = actions[player_action]
    
    # Проверка стамины для атаки
    if pa[0] != "Отдых" and player[2] < pa[1]:
        print("Недостаточно стамины! Пропускаете ход.")
    else:
        if pa[0] == "Отдых":
            player[2] = player[2] + pa[4]
            print(player[0], "отдыхает и восстанавливает", pa[4], "стамины")
        else:
            player[2] -= pa[1]
            damage = random.randint(pa[2], pa[3])
            enemy[1] -= damage
            print(player[0], "наносит", damage, "урона!")

    # Ход врага
    enemy_action = random.randint(0,3)
    ea = actions[enemy_action]

    if ea[0] != "Отдых" and enemy[2] < ea[1]:
        print(enemy[0], "не хватает стамины и он отдыхает")
        enemy[2] += 20
    else:
        if ea[0] == "Отдых":
            enemy[2] += ea[4]
            print(enemy[0], "отдыхает и восстанавливает", ea[4], "стамины")
        else:
            enemy[2] -= ea[1]
            damage = random.randint(ea[2], ea[3])
            player[1] -= damage
            print(enemy[0], "наносит", damage, "урона!")

    round_num += 1

# Результат
print("\n" + "="*30)
if player[1] > 0:
    print(player[0], "ПОБЕЖДАЕТ!")
else:
    print(enemy[0], "ПОБЕЖДАЕТ!")
print("="*30)