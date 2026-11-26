x = float(input("Введите x (км в 1-й день): "))
y = float(input("Введите y (целевой пробег): "))
day = 1
while x < y:
    x *= 1.10
    day += 1
print("Номер дня:", day)