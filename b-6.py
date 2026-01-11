import random

surface = int(input("サイコロの面の数は？"))
roll_count = int(input("何回振りますか？"))

result_list = []
for i in range(roll_count):
    result = random.randint(1, surface)
    result_list.append(result)

print(result_list)
