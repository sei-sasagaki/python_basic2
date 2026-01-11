# 合計値
def calc_total_num(numbers_list):
    total_num = 0
    for i in numbers_list:
        total_num += int(i)
    return total_num


# 最大値
def calc_max_num(numbers_list):
    max_num = numbers_list[0]
    for i in numbers_list:
        if int(i) > int(max_num):
            max_num = i
    return max_num


# 最小値
def calc_min_num(numbers_list):
    min_num = numbers_list[0]
    for i in numbers_list:
        if int(i) < int(min_num):
            min_num = i
    return min_num


# 平均値
def calc_ave_num(numbers_list):
    total_num = 0
    for i in numbers_list:
        total_num += int(i)
    ave_num = total_num // len(numbers_list)
    return ave_num


# numbers_str = "1 1 2 3 5 8 13 21"
numbers_str = input("データを入力してください（スペース区切り）>")
numbers_list = numbers_str.split()

print(f"合計値: {calc_total_num(numbers_list)}")
print(f"最大値: {calc_max_num(numbers_list)}")
print(f"最小値: {calc_min_num(numbers_list)}")
print(f"平均値: {calc_ave_num(numbers_list)}")
